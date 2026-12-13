"""The single LLM seam for the understanding stages: budgets, metering, retries, JSON salvage."""
import asyncio
import contextvars
import functools
import json
import os
import re
from collections import Counter
from dataclasses import dataclass, field, replace
from math import floor
from typing import Any, Protocol, TypeVar

from pydantic import BaseModel, ValidationError

from api.chat import ChatStreamer
from api.config import configs, get_model_config
from api.logger import get_logger

logger = get_logger(__name__)

T = TypeVar("T", bound=BaseModel)

STEP_ROLES: dict[str, str] = {
    **{s: "summarizer" for s in (
        "extract", "summarize.reduce", "rollup.component", "rollup.repo", "brief.capability",
        "brief.entity", "brief.purpose", "brief.glossary", "brief.question", "uc.phrase",
        "rule.phrase", "preflight", "rollup.group", "rollup.component.part")},
    "plan.A": "planner",
    "plan.B": "planner",
    **{s: "writer" for s in ("write.page", "write.section", "write.purpose", "write.continue", "fn.page")},
    "repair": "repair",
    "verify": "repair",
}

REPAIR_JSON = (
    "Your previous answer was not valid JSON for this schema.\n"
    "Error: {error}\n"
    "Schema: {schema}\n"
    "Previous answer:\n{answer}\n"
    "Return only the corrected JSON object."
)


def role_of(step: str) -> str:
    base = step
    while base.endswith(".repair") and base not in STEP_ROLES:   # `rule.phrase.repair` is a step of its own, a parse repair adds one more
        base = base.removesuffix(".repair")
    if base not in STEP_ROLES:
        raise ValueError(f"unknown step: {step}")
    return STEP_ROLES[base]


@functools.lru_cache(maxsize=1)
def _encoder():
    try:
        import tiktoken

        return tiktoken.get_encoding("cl100k_base")
    except Exception:
        return None


def tok(text: str) -> int:
    enc = _encoder()
    if enc is None:
        return len(text) // 4
    return len(enc.encode(text, disallowed_special=()))


@dataclass(frozen=True)
class Settings:
    context_window: int = 32768
    budgets_in: dict[str, int] = field(default_factory=lambda: {
        "summarizer": 9000, "planner": 40000, "writer": 24000, "repair": 8000})
    max_out: dict[str, int] = field(default_factory=lambda: {
        "summarizer": 1500, "planner": 8000, "writer": 8000, "repair": 2000})
    file_max_tokens: int = 6000
    prompt_max: int = 8000   # every prompt of every role stays <= this (small-context target of the spec)
    extract_out: int = 6000
    cache_dir: str | None = None
    parallel_requests: int = 4
    max_chunks: int = 8
    flows_max_depth: int = 6
    consensus_votes: int = 3
    max_questions: int = 20
    max_pages: int = 80
    max_use_case_pages: int = 150
    functional_max_pages: int = 250
    min_chars: int = 800
    retries: int = 2
    language: str = "en"
    code_first: bool = True
    verify_pass: bool = False

    def __post_init__(self) -> None:
        if self.context_window < 16384:
            raise ValueError("context_too_small")

    def out(self, role: str) -> int:
        return min(self.max_out[role], floor(0.25 * self.context_window))

    def extract_max_out(self) -> int:
        """Output cap of the `extract` step: extract_out, never above a quarter of the window."""
        return min(self.extract_out, floor(0.25 * self.context_window))

    def room(self, role: str) -> int:
        """What the window and the role budget allow, before the prompt cap."""
        return min(self.budgets_in[role], floor(0.9 * self.context_window) - self.out(role))

    def B(self, role: str) -> int:
        """Every prompt of `role` stays within this."""
        return min(self.room(role), self.prompt_max)

    @classmethod
    def from_env(cls) -> "Settings":
        kw = {
            "verify_pass": os.environ.get("DEEPWIKI_UND_VERIFY_PASS", "").lower() in ("1", "true"),
            "code_first": os.environ.get("DEEPWIKI_UND_CODE_FIRST", "").lower() not in ("0", "false"),
        }
        if v := os.environ.get("DEEPWIKI_UND_CONTEXT_WINDOW"):
            kw["context_window"] = int(v)
        if v := os.environ.get("DEEPWIKI_UND_PARALLEL"):
            kw["parallel_requests"] = int(v)
        if v := os.environ.get("DEEPWIKI_UND_PROMPT_MAX"):
            kw["prompt_max"] = int(v)
        if v := os.environ.get("DEEPWIKI_UND_EXTRACT_OUT"):
            kw["extract_out"] = int(v)
        env_dir = os.environ.get("DEEPWIKI_UND_CACHE_DIR")
        if env_dir is None:
            from api.utils import deepwiki_root

            env_dir = os.path.join(deepwiki_root(), "wikicache", "understanding")
        kw["cache_dir"] = env_dir or None
        return cls(**kw)

    def with_budget(self, role: str, value: int) -> "Settings":
        return replace(self, budgets_in={**self.budgets_in, role: value})


