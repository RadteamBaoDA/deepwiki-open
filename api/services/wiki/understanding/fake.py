"""Deterministic fake LLM for the understanding tests."""
import json
import re
from collections.abc import Callable
from typing import Any


def _echo_component(prompt: str) -> str:
    key = re.search(r'<component key="([^"]*)"', prompt)
    paths = re.findall(r'<item path="([^"]*)"', prompt)[:3]
    return json.dumps({
        "key": key.group(1) if key else "",
        "purpose": f"Component {key.group(1) if key else ''}",
        "responsibilities": [],
        "key_files": [{"path": p, "role": "main"} for p in paths],
        "interfaces": [], "depends_on": [], "notes": "",
    })


def _echo_plan_a(prompt: str) -> str:
    block = re.search(r"<slots>\n(.*?)\n</slots>", prompt, re.S)
    rows = block.group(1).splitlines() if block else []
    keys = [ln.split(" | ")[0] for ln in rows if " | " in ln]
    return json.dumps({"slots": [{"key": k, "title": k, "importance": "medium"} for k in keys], "topics": []})


def _echo_plan_b(prompt: str) -> str:
    pages = []
    for chunk in prompt.split('<page key="')[1:]:
        key = chunk.split('"', 1)[0]
        files = re.findall(r"^\d+\. (.+?) — ", chunk, re.M)[:3]
        pages.append({"page_key": key, "files": files, "related": []})
    return json.dumps({"pages": pages})


def _outline_lines(prompt: str) -> list[tuple[str, str]]:
    block = re.search(r"<outline>\n(.*?)\n</outline>", prompt, re.S)
    return re.findall(r"^- (.+?): (.*)$", block.group(1), re.M) if block else []


def _source_labels(prompt: str) -> list[str]:
    found = re.findall(r'<source label="([^"]*)"', prompt)
    for group in re.findall(r'<summary of="[^"]*" sources="([^"]*)"', prompt):
        found += [s for s in group.split("; ") if s]
    found += re.findall(r"\| \[([^\]\n]+:\d+-\d+)\]\(\) \|", prompt)
    return list(dict.fromkeys(found))


def _section_text(title: str, purpose: str, label: str | None) -> str:
    text = f"## {title}\n\n{title}: {purpose} This part is described from {label or 'the context'}.\n"
    return text + (f"\nSources: [{label}]()\n" if label else "")


def _echo_write_page(prompt: str) -> str:
    labels = _source_labels(prompt)
    return "\n".join(
        _section_text(t, p, labels[i % len(labels)] if labels else None)
        for i, (t, p) in enumerate(_outline_lines(prompt)))


def _echo_write_section(prompt: str) -> str:
    m = re.search(r'<section title="([^"]*)">', prompt)
    title = m.group(1) if m else ""
    purpose = dict(_outline_lines(prompt)).get(title, "")
    labels = _source_labels(prompt)
    return _section_text(title, purpose, labels[0] if labels else None)


def _echo_brief_capability(prompt: str) -> str:
    lines = [ln for ln in prompt.splitlines() if ln.startswith("[E")]
    pick = next((ln for ln in lines if "entity" in ln), next((ln for ln in lines if ln.startswith("[E1]")), ""))
    name = pick.split("]", 1)[1].strip()[:40] if "]" in pick else ""
    return json.dumps({"name": name, "description": f"Handles {name} [E1].", "actors": []})


def _echo_brief_entity(prompt: str) -> str:
    items = []
    for k, m in enumerate(re.finditer(r'<entity id="([^"]*)" labels="([^"]*)">', prompt), 1):
        names = m.group(2).split("|")
        items.append({"id": m.group(1), "business_name": names[0] or m.group(1),
                      "description": f"Entity [E{k}]."})
    return json.dumps({"items": items})


def _echo_brief_glossary(prompt: str) -> str:
    terms = re.findall(r"<term>([^<]+)</term>", prompt)
    return json.dumps({"items": [{"term": t, "meaning": t} for t in terms]})