@dataclass
class CallRecord:
    step: str
    role: str
    prompt_tokens: int
    output_tokens: int
    ok: bool


@dataclass
class Meter:
    records: list[CallRecord] = field(default_factory=list)

    def add(self, rec: CallRecord) -> None:
        self.records.append(rec)

    def summary(self) -> dict[str, dict[str, int]]:
        out: dict[str, dict[str, int]] = {}
        for r in self.records:
            s = out.setdefault(r.step, {"calls": 0, "in_total": 0, "out_total": 0, "max_in": 0, "max_out": 0})
            s["calls"] += 1
            s["in_total"] += r.prompt_tokens
            s["out_total"] += r.output_tokens
            s["max_in"] = max(s["max_in"], r.prompt_tokens)
            s["max_out"] = max(s["max_out"], r.output_tokens)
        return out

    def totals(self) -> dict[str, int]:
        return {
            "calls": len(self.records),
            "in_total": sum(r.prompt_tokens for r in self.records),
            "out_total": sum(r.output_tokens for r in self.records),
        }


class LLM(Protocol):
    async def __call__(self, prompt: str, *, step: str, temperature: float | None,
                       max_tokens: int | None) -> str: ...


_FENCE_RE = re.compile(r"```(?:json)?")
_TRAILING_COMMA_RE = re.compile(r",\s*([}\]])")


def parse_json_lenient(text: str) -> Any | None:
    s = _FENCE_RE.sub("", text)
    starts = [i for i in (s.find("{"), s.find("[")) if i >= 0]
    if not starts:
        return None
    start = min(starts)
    end = max(s.rfind("}"), s.rfind("]"))
    if end < start:
        return None
    try:
        return json.loads(_TRAILING_COMMA_RE.sub(r"\1", s[start:end + 1]))
    except json.JSONDecodeError:
        return None


def parse_json_truncated(text: str) -> Any | None:
    """A cut-off JSON answer: drop the unfinished tail back to a comma, close the open brackets.

    Fix wave C: the real model often hits its output limit inside a long list; the part before the cut
    is a usable object, and a repair call would only be given the same limit again."""
    s = _FENCE_RE.sub("", text)
    starts = [i for i in (s.find("{"), s.find("[")) if i >= 0]
    if not starts:
        return None
    s = s[min(starts):]
    stack: list[str] = []
    cuts: list[tuple[int, str]] = []        # (position of a comma outside strings, closers needed there)
    in_str = esc = False
    for i, ch in enumerate(s):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append("}" if ch == "{" else "]")
        elif ch in "}]":
            if not stack:
                return None
            stack.pop()
        elif ch == "," and stack:
            cuts.append((i, "".join(reversed(stack))))
    if not stack:
        return None                          # balanced: not a truncation, the strict parse already failed
    for pos, closers in cuts[::-1][:40]:
        try:
            return json.loads(_TRAILING_COMMA_RE.sub(r"\1", s[:pos] + closers))
        except json.JSONDecodeError:
            continue
    return None


# Y8-7f: the page being written in this task (set per page by the engine), read where a tail is cut
PAGE: contextvars.ContextVar[str] = contextvars.ContextVar("wiki_page", default="")