def _echo_repair(prompt: str) -> str:
    m = re.search(r"<section>\n(.*?)\n</section>", prompt, re.S)
    allowed = re.search(r"<allowed>(.*?)</allowed>", prompt, re.S)
    label = allowed.group(1).split("\n")[0] if allowed else ""
    return (m.group(1) if m else "") + (f"\n\nSources: [{label}]()\n" if label else "")


# ponytail: one responder per step; later tasks add entries here.
ECHO: dict[str, Callable[[str], str]] = {
    "brief.capability": _echo_brief_capability,
    "brief.entity": _echo_brief_entity,
    "brief.purpose": lambda p: json.dumps({"purpose": "System purpose [C1].", "domain": "Domain [C1]."}),
    "brief.glossary": _echo_brief_glossary,
    "brief.question": lambda p: json.dumps({"answer": "not in the excerpts"}),
    "plan.A": _echo_plan_a,
    "plan.B": _echo_plan_b,
    "write.page": _echo_write_page,
    "write.section": _echo_write_section,
    "write.purpose": lambda p: "## Purpose and Scope\n\nThis page covers the listed sections.\n",
    "repair": _echo_repair,
    "preflight": lambda p: "OK",
    "extract": lambda p: '{"purpose": null, "functions": [], "facts": []}',
    "summarize.reduce": lambda p: '{"purpose": "Merged summary", "key_symbols": []}',
    "rollup.component": _echo_component,
    "rollup.component.part": _echo_component,
    "rollup.group": lambda p: json.dumps({
        "purpose": "Group summary", "domain": "", "architecture_style": "", "main_flows": [], "notes": ""}),
    "rollup.repo": lambda p: json.dumps({
        "purpose": "Repository summary", "domain": "", "architecture_style": "layered",
        "main_flows": [], "notes": ""}),
    "uc.phrase": lambda p: json.dumps({
        "title": "Use case", "goal": "Goal of the use case.",
        "steps": [{"id": i, "text": "The system performs this step."} for i in re.findall(r'<step id="([^"]*)"', p)],
        "exceptions": [{"id": i, "text": "The request is rejected."}
                       for i in re.findall(r'<exception id="([^"]*)"', p)]}),
    "rule.phrase": lambda p: json.dumps({
        "items": [{"id": i, "text": "The condition must hold."} for i in re.findall(r'<rule id="([^"]*)"', p)]}),
    "fn.page": lambda p: "\n".join(
        f"Record {n} is part of the system [E{n}]." for n in re.findall(r"^\[E(\d+)\]", p, re.M)[:5]),
}


class FakeLLM:
    model_id = "fake"

    def __init__(self, script: dict[str, Any] | None = None, *, echo: bool = False):
        self.script: dict[str, Any] = dict(script or {})
        self.echo = echo
        self.calls: list[tuple[str, str, str]] = []
        self._pos: dict[str, int] = {}

    async def __call__(self, prompt: str, *, step: str, temperature: float | None = None,
                       max_tokens: int | None = None) -> str:
        answer = self._answer(prompt, step)
        self.calls.append((step, prompt, answer))
        return answer

    def _answer(self, prompt: str, step: str) -> str:
        if step not in self.script and step.removesuffix(".repair") in self.script:
            step = step.removesuffix(".repair")        # a repair call continues the base step's script
        elif step == "rollup.component.part" and step not in self.script and "rollup.component" in self.script:
            step = "rollup.component"                  # a part call continues the component's script
        if step in self.script:
            s = self.script[step]
            if callable(s):
                return s(prompt)
            if isinstance(s, list):
                i = self._pos.get(step, 0)
                self._pos[step] = i + 1
                return s[min(i, len(s) - 1)]
            return s
        if self.echo:
            base = step.removesuffix(".repair")
            if base in ECHO:
                return ECHO[base](prompt)
        raise KeyError(step)