@dataclass
class Run:
    llm: LLM
    settings: Settings
    meter: Meter = field(default_factory=Meter)
    sem: asyncio.Semaphore | None = None
    failures: Counter = field(default_factory=Counter)
    counters: Counter = field(default_factory=Counter)   # Q2-F: run-report counts (`rule_repairs`, `rule_repairs_ok`)
    tails: list = field(default_factory=list)   # Y8-7f: {page, text} of each cut unfinished tail, for the report

    def __post_init__(self) -> None:
        if self.sem is None:
            self.sem = asyncio.Semaphore(self.settings.parallel_requests)

    @classmethod
    def create(cls, llm: LLM, settings: Settings | None = None) -> "Run":
        return cls(llm=llm, settings=settings or Settings())

    async def call(self, prompt: str, *, step: str, temperature: float = 0.2,
                   max_tokens: int | None = None) -> str:
        role = role_of(step)
        mt = max_tokens if max_tokens is not None else self.settings.out(role)
        p_tok = tok(prompt)
        attempts = self.settings.retries + 1
        for attempt in range(attempts):
            try:
                async with self.sem:
                    answer = await self.llm(prompt, step=step, temperature=temperature, max_tokens=mt)
            except Exception:
                self.meter.add(CallRecord(step, role, p_tok, 0, False))
                if attempt == attempts - 1:
                    raise
                continue
            self.meter.add(CallRecord(step, role, p_tok, tok(answer), True))
            return answer
        raise RuntimeError("unreachable")

    async def call_json(self, prompt: str, schema: type[T], *, step: str, temperature: float = 0.2,
                        max_tokens: int | None = None, repair: bool = True) -> T | None:
        text = await self.call(prompt, step=step, temperature=temperature, max_tokens=max_tokens)
        return await self.parse_json(text, schema, step=step, temperature=temperature,
                                     max_tokens=max_tokens, repair=repair)

    async def parse_json(self, text: str, schema: type[T], *, step: str, temperature: float = 0.2,
                         max_tokens: int | None = None, repair: bool = True) -> T | None:
        obj = parse_json_lenient(text)
        if obj is None and step != "extract":    # extract splits a cut-off range itself
            obj = parse_json_truncated(text)
        if obj is not None:
            try:
                return schema.model_validate(obj)
            except ValidationError as e:
                error = str(e)
        else:
            error = "no JSON object could be parsed"
        if not repair:
            return None
        prompt = REPAIR_JSON.format(
            error=error,
            schema=json.dumps(schema.model_json_schema()),
            answer=text[:4000],
        )
        text2 = await self.call(prompt, step=f"{step}.repair", temperature=temperature,
                                max_tokens=max_tokens)
        obj = parse_json_lenient(text2)
        if obj is None and step != "extract":
            obj = parse_json_truncated(text2)
        if obj is None:
            return None
        try:
            return schema.model_validate(obj)
        except ValidationError:
            return None

    async def gather(self, step: str, coros) -> list:
        """Run units in parallel; a unit that fails after its retries gives None and is counted."""
        results = await asyncio.gather(*coros, return_exceptions=True)
        out = []
        for r in results:
            if isinstance(r, BaseException):
                if not isinstance(r, Exception):
                    raise r
                logger.warning("unit failed in step %s: %s", step, type(r).__name__)
                self.failures[step] += 1
                r = None
            out.append(r)
        return out


class GeneratorLLM:
    """Real LLM call through deepwiki-open's ChatStreamer."""

    def __init__(self, provider: str | None = None, model: str | None = None):
        self.provider = provider or configs["default_provider"]
        self.model = model

    @property
    def model_id(self) -> str:
        try:
            m = get_model_config(self.provider, self.model)["model_kwargs"].get("model") or self.model
        except Exception:
            m = self.model
        return f"{self.provider}:{m}"

    async def __call__(self, prompt: str, *, step: str, temperature: float | None,
                       max_tokens: int | None) -> str:
        cfg = dict(get_model_config(self.provider, self.model)["model_kwargs"])
        # Streamers read these keys from the config: temperature everywhere, max_tokens in the Anthropic
        # streamer only (the OpenAI-compatible, OpenRouter, Google, Ollama, Bedrock and DashScope streamers
        # forward no output limit; that needs a change in api/chat/_stream.py, which is not ours to edit).
        # Temperature is overridden only where the owner's config sets one: some models reject the parameter
        # (first real run: 400 "`temperature` is deprecated for this model").
        if temperature is not None and "temperature" in cfg:
            cfg["temperature"] = temperature
        if max_tokens is not None:
            # Measured on the first real run: the model returns a thinking block before the text and the provider
            # counts it against max_tokens (300 allowed -> ~110 tokens of text). The streamer drops thinking and has
            # no switch for it, so the limit sent is the text limit plus a headroom; budgets elsewhere are unchanged.
            cfg["max_tokens"] = max_tokens + int(os.environ.get("DEEPWIKI_UND_OUT_HEADROOM", "2048"))
        streamer = ChatStreamer.create(provider=self.provider, model=self.model, model_config=cfg)
        parts: list[str] = []
        async for chunk in streamer.respond_stream(prompt):
            parts.append(chunk)
        return "".join(parts)
