"""Use case and rule phrasing (FA-UC-06..08, FA-RUL-04): templates, step lock, slot check.

The model writes sentences only. Code decides which sentence is kept: the step lock keeps the
model's answer only when its ids equal the use case's ids in order; the slot check replaces any
sentence whose numbers, quoted messages, states or roles are not those of its own step (PC-25:
templates exist in en and vi, any other language uses en).
"""
import ast
import asyncio
import json
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from api.logger import get_logger

from api.services.wiki.understanding.actors import is_generic_actor, mentions_generic_actor, neutral_actor
from api.services.wiki.understanding.branches import _lines
from api.services.wiki.understanding.fn_calc import calc_parts, clip, code
from api.services.wiki.understanding.fn_rules import (
    LAYER_ORDER,
    Rule,
    _owner,
    is_code,
    build_state_machines,
    is_collection,
    norm_target,
    validation_text,
)
from api.services.wiki.understanding.fn_usecases import UCException, UseCase
from api.services.wiki.understanding.guards import excerpt
from api.services.wiki.understanding.labels import screen_name, top_business_label
from api.services.wiki.understanding.llm import Run, parse_json_lenient, parse_json_truncated, role_of, tok
from api.services.wiki.understanding.model import Brief, Understanding
from api.services.wiki.understanding.origins import guard_operands, missing_entity, missing_parts
from api.services.wiki.understanding.reach import Reach
from api.services.wiki.understanding.textutil import ai_unsupported, ident_words, join_and

PHRASE_PROMPT_MAX = 4000  # H3: the whole prompt, excerpts are dropped first
EXCERPT_LINES = 5  # +/- source lines around each check or exception
RULE_BATCH = 20
RULE_PROMPT_TOKENS = 6000   # Q2-E1: a rule.phrase prompt stays under min(B, this)
SKELETON_ITEM_TOKENS = 20
MAX_SOURCE_LINES = 20
MAX_EXPRESSION = 120   # L5: a calculation step shows at most this many characters of its expression
STANDARD_CONSTRAINTS = {"required": "rule_required", "max_length": "rule_max_length",
                        "min_length": "rule_min_length", "max": "rule_max", "min": "rule_min"}
MESSAGE_KEYS = {"label", "outcome", "message", "rule", "condition"}
STATE_KEYS = {"from", "to", "state", "states", "values"}
ROLE_KEYS = {"actor", "roles", "role", "subjects"}
EXC_TEMPLATE = {"guard": "exc_guard", "validation": "exc_validation", "permission": "exc_permission",
                "error_handler": "exc_error_handler"}
OP_VERBS = {
    "en": {"create": "creates", "update": "updates", "delete": "deletes"},
    "vi": {"create": "tạo", "update": "cập nhật", "delete": "xóa"},
}

TEMPLATES: dict[str, dict[str, str]] = {
    "en": {
        "actor_action": "{actor} opens {screen} and chooses \"{label}\".",
        "actor_screen": "{actor} opens {screen}.",
        "actor_endpoint": "{actor} calls {label}.",
        "actor_job": "The system runs the scheduled job ({label}).",
        "actor_consumer": "The system receives a message on {label}.",
        "no_screen": "the screen",
        "actor_submit": "{actor} submits {screen}.",
        "actor_start": "{actor} starts \"{title}\" on {screen}.",
        "trigger_chooses": "{actor} chooses \"{label}\" on {screen}",
        "trigger_submits": "{actor} submits {screen}",
        "trigger_starts": "{actor} starts \"{title}\" on {screen}",
        "validate_input": "The system checks the entered data ({rules}).",
        "validate_request": "The system validates the request.",
        "check": "The system checks that the request does not break this rule: {rule}.",
        "check_plain": "The system checks a condition that the request must meet.",
        "check_verify": "The system checks {subject}.",
        "check_exists": "The system verifies that {subject} exists.",
        "when_only": "(only when `{when}`)",
        "transition_to": "{entity} changes to {to}.",
        "transition_plain": "The state of {entity} changes.",
        "read": "The system reads {entity}.",
        "calculate": "The system calculates {target} ({rule}).",
        "calculate_long": "The system recalculates {target}.",
        "write": "The system {op_verb} {entity}{fields}.",
        "write_may": "The system may {op_verb} {entity}{fields}{gate}.",
        "eff_fields": " ({fields})",
        "eff_when": " when {gate}",
        "exc_then": "{result}; the system then {action}",
        "exc_redirect": "any of the {checks} checks of this step fails",
        "transition_set": "sets {entity} to {to}",
        "transition": "{entity} changes from {from} to {to}.",
        "notify": "The system sends a notification by {channel}.",
        "publish": "The system publishes a message to {topic}.",
        "call_external": "The system calls {system}.",
        "result": "The system shows \"{message}\" and opens {screen}.",
        "result_no_message": "The system opens {screen}.",
        "result_no_screen": "The system shows \"{message}\".",
        "exc_guard": "If the condition is not met, the system shows \"{outcome}\".",
        "exc_rejected": "If the condition is not met, the request is rejected ({type}).",
        "exc_validation": "If {field} is invalid, the system shows \"{outcome}\".",
        "exc_permission": "If the user does not have the required role, the action is denied.",
        "exc_error_handler": "If the request fails, the system shows \"{outcome}\".",
        "rule_required": "{label} is required.",
        "rule_max_length": "{label} must be at most {value} characters.",
        "rule_min_length": "{label} must be at least {value} characters.",
        "rule_max": "{label} must be at most {value}.",
        "rule_min": "{label} must be at least {value}.",
        "rule_fallback": "Condition: `{condition}`",
        "rule_unworded": "The condition of this rule could not be worded in business terms.",
        "calc_plain": "{target} is calculated as {expr}.",
        "calc_cond": "{target} is {then} when {cond}, otherwise {other}.",
        "calc_code": "{target} is calculated in code (see Traceability).",
        "guard_message": "Rejected with \"{message}\"",
        "guard_when": " when {condition}",
        "guard_bare": "Rejected when {condition}",
        "guard_rejected": "Rejected",
        "guard_http": " (HTTP {status})",
        "guard_neutral": " (condition: {condition})",
        "read_changed": "the {subject} changed between the first read and the locked read",
        "not_found": "the {entity} is not found",
        "glue_or": " or ",
        "glue_and": " and ",
        "exc_guard_when": "If {condition}, the system shows \"{outcome}\".",
        "guard_code": " (code {code})",
        "rule_transition": "{entity} can change from {from} to {to}.",
        "any_state": "any state",
        "ts_main": "Perform the use case with valid data.",
        "ts_exception": "{condition_text}",
        "ts_boundary": "Enter boundary values for {field}.",
        "ts_role": "A user with role {role} tries the action.",
        "ts_state": "{entity} is in state {state}.",
        "ts_title_main": "{use_case}: main flow",
        "ts_title_exception": "Exception {id}: {kind}",
        "ts_title_boundary": "Boundary values of {field}",
        "ts_title_role": "Role {role} without permission",
        "ts_title_state": "{field} is {state}",
        "ts_given_main": "{actor} runs {label} with valid input",
        "ts_given_field": "{field} is invalid",
        "ts_given_rule": "the rule is violated",
        "ts_expect_main": "the postconditions hold",
        "ts_expect_exception": "{outcome}; no data changed",
        "ts_rejected_http": "The request is rejected (HTTP {status})",
        "ts_expect_outcome": "{outcome}",
        "ts_expect_boundary": "values inside the bounds are accepted, values outside are rejected",
        "ts_expect_role": "action denied, no data changed",
        "ts_expect_state": "action rejected, no data changed",
    },
    "vi": {
        "actor_action": "{actor} mở {screen} và chọn \"{label}\".",
        "actor_screen": "{actor} mở {screen}.",
        "actor_endpoint": "{actor} gọi {label}.",
        "actor_job": "Hệ thống chạy công việc theo lịch ({label}).",
        "actor_consumer": "Hệ thống nhận một thông điệp trên {label}.",
        "no_screen": "màn hình",
        "actor_submit": "{actor} gửi {screen}.",
        "actor_start": "{actor} bắt đầu \"{title}\" trên {screen}.",
        "trigger_chooses": "{actor} chọn \"{label}\" trên {screen}",
        "trigger_submits": "{actor} gửi {screen}",
        "trigger_starts": "{actor} bắt đầu \"{title}\" trên {screen}",
        "validate_input": "Hệ thống kiểm tra dữ liệu đã nhập ({rules}).",
        "validate_request": "Hệ thống kiểm tra tính hợp lệ của yêu cầu.",
        "check": "Hệ thống kiểm tra yêu cầu không vi phạm quy tắc này: {rule}.",
        "check_plain": "Hệ thống kiểm tra một điều kiện mà yêu cầu phải đáp ứng.",
        "check_verify": "Hệ thống kiểm tra {subject}.",
        "check_exists": "Hệ thống xác minh {subject} tồn tại.",
        "when_only": "(chỉ khi `{when}`)",
        "transition_to": "{entity} chuyển sang {to}.",
        "transition_plain": "Trạng thái của {entity} thay đổi.",
        "read": "Hệ thống đọc {entity}.",
        "calculate": "Hệ thống tính {target} ({rule}).",
        "calculate_long": "Hệ thống tính lại {target}.",
        "write": "Hệ thống {op_verb} {entity}{fields}.",
        "write_may": "Hệ thống có thể {op_verb} {entity}{fields}{gate}.",
        "eff_fields": " ({fields})",
        "eff_when": " khi {gate}",
        "exc_then": "{result}; sau đó hệ thống {action}",
        "exc_redirect": "một trong {checks} kiểm tra của bước này thất bại",
        "transition_set": "chuyển {entity} sang {to}",
        "transition": "{entity} chuyển từ {from} sang {to}.",
        "notify": "Hệ thống gửi thông báo qua {channel}.",
        "publish": "Hệ thống gửi thông điệp tới {topic}.",
        "call_external": "Hệ thống gọi {system}.",
        "result": "Hệ thống hiển thị \"{message}\" và mở {screen}.",
        "result_no_message": "Hệ thống mở {screen}.",
        "result_no_screen": "Hệ thống hiển thị \"{message}\".",
        "exc_guard": "Nếu điều kiện không được đáp ứng, hệ thống hiển thị \"{outcome}\".",
        "exc_rejected": "Nếu điều kiện không được đáp ứng, yêu cầu bị từ chối ({type}).",
        "exc_validation": "Nếu {field} không hợp lệ, hệ thống hiển thị \"{outcome}\".",
        "exc_permission": "Nếu người dùng không có vai trò cần thiết, thao tác bị từ chối.",
        "exc_error_handler": "Nếu yêu cầu thất bại, hệ thống hiển thị \"{outcome}\".",
        "rule_required": "{label} là bắt buộc.",
        "rule_max_length": "{label} tối đa {value} ký tự.",
        "rule_min_length": "{label} tối thiểu {value} ký tự.",
        "rule_max": "{label} tối đa {value}.",
        "rule_min": "{label} tối thiểu {value}.",
        "rule_fallback": "Điều kiện: `{condition}`",
        "rule_unworded": "Không thể diễn đạt điều kiện của quy tắc này bằng ngôn ngữ nghiệp vụ.",
        "calc_plain": "{target} được tính bằng {expr}.",
        "calc_cond": "{target} là {then} khi {cond}, ngược lại là {other}.",
        "calc_code": "{target} được tính trong mã nguồn (xem Traceability).",
        "guard_message": "Bị từ chối với \"{message}\"",
        "guard_when": " khi {condition}",
        "guard_bare": "Bị từ chối khi {condition}",
        "guard_rejected": "Bị từ chối",
        "guard_http": " (HTTP {status})",
        "guard_neutral": " (điều kiện: {condition})",
        "read_changed": "{subject} đã thay đổi giữa lần đọc đầu tiên và lần đọc có khóa",
        "not_found": "không tìm thấy {entity}",
        "glue_or": " hoặc ",
        "glue_and": " và ",
        "exc_guard_when": "Nếu {condition}, hệ thống hiển thị \"{outcome}\".",
        "guard_code": " (mã {code})",
        "rule_transition": "{entity} có thể chuyển từ {from} sang {to}.",
        "any_state": "bất kỳ trạng thái nào",
        "ts_main": "Thực hiện use case với dữ liệu hợp lệ.",
        "ts_exception": "{condition_text}",
        "ts_boundary": "Nhập giá trị biên cho {field}.",
        "ts_role": "Người dùng có vai trò {role} thực hiện thao tác.",
        "ts_state": "{entity} đang ở trạng thái {state}.",
        "ts_title_main": "{use_case}: luồng chính",
        "ts_title_exception": "Ngoại lệ {id}: {kind}",
        "ts_title_boundary": "Giá trị biên của {field}",
        "ts_title_role": "Vai trò {role} không có quyền",
        "ts_title_state": "{field} ở trạng thái {state}",
        "ts_given_main": "{actor} thực hiện {label} với dữ liệu hợp lệ",
        "ts_given_field": "{field} không hợp lệ",
        "ts_given_rule": "quy tắc bị vi phạm",
        "ts_expect_main": "các hậu điều kiện được đáp ứng",
        "ts_expect_exception": "{outcome}; không có dữ liệu nào bị thay đổi",
        "ts_rejected_http": "Yêu cầu bị từ chối (HTTP {status})",
        "ts_expect_outcome": "{outcome}",
        "ts_expect_boundary": "giá trị trong biên được chấp nhận, giá trị ngoài biên bị từ chối",
        "ts_expect_role": "thao tác bị từ chối, không có dữ liệu nào bị thay đổi",
        "ts_expect_state": "thao tác bị từ chối, không có dữ liệu nào bị thay đổi",
    },
}

_CODE_TEXT = re.compile(r"[=!<>]=|\bis (?:not )?None\b|\bNone\b|[`\[\]{}]|\w\.\w|\w\(|\bawait\b|\w_\w")


def code_like(text: str, messages: set[str] | frozenset[str] = frozenset()) -> bool:
    """O2: the text carries source code (operators, calls, `a.b`, snake_case names) outside quotes and outside the
    given messages (those are shown verbatim)."""
    for m in sorted(messages, key=len, reverse=True):
        text = text.replace(m, " ")
    return bool(_CODE_TEXT.search(_QUOTE_RE.sub(" ", text)))


_MAY_RE = re.compile(r"\b(?:may|might|can|if|when)\b|có thể|nếu|khi", re.I)
_QUOTE_RE = re.compile(r'"([^"]*)"|“([^”]*)”|«([^»]*)»')


class IdText(BaseModel):
    id: str
    text: str


class PhraseOut(BaseModel):
    title: str
    goal: str
    steps: list[IdText]
    exceptions: list[IdText]


class RulePhraseOut(BaseModel):
    items: list[IdText]


_TEXT_KEYS = ("text", "sentence", "statement", "description", "value")
_RULE_LIST_KEYS = ("items", "rules", "sentences", "statements", "results")


def _sentence(x: Any) -> str:
    if isinstance(x, str):
        return x.strip()
    if isinstance(x, dict):
        for k in _TEXT_KEYS:
            if isinstance(x.get(k), str) and x[k].strip():
                return x[k].strip()
    return ""


def _id_texts(v: Any, ids: list[str]) -> list[IdText] | None:
    """D3: id/text pairs from the shapes a model gives: a list of {id, text}, a list of strings in id order, an
    object keyed by id. Entries without a sentence are dropped. None when the value is none of these."""
    if isinstance(v, dict):
        pairs = [IdText(id=str(k), text=_sentence(x)) for k, x in v.items() if _sentence(x)]
        return pairs or None
    if not isinstance(v, list):
        return None
    out: list[IdText] = []
    for i, x in enumerate(v):
        text = _sentence(x)
        if not text:
            continue
        given = str(x["id"]) if isinstance(x, dict) and x.get("id") is not None else ""
        out.append(IdText(id=given or (ids[i] if i < len(ids) else f"?{i}"), text=text))
    return out or None


def _find(obj: Any, key: str) -> dict | None:
    """The object that holds `key`: the answer itself or the single object wrapped inside it."""
    if isinstance(obj, dict):
        if key in obj:
            return obj
        inner = [x for x in obj.values() if isinstance(x, dict)]
        if len(inner) == 1:
            return _find(inner[0], key)
    return None


def normalize_phrase(obj: Any, step_ids: list[str], exc_ids: list[str]) -> PhraseOut | None:
    """D3: PhraseOut from a parsed answer, or None when no steps can be read from it (then a repair call).
    The step lock and the slot check run later on what is returned."""
    holder = _find(obj, "steps")
    if holder is None:
        return None
    steps = _id_texts(holder.get("steps"), step_ids)
    if steps is None and step_ids:
        return None
    exc = _id_texts(holder.get("exceptions"), exc_ids) or []

    def text(k: str) -> str:
        v = holder.get(k)
        return " ".join(str(x) for x in v) if isinstance(v, list) else (v if isinstance(v, str) else "")
    return PhraseOut(title=text("title"), goal=text("goal"), steps=steps or [], exceptions=exc)


def normalize_rules(obj: Any, ids: list[str]) -> RulePhraseOut | None:
    items: list[IdText] | None = None
    if isinstance(obj, list):
        items = _id_texts(obj, ids)
    elif isinstance(obj, dict):
        for k in _RULE_LIST_KEYS:
            if k in obj:
                items = _id_texts(obj[k], ids)
                break
        else:
            if set(obj) & set(ids):
                items = _id_texts(obj, ids)
            else:
                inner = [x for x in obj.values() if isinstance(x, (dict, list))]
                if len(inner) == 1:
                    return normalize_rules(inner[0], ids)
    return RulePhraseOut(items=items) if items else None


async def _ask(run: Run, prompt: str, schema: type[BaseModel], normalize: Callable[[Any], Any], *,
               step: str, max_tokens: int | None = None) -> Any:
    """D3: one call; the answer is parsed and normalized here. A repair call only when nothing usable parses."""
    text = await run.call(prompt, step=step, max_tokens=max_tokens)
    obj = parse_json_lenient(text)
    if obj is None:
        obj = parse_json_truncated(text)
    got = normalize(obj) if obj is not None else None
    if got is not None:
        return got
    return await run.parse_json(text, schema, step=step, max_tokens=max_tokens)


class _Slots(dict):
    def __missing__(self, key: str) -> str:
        return ""


def _tpl(language: str) -> dict[str, str]:
    return TEMPLATES.get(language, TEMPLATES["en"])


def _lang(language: str) -> str:
    return language if language in TEMPLATES else "en"


def _norm_name(name: str) -> str:
    return " ".join(re.split(r"[\s_\-]+", name.strip().lower()))


COMMON = frozenset({"user", "new", "open", "done", "active", "any", "all", "none", "default", "system", "public"})
_INFLECTION = r"(?:es|s|ed|d|ing)?"  # R-3: `users`, `completed`, `cancelled`-style endings on a name


def _mentions(text: str, name: str) -> bool:
    """On word boundaries; `_`, `-` and space are one separator; an English inflection ending (s, es, d, ed, ing)
    may follow; names under 3 letters never match. Case-insensitive, except a COMMON word (R-3) only in its stored case."""
    if sum(c.isalpha() for c in name) < 3:
        return False
    parts = [re.escape(p) for p in re.split(r"[\s_\-]+", name.strip()) if p]
    if not parts:
        return False
    flags = 0 if name.strip().lower() in COMMON else re.I
    pattern = r"(?<![^\W_])" + r"[\s_\-]+".join(parts) + _INFLECTION + r"(?![^\W_])"
    return re.search(pattern, text, flags) is not None


def _vocab(brief: Brief | None, u: Understanding | None = None) -> tuple[set[str], set[str]]:
    """Known state names and role names. States (R-2): values of the status-named fields, as fn_rules builds the
    state machines, plus the from/to values of transition facts; the Brief's first enum field is not a status.
    Roles: Brief actors plus auth.role keys and permission subjects."""
    states: set[str] = set()
    roles = {a.name for a in brief.actors if a.name and not is_generic_actor(a.name)} if brief else set()   # S3
    if u is not None:
        states.update(s for sm in build_state_machines(u, []) for s in sm.states if s)
        for f in u.facts_of("rule.state_transition"):
            frm = f.attrs.get("from")
            for s in ([frm] if isinstance(frm, str) else list(frm or [])) + [f.attrs.get("to")]:
                if s:
                    states.add(str(s))
        roles |= {f.key for f in u.facts_of("auth.role") if f.key}
        roles |= {str(f.attrs["subject"]) for f in u.facts_of("auth.permission") if f.attrs.get("subject")}
    return states, roles


def _screen_name(u: Understanding, screen: Any) -> str:
    if not screen:
        return ""
    return screen_name(u, str(screen))


def _entity_name(brief: Brief | None, name: Any) -> str:
    if not name:
        return ""
    for e in (brief.entities if brief else []):
        if e.name == name:
            return e.business_name or e.name
    return str(name)


_CLASS_SUFFIX = frozenset({"create", "update", "read", "request", "response", "patch", "payload", "input", "output",
                           "schema", "dto", "filter", "in", "out", "body", "model"})


def _flat(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def _bound_entity(u: Understanding, owner: str) -> str | None:
    """O6: the data entity a class belongs to: the class itself, or the entity its name starts with and only
    schema words follow (`TaskCreate` -> `Task`)."""
    names = sorted((f.key for f in u.facts_of("data.entity")), key=len, reverse=True)
    if owner in names:
        return owner
    for n in names:
        rest = ident_words(owner[len(n):]) if owner.startswith(n) else None
        if rest and all(w in _CLASS_SUFFIX for w in rest):
            return n
    return None


def field_label(u: Understanding, target: str, fact_ids: list[str] | tuple[str, ...] = (),
                brief: Brief | None = None) -> str:
    """O6: the business label of a validated field. A label reaches a field only (a) from the UI field that the
    fact itself validates (same file, same full name), or (b) from a UI field of a screen whose entries write the
    entity of the field's class, with the same bare name. It is never shared between two classes because the field
    names are equal. Without a label a class-owned field is `<Class label> <field words>` (`Task title`); a bare
    name with no label stays the target (the caller words it)."""
    facts = [f for f in map(u.fact, fact_ids) if f is not None]
    for f in facts:
        raw = str(f.attrs.get("target") or "")
        for fld in u.facts_of("ui.field"):
            name = str(fld.attrs.get("name") or fld.key.split(":")[-1])
            if fld.path == f.path and _flat(name) == _flat(raw):
                top = top_business_label(u.labels.get(fld.id, []))
                if top:
                    return top.text
    owner = next((_owner(u, str(f.attrs.get("target") or "")) for f in facts
                  if "." in str(f.attrs.get("target") or "")), "")
    leaf = _flat(target)
    if not owner:   # a bare name: only a UI field of a screen that reaches code in the fact's own directory
        dirs = {str(Path(f.path).parent) for f in facts}
        screens = {e.screen for e in u.entries if e.screen and any(
            str(Path(u.functions[fid].path).parent) in dirs for fid in e.reach if fid in u.functions)}
        for fld in u.facts_of("ui.field"):
            if fld.attrs.get("screen") in screens and _flat(str(fld.attrs.get("name") or "")) == leaf:
                top = top_business_label(u.labels.get(fld.id, []))
                if top:
                    return top.text
        return target
    entity = _bound_entity(u, owner)
    classes = {str(c) for c in (owner, entity) if c}
    screens = {e.screen for e in u.entries if e.screen and (
        (entity and e.entities.get(entity))
        or any(c in classes for fid in e.reach for _, c in u.type_uses.get(fid, [])))}   # screen -> handler -> class
    for fld in u.facts_of("ui.field"):
        if fld.attrs.get("screen") in screens and _flat(str(fld.attrs.get("name") or "")) == leaf:
            top = top_business_label(u.labels.get(fld.id, []))
            if top:
                return top.text
    cls = _entity_name(brief, entity) if entity else " ".join(
        w for w in ident_words(owner) if w not in _CLASS_SUFFIX) or " ".join(ident_words(owner))
    if len(cls.split()) > 4:   # a description, not a name
        cls = " ".join(ident_words(entity or owner))
    field = " ".join(ident_words(str(next((f.attrs.get("target") for f in facts if f.attrs.get("target")), target))
                                 .split(".")[-1]))
    return f"{cls[:1].upper()}{cls[1:]} {field.lower()}".strip()


def _target_label(u: Understanding, target: str, fact_ids: list[str] | tuple[str, ...] = (),
                  brief: Brief | None = None) -> str:
    """Label of a validated field (see `field_label`); with no facts the target itself, never a label of another
    class that happens to have a field of the same name."""
    return field_label(u, target, fact_ids, brief)


def _fact_text(u: Understanding, fid: str) -> str:
    f = u.fact(fid)
    if f is None:
        return ""
    if f.kind == "rule.validation" and not f.attrs.get("message"):   # L4: never the raw key
        return validation_text(str(f.attrs.get("target") or ""), {str(f.attrs.get("constraint")): f.attrs.get("value")},
                               str(f.attrs.get("constraint") or ""), collection=is_collection(f.quote))
    return str(f.attrs.get("message") or f.attrs.get("condition_text") or f.attrs.get("expression_text") or f.key)


def _plain_text(u: Understanding, fid: str) -> str:
    """O2: the message of a guard fact; its condition or expression is source code and is never printed in a step."""
    f = u.fact(fid)
    return str(f.attrs.get("message") or "") if f is not None else ""


def _txt(value: Any, one: Callable[[Any], str] = str, sep: str = ", ") -> str:
    """Slot value as text: a merged step carries lists (I-7), written as `a, b`."""
    items = value if isinstance(value, (list, tuple)) else [value]
    return sep.join(dict.fromkeys(t for t in (one(x) for x in items if x not in (None, "")) if t))


def _as_items(v: Any) -> list:
    return list(v) if isinstance(v, (list, tuple)) else [v]


def _step_slots(u: Understanding, brief: Brief | None, s: Any) -> dict[str, str]:
    sl = s.slots
    if s.type == "actor_action":
        return {"actor": str(sl.get("actor") or ""), "screen": _screen_name(u, sl.get("screen")),
                "label": _txt(sl.get("label"), sep=" or "), "kind": _txt(sl.get("trigger_kind")),
                "mode": next((str(m) for m in _as_items(sl.get("mode")) if m), ""), "title": _txt(sl.get("title"), sep=" or ")}
    if s.type == "validate_input":
        return {"rules": "; ".join(dict.fromkeys(_fact_text(u, f) for f in s.facts))}
    if s.type == "check":
        subjects = ", ".join(str(x) for x in sl.get("subjects") or [])
        shown = _txt(sl.get("shown"), sep="; ")   # X1/B3: a catcher on the way answers with its own message
        return {"subject": subjects, "kind": str(sl.get("kind") or ""),
                "rule": shown or "; ".join(dict.fromkeys(t for t in (_plain_text(u, f) for f in s.facts) if t))}
    if s.type == "read":
        return {"entity": _txt(sl.get("entity"), lambda x: _entity_name(brief, x))}
    if s.type == "calculate":
        texts = []
        for target in dict.fromkeys(str(t) for t in _as_items(sl.get("target")) if t):   # L5: a list is never printed
            if "." in target:
                ent, fld = target.rsplit(".", 1)
                texts.append(f"{_entity_name(brief, ent)} {' '.join(ident_words(fld))}")
            else:
                texts.append(" ".join(ident_words(target)))
        texts = [t for t in texts if not any(o != t and o.lower().endswith(t.lower()) for o in texts)]
        return {"target": ", ".join(dict.fromkeys(texts)),
                "rule": "; ".join(dict.fromkeys(t for t in (_plain_text(u, f) for f in s.facts) if t))}
    if s.type == "write":
        return {"entity": _txt(sl.get("entity"), lambda x: _entity_name(brief, x)), "op": _txt(sl.get("op"), sep="/"),
                "conditional": "yes" if sl.get("conditional") else "",
                "fields": ", ".join(" ".join(ident_words(str(f))) for f in sl.get("fields") or []),
                "gate": str(sl.get("gate") or "")}
    if s.type == "transition":
        return {"entity": _txt(sl.get("entity"), lambda x: _entity_name(brief, x)), "from": _txt(sl.get("from")),
                "to": _txt(sl.get("to"))}
    if s.type == "notify":
        return {"channel": _txt(sl.get("channel"))}
    if s.type == "publish":
        return {"topic": _txt(sl.get("topic"))}
    if s.type == "call_external":
        return {"system": _txt(sl.get("system"))}
    if s.type == "result":
        return {"screen": _screen_name(u, sl.get("screen")), "message": str(sl.get("message") or "")}
    return {}


def _exc_slots(u: Understanding, x: UCException) -> dict[str, str]:
    if x.redirect:
        return {"outcome": x.outcome, "checks": str(x.checks)}
    if x.kind == "guard":
        return {"outcome": x.outcome, "condition": x.condition, "type": x.error_type, "when": x.when}
    if x.kind == "validation":
        return {"field": _target_label(u, x.field or "", x.facts, u.brief), "outcome": x.outcome}
    return {"outcome": x.outcome}


def slot_text(uc: UseCase, u: Understanding) -> dict[str, dict[str, str]]:
    """Business wording of every slot, per step and exception id (screens, fields, entities; text as given)."""
    out = {s.id: _step_slots(u, u.brief, s) for s in uc.steps}
    out.update({x.id: _exc_slots(u, x) for x in uc.exceptions})
    for s in uc.steps:   # S5: a guard check says in which direction the source condition rejects
        info = uc.rule_info.get(str(s.slots.get("rule") or "")) if s.type == "check" and s.slots.get("kind") == "condition" else None
        if info and info.get("form") == "reject" and info.get("condition"):
            out[s.id]["rejected_when"] = info["condition"]
    return out


def conditional_effect_text(u: Understanding, uc: UseCase, entity: str, shown: str, language: str) -> str:
    """X2/1: an entry of "Side effects (conditional)": the entity, the fields its write assigns and its gate (template only)."""
    step = next((s for s in uc.steps if s.type == "write" and s.slots.get("conditional") and entity in _as_items(s.slots.get("entity"))), None)
    if step is None:
        return shown
    sl, tpls = _step_slots(u, u.brief, step), _tpl(language)
    return (shown + (tpls["eff_fields"].format_map(sl) if sl.get("fields") else "")
            + (tpls["eff_when"].format_map(sl) if sl.get("gate") else ""))


def then_clause(u: Understanding, step: Any, language: str) -> str:
    """X2/12: what the system does after a rejection, as a clause for `exc_then` (template only)."""
    sl = _step_slots(u, u.brief, step)
    if step.type == "transition":
        to = sl.get("to", "")
        sentence = template_sentence(step.model_copy(update={"slots": {**step.slots, "from": []}}), {**sl, "from": ""}, language)
        if to and not code_like(to):
            sentence = _tpl(language).get("transition_set", "").format_map(_Slots(entity=sl.get("entity", ""), to=to)) or sentence
    else:
        sentence = template_sentence(step, sl, language)
    for prefix in ("The system ", "Hệ thống "):
        if sentence.startswith(prefix):
            sentence = sentence[len(prefix):]
    return sentence.rstrip(".").strip()


def template_sentence(item: Any, slots: dict[str, str], language: str) -> str:
    tpls = _tpl(language)
    data = _Slots(slots)
    if isinstance(item, UCException):
        key = "exc_redirect" if item.redirect else EXC_TEMPLATE[item.kind]
        if key == "exc_guard" and not data.get("outcome") and data.get("type"):
            key = "exc_rejected"
    else:
        key = item.type
        if key == "check" and data.get("kind") == "request":
            key = "validate_request"
        elif key == "transition" and (not data.get("to") or code_like(data["to"])):   # O2: never `to datetime.now(UTC)`
            key = "transition_plain"
        elif key == "transition" and not data.get("from"):
            key = "transition_to"
        elif key == "check" and not data.get("rule"):   # O2: a guard with no message is not printed as code
            key = "check_verify" if data.get("subject") else "check_plain"
            if key == "check_verify" and _MISSING.fullmatch(str(data.get("rejected_when") or "").strip()):
                key = "check_exists"   # N: a guard that rejects `x is None` / `not x` verifies that x exists
            if key in ("check_verify", "check_exists"):
                data["subject"] = join_and(list(dict.fromkeys(" ".join(ident_words(x.strip())) for x in data["subject"].split(",") if x.strip())), _lang(language))   # X4/2f
        elif key == "calculate" and (len(data.get("rule", "")) > MAX_EXPRESSION or not data.get("rule")):   # L5
            key = "calculate_long"
        if key == "check" and data.get("rule"):   # X4/2c: an error code is worded, never printed raw
            data["rule"] = "; ".join(" ".join(ident_words(x)) if is_code(x) else x for x in (p.strip() for p in data["rule"].split("; ")) if x)
        if key == "actor_action" and data.get("kind") in ("endpoint", "job", "consumer"):
            key = f"actor_{data['kind']}"
        elif key == "actor_action" and data.get("mode") in ("submits", "starts"):
            key = "actor_submit" if data["mode"] == "submits" else "actor_start"
            data["screen"] = data.get("screen") or tpls["no_screen"]
        elif key == "actor_action" and not data.get("label"):
            key = "actor_screen"
        elif key == "result" and not data.get("message"):
            key = "result_no_message"
        elif key == "result" and not data.get("screen"):
            key = "result_no_screen"
        if key == "write":
            data["entity"] = join_and([x.strip() for x in str(data.get("entity", "")).split(", ") if x.strip()], _lang(language))   # X4/2e: a text list says "A and B"
            data["fields"] = tpls["eff_fields"].format_map(data) if data.get("fields") else ""
            verbs = OP_VERBS[_lang(language)]
            if data.get("conditional") and _lang(language) == "en":   # M4: `may` takes the base verb
                verbs = {k: v.removesuffix("s") for k, v in verbs.items()}
            data["op_verb"] = "/".join(dict.fromkeys(verbs[o] for o in data.get("op", "").split("/") if o in verbs))
            if data.get("conditional"):
                key = "write_may"
                data["gate"] = tpls["eff_when"].format_map(data) if data.get("gate") else ""
    text = tpls[key].format_map(data)
    if isinstance(item, UCException) and data.get("when"):   # O4: a guard inside a branch says so
        text = f"{text} {tpls['when_only'].format_map(data)}"
    return text


def trigger_label(uc: UseCase) -> str:
    """L3: the trigger's label text; a use case with no label text (only a handler name) shows its title instead."""
    return uc.title if uc.trigger_mode in ("submits", "starts") else uc.trigger.get("label", "")


def trigger_text(uc: UseCase, screen: str, language: str = "en") -> str:
    """L3: the trigger of a UI use case as one phrase, the same one as its first step; "" for other triggers."""
    if not uc.trigger_mode:
        return ""
    return _tpl(language)[f"trigger_{uc.trigger_mode}"].format_map(_Slots(
        actor=", ".join(uc.actors), label=uc.trigger.get("label", ""), title=uc.title,
        screen=screen or _tpl(language)["no_screen"]))


def allowed_tokens(item: Any, slots: dict[str, str]) -> dict[str, set[str]]:
    """Tokens a sentence about this item may use: numbers, quoted messages, states, roles."""
    numbers = {n for v in slots.values() for n in re.findall(r"\d+", v)}
    messages: set[str] = set()
    states: set[str] = set()
    roles: set[str] = set()
    for key, value in slots.items():
        if not value:
            continue
        if key in MESSAGE_KEYS:
            messages.add(value)
            messages.update(p.strip() for p in value.split("; "))
        elif key in STATE_KEYS:
            states.update(p.strip() for p in value.split(", "))
        elif key in ROLE_KEYS:
            roles.update(p.strip() for p in value.split(", "))
    own_message = getattr(item, "message", None)
    if own_message:
        messages.add(own_message)
    return {"numbers": numbers, "messages": messages - {""}, "states": states - {""}, "roles": roles - {""}}


def slot_violation(sentence: str, allowed: dict[str, set[str]], *, all_states: set[str], all_roles: set[str]) -> str:
    """Q2-F: why `slot_check` refuses a sentence (the offending number, quoted text, state or role); "" when it passes."""
    if not sentence.strip():
        return "the sentence is empty"
    if bad := [n for n in dict.fromkeys(re.findall(r"\d+", sentence)) if n not in allowed["numbers"]]:
        return f"the number {', '.join(bad)} is not in the rule or its source lines"
    for m in _QUOTE_RE.finditer(sentence):
        quoted = next(g for g in m.groups() if g is not None)
        if quoted not in allowed["messages"]:
            return f'the quoted text "{quoted}" is not in the rule or its source lines'
    for kind, names, ok in (("state", all_states, allowed["states"]), ("role", all_roles, allowed["roles"])):
        ok_norm = {_norm_name(x) for x in ok}
        for n in names:
            if _mentions(sentence, n) and _norm_name(n) not in ok_norm:
                return f"the {kind} {n} is not a {kind} of this rule or its source lines"
    return ""


def slot_check(sentence: str, allowed: dict[str, set[str]], *, all_states: set[str], all_roles: set[str]) -> bool:
    """FA-UC-08: numbers, quoted texts, state names and role names must be those of the item."""
    return not slot_violation(sentence, allowed, all_states=all_states, all_roles=all_roles)


_SYSTEM = (
    "You write the business wording of one use case in {language}. One sentence per given step id and "
    "exception id, in the given order; do not add, remove or reorder ids; no code identifiers, file paths "
    "or framework names; keep numbers, quoted messages, states and roles exactly as given; a step with "
    "conditional=yes does not always happen: write it with \"may\" and never mention it in the title or the goal. "
    "JSON only: "
    "{{\"title\": verb + object, \"goal\": one sentence, \"steps\": [{{\"id\", \"text\"}}], "
    "\"exceptions\": [{{\"id\", \"text\"}}]}}."
)


def _attr(value: str) -> str:
    return value.replace('"', "'")


def _actors_attr(uc: UseCase) -> str:
    """S3: the title/goal prompt names only roles from a permission fact, never a generic actor word."""
    roles = [a for a in uc.actors if not is_generic_actor(a)]
    return f' actors="{_attr(", ".join(roles))}"' if roles else ""


def _render_phrase(uc: UseCase, slots: dict[str, dict[str, str]], digest: str,
                   excerpts: dict[str, str], language: str) -> str:
    lines = [_SYSTEM.format(language=language), "", digest, "",
             f'<use_case id="{_attr(uc.id)}" kind="{uc.kind}"{_actors_attr(uc)} '
             f'trigger="{_attr(trigger_label(uc))}" />']
    for s in uc.steps:
        body = "; ".join(f"{k}={v}" for k, v in slots.get(s.id, {}).items() if v)
        lines.append(f'<step id="{s.id}" type="{s.type}">{body}</step>')
    for x in uc.exceptions:
        body = "; ".join(f"{k}={v}" for k, v in slots.get(x.id, {}).items() if v)
        lines.append(f'<exception id="{x.id}" kind="{x.kind}">{body}</exception>')
    if excerpts:
        lines.append("<conditions>")
        lines.extend(f'<cond id="{k}">\n{v}\n</cond>' for k, v in excerpts.items())
        lines.append("</conditions>")
    skeleton = {"title": "<verb + object>", "goal": "<one sentence>",
                "steps": [{"id": s.id, "text": "<sentence>"} for s in uc.steps],
                "exceptions": [{"id": x.id, "text": "<sentence>"} for x in uc.exceptions]}
    lines += ["Answer with exactly this JSON object, every text replaced by its sentence:",
              json.dumps(skeleton, ensure_ascii=False)]
    return "\n".join(lines)


def build_phrase_prompt(uc: UseCase, slots: dict[str, dict[str, str]], digest: str,
                        excerpts: dict[str, str], language: str) -> str:
    """Drops the largest excerpts until the whole prompt is at most PHRASE_PROMPT_MAX tokens."""
    kept = dict(excerpts)
    while True:
        prompt = _render_phrase(uc, slots, digest, kept, language)
        if tok(prompt) <= PHRASE_PROMPT_MAX or not kept:
            return prompt
        del kept[max(kept, key=lambda k: len(kept[k]))]


def _lines(root: str, path: str) -> list[str]:
    try:
        return (Path(root) / path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []


def _excerpts(u: Understanding, uc: UseCase) -> dict[str, str]:
    cache: dict[str, list[str]] = {}
    pairs = [(s.id, s.facts) for s in uc.steps if s.type == "check"] + [(x.id, x.facts) for x in uc.exceptions]
    out: dict[str, str] = {}
    for item_id, fids in pairs:
        parts = []
        for fid in fids:
            f = u.fact(fid)
            if f is None:
                continue
            if f.path not in cache:
                cache[f.path] = _lines(u.root, f.path)
            src = cache[f.path]
            lo = max(0, f.start - 1 - EXCERPT_LINES)
            hi = min(len(src), f.end + EXCERPT_LINES)
            if src and lo < hi:
                parts.append("\n".join(f"{i + 1}| {src[i]}" for i in range(lo, hi)))
        if parts:
            out[item_id] = "\n...\n".join(parts)
    return out


def _locked(uc: UseCase, got: PhraseOut) -> bool:
    return ([x.id for x in got.steps] == [s.id for s in uc.steps]
            and [x.id for x in got.exceptions] == [x.id for x in uc.exceptions])


def _union(sets: list[dict[str, set[str]]]) -> dict[str, set[str]]:
    keys = ("numbers", "messages", "states", "roles")
    return {k: set().union(*(d[k] for d in sets)) if sets else set() for k in keys}


def _compound(cond: str | None) -> bool:
    """X8/2: the raise-site condition is an `a or b` / `a and b`."""
    try:
        return isinstance(ast.parse((cond or "").strip(), mode="eval").body, ast.BoolOp)
    except SyntaxError:
        return False


def _code_condition(r: Rule, tpl: dict) -> str:
    """X7/2: the raise site's own condition for a rejecting guard (words when it is a bare-local read, else a code span)."""
    cond = (r.condition_text or "").strip()
    if r.form != "reject" or not cond or len(cond) > 160:
        return ""
    return _not_found(r, cond, tpl) or f"`{cond.replace(chr(96), chr(39))}`"


_ERROR_CODE_ATTRS = frozenset({"sqlstate", "pgcode", "errno", "code"})


def _error_code_span(r: Rule) -> str:
    """Q-FA-15: a rejecting guard's condition as a code span when it is one comparison of an error-code attribute
    (`x.sqlstate`, `getattr(x, "sqlstate", None)`) with a string or int literal; "" otherwise."""
    cond = (r.condition_text or "").strip()
    if r.form != "reject" or not cond or len(cond) > 160:
        return ""
    try:
        node = ast.parse(cond, mode="eval").body
    except SyntaxError:
        return ""
    if not (isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.Eq, ast.NotEq))):
        return ""

    def code_attr(n: ast.AST) -> bool:
        if isinstance(n, ast.Attribute):
            return n.attr in _ERROR_CODE_ATTRS
        return (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "getattr" and len(n.args) >= 2
                and isinstance(n.args[1], ast.Constant) and n.args[1].value in _ERROR_CODE_ATTRS)

    def literal(n: ast.AST) -> bool:
        return isinstance(n, ast.Constant) and isinstance(n.value, (str, int)) and not isinstance(n.value, bool)

    left, right = node.left, node.comparators[0]
    if not ((code_attr(left) and literal(right)) or (code_attr(right) and literal(left))):
        return ""
    return f"`{cond.replace(chr(96), chr(39))}`"


def _row_condition(info: dict) -> str:
    """X8/2: the rule's own "when" clause; the raise site's condition (`when_code`) instead when the condition is an `a or b` and the
    clause names no second part (it leaves out a check: BR-GOA-64); `when_code` when there is no clause."""
    clause, code = str(info.get("clause") or ""), str(info.get("when_code") or "")
    if clause and code and info.get("compound") and not re.search(r"(?i)\b(?:or|and|hoặc|và)\b|,", clause):
        return code
    return clause or code


def joined_condition(uc: UseCase, x: UCException, language: str) -> str:
    """X7/2 (X8/2: one rule as well): a row that merges rules and has no model clause: the rules' own "when" clauses joined with "or"; a
    rule with no clause gives the raise site's own condition (code-built, a rejecting guard only). "" when a rule is unknown
    or has neither (the fixed template stays: it never says anything about the rules)."""
    ids = [i for i in (x.rule_ref or x.rule or "").split(", ") if i]
    infos = [uc.rule_info.get(i) for i in ids]
    parts = [_row_condition(i or {}) for i in infos]
    if not ids or not x.outcome or not all(parts):
        return ""
    glue = " hoặc " if language.split("-")[0] == "vi" else " or "
    return _tpl(language)["exc_guard_when"].format_map(_Slots(condition=glue.join(dict.fromkeys(parts)), outcome=x.outcome))


def exception_sentence(uc: UseCase, x: UCException, slots: dict[str, str], language: str) -> str:
    """X8/2: the template sentence of an exception row; a guard row says its rules' condition when it has one."""
    return (x.kind == "guard" and joined_condition(uc, x, language)) or template_sentence(x, slots, language)


async def phrase_use_case(run: Run, uc: UseCase, u: Understanding, brief: Brief | None,
                          language: str) -> dict[str, Any]:
    slots = slot_text(uc, u)
    prompt = build_phrase_prompt(uc, slots, brief.digest if brief else "", _excerpts(u, uc), language)
    got: PhraseOut | None = None
    retried = False
    error = False
    for attempt in (0, 1):  # FA-UC-07: one retry when the step lock fails
        retried = attempt == 1
        try:
            cand = await _ask(run, prompt, PhraseOut,
                              lambda o: normalize_phrase(o, [s.id for s in uc.steps], [x.id for x in uc.exceptions]),
                              step="uc.phrase", max_tokens=1000)
        except Exception:  # noqa: BLE001 - I-8: a transport error means templates for this use case, not a failed run
            error = True
            break
        if cand is not None and _locked(uc, cand):
            got = cand
            break
    model = {x.id: x.text for x in (got.steps + got.exceptions)} if got else {}
    all_states, all_roles = _vocab(brief, u)
    items: list[tuple[Any, dict[str, str]]] = [(s, slots[s.id]) for s in uc.steps] + \
                                              [(x, slots[x.id]) for x in uc.exceptions]
    allowed = {item.id: allowed_tokens(item, sl) for item, sl in items}
    steps_out: dict[str, str] = {}
    exc_out: dict[str, str] = {}
    templates_used = 0
    for item, sl in items:
        text = model.get(item.id)
        is_exc = isinstance(item, UCException)
        info = uc.rule_info.get(str((item.rule_ref or item.rule) if is_exc else item.slots.get("rule") or ""))
        if not is_exc and item.type == "write" and item.slots.get("conditional"):   # X2/1: never worded by the model
            steps_out[item.id] = template_sentence(item, sl, language)
            templates_used += 1
            continue
        if is_exc and item.redirect:   # X2/13: by template only
            exc_out[item.id] = template_sentence(item, sl, language)
            templates_used += 1
            continue
        if is_exc and item.kind == "guard" and info and info.get("statement"):
            exc_out[item.id] = info["statement"]   # S5: the rule's own statement fixes the direction; rules are phrased first
            continue
        if (not is_exc and item.type == "check" and item.slots.get("kind") == "condition" and info
                and not (info.get("form") == "reject" and text and _REJECTS.search(text))):
            text = None   # S5: a guard check states a condition only in the reject form, and says it rejects
        if (text is not None and slot_check(text, allowed[item.id], all_states=all_states, all_roles=all_roles)
                and not code_like(text, allowed[item.id]["messages"])   # O2: no raw code in a step
                and (not sl.get("conditional") or _MAY_RE.search(text))):   # M4: a conditional step says so
            chosen = text.strip()
            if sl.get("when") and not item.id.startswith("S"):   # O4: a guard inside a branch says so
                chosen = f"{chosen} {_tpl(language)['when_only'].format(when=sl['when'])}"
        else:
            chosen = exception_sentence(uc, item, sl, language) if is_exc else template_sentence(item, sl, language)
            if (not is_exc and item.type == "check" and item.slots.get("kind") == "condition" and info and info.get("statement")
                    and sl.get("rule") and not item.slots.get("shown")):   # X11/3: the step names the rule and its condition, not the bare message
                chosen = _tpl(language)["check"].format_map(_Slots(rule=f"{item.slots['rule']}: {info['statement'].strip().rstrip('.')}"))
            templates_used += 1
        (steps_out if item.id.startswith("S") else exc_out)[item.id] = chosen

    locked = got is not None
    everything = _union(list(allowed.values()))
    action = trigger_label(uc)
    title_fb = action if uc.trigger_mode in ("submits", "starts") else " ".join(
        x for x in (action, _entity_name(brief, uc.entity)) if x)   # L3: the title already names the entity
    only_cond = [_entity_name(brief, x) for x in uc.conditional_effects if x != uc.entity]
    title = got.title.strip() if got else ""
    if not (title and slot_check(title, everything, all_states=all_states, all_roles=all_roles)
            and not any(_mentions(title, n) for n in only_cond) and not mentions_generic_actor(title)
            and not ai_unsupported(title, " ".join([uc.title, *(v for sl in slots.values() for v in sl.values()), *_excerpts(u, uc).values()]))):   # X12-3
        title = title_fb
    primary = next((s for s in uc.steps if s.type == "write" and uc.entity in _as_items(s.slots.get("entity"))), None)
    firm = [s for s in uc.steps if not s.slots.get("conditional")]   # M4: a conditional step is never the goal
    effect = [s for s in firm if s.type not in _CHECK_ONLY]   # N: a check step is never the goal, nor a raw constant
    result = next((s for s in uc.steps if s.type == "result"), primary or (effect[-1] if effect else None))   # L1
    goal_fb = template_sentence(result, slots[result.id], language) if result else ""
    if not goal_fb or _RAW_CONST.search(re.sub(r"`[^`]*`", "", goal_fb)):
        goal_fb = title_fb.rstrip(".") + "."
    elif re.search(r"\((?:title|state)\)", goal_fb):   # X12-2: no placeholder
        goal_fb = (title_fb if not re.search(r"\((?:title|state)\)", title_fb) else uc.title).rstrip(".") + "."
    elif (result is not None and result.type == "write" and uc.trigger_mode == "chooses" and action and uc.actors and uc.entity
          and not is_generic_actor(uc.actors[0])):   # X12-2: a generic actor keeps the "The system ..." sentence
        goal_fb = f"{uc.actors[0]} {action[:1].lower() + action[1:]} ({_entity_name(brief, uc.entity)})"   # X4/5: not "The system creates Goal."
    goal_fb = re.sub(r"  +", " ", neutral_actor(goal_fb))   # X12-2: an actor step's template names no generic actor
    goal = neutral_actor(got.goal.strip()) if got else ""   # X12-2: a generic actor in the model goal becomes "the user"
    reason = ""   # N: why the model goal was not used (the run report keeps it)
    if not goal:
        reason = "no_model_goal"
    elif not slot_check(goal, everything, all_states=all_states, all_roles=all_roles):
        reason = "slot_check"
    elif any(_mentions(goal, n) for n in only_cond):
        reason = "conditional_effect_entity"
    elif mentions_generic_actor(goal):
        reason = "generic_actor"
    if reason:
        goal = goal_fb
    return {"title": title, "goal": goal, "steps": steps_out, "exceptions": exc_out,
            "templates_used": templates_used, "retried": retried, "locked": locked, "error": error, "goal_reason": reason,
            "goal_refused": got.goal if reason and got else ""}   # X12-2


_MISSING = re.compile(r"(?:not\s+\w[\w.]*|!\s*\w[\w.]*|\w[\w.]*\s*(?:is\s+None|===?\s*(?:None|null|undefined)))")
_CHECK_ONLY = ("check", "validate_input")
_RAW_CONST = re.compile(r"\b_?[A-Z][A-Z0-9]*_[A-Z0-9_]+\b")
_REJECTS = re.compile(r"(?i)\b(?:reject|refus|den(?:y|ies|ied)|fails?|cannot|must not|not allowed|blocks?)")
_STATE_LIST = re.compile(r"(?<![A-Za-z])states?\s*:", re.I)   # P1: a printed state list is never a statement
_LITERAL = re.compile(r"""\"([^\"\n]*)\"|'([^'\n]*)'""")


def _literal_state(text: str, state: str) -> bool:
    """P1: a state name counts for a rule only as a quoted literal of its source text (`status == "done"`);
    a word inside an identifier (`completed_at`) or a bare prose match is not a state of the rule."""
    want = _norm_name(state)
    return any(_norm_name(a or b) == want for a, b in _LITERAL.findall(text))


def _rule_slots(r: Rule, states: set[str], roles: set[str]) -> dict[str, str]:
    source = " ".join(x for x in (r.message or "", r.condition_text or "", " ".join(r.subjects), r.statement) if x)
    return {
        "message": r.message or "",
        "condition": r.condition_text or "",
        "source": source,
        # P1: the list is never offered to the model (see _phrase_batch); for the slot check a state word that the
        # source mentions stays allowed, else an everyday word that is a state of another entity ("deleted" for
        # `deleted_at`) rejects a correct sentence
        "states": ", ".join(sorted(s for s in states if _literal_state(source, s) or _mentions(source, s))),
        "roles": ", ".join(sorted(x for x in roles if _mentions(source, x))),
    }


def _rule_value(r: Rule) -> str:
    for layer in LAYER_ORDER:
        if layer in r.values:
            return str(r.values[layer])
    return ""


def _rule_unworded(r: Rule, language: str, condition: str) -> None:
    """FA-RUL-04 / M-1: the condition goes to the Traceability column (Rule.condition_text), the statement says
    in a fixed sentence that it could not be worded."""
    r.condition_text = r.condition_text or condition or None
    r.statement = _tpl(language)["rule_unworded"]
    r.unworded = True


def _transition_statement(r: Rule, u: Understanding, language: str) -> str:
    tpl = _tpl(language)
    frm = ", ".join(r.from_) or tpl["any_state"]
    return tpl["rule_transition"].format_map(_Slots(entity=_entity_name(u.brief, r.entity) or r.entity or "",
                                                    **{"from": frm, "to": r.to or ""}))


_RAISES = re.compile(r"^\S.*\) raises [\w.]+(?: or [\w.]+)*$")   # X11/2: guards.py `_except_form`
_SUPPLIED = re.compile(r"(?i)\b(?:supplied|given|provided|(?:in|with) the request)\b")


def rule_operands(u: Understanding | None, r: Rule) -> dict[str, tuple[str, bool]]:
    """X6/4: where each operand of the guard comes from (`origins.guard_operands`), read once per rule."""
    if r.operands is None:
        fact = _fact_of(u, r) if r.source == "guard" else None
        r.operands = {}
        if fact is not None and u is not None:
            reach = Reach(u, set(), u.edges)
            # Z2/2: the recorded condition is the extraction's words and may not parse (`... returns no live task`);
            # the rule's own condition is the source form, so it is tried first
            if r.condition_text and r.condition_text != fact.attrs.get("condition_text"):
                r.operands = guard_operands(reach, fact.model_copy(update={"attrs": {**fact.attrs, "condition_text": r.condition_text}}))
            r.operands = r.operands or guard_operands(reach, fact)
    return r.operands


def _operand_note(ops: dict[str, tuple[str, bool]]) -> str:
    """The origin of each operand, for the phrasing prompt."""
    words = {"payload": "the request", "db": "the database", "other": "other"}
    # X7/3: the tag is attached to the operand's worded form (`task.goal_id` -> "task goal id"), never to its raw name
    return "; ".join(f"{' '.join(ident_words(k)) or k} = {words[t]}{' (row lock held)' if lk else ''}" for k, (t, lk) in ops.items() if t != "other")


def rule_missing(u: Understanding | None, r: Rule) -> str:
    """X7/3: the entity a guard `x is None` / `not x` says is not found ("" = not that shape, or no entity named). Read once."""
    if r.missing is None:
        fact = _fact_of(u, r) if r.source == "guard" else None
        reach = Reach(u, set(), u.edges) if fact is not None and u is not None else None
        if reach and r.condition_text and r.condition_text != fact.attrs.get("condition_text"):   # X12-1: the rule's source form, as in `rule_operands`
            fact = fact.model_copy(update={"attrs": {**fact.attrs, "condition_text": r.condition_text}})
        r.missing = missing_entity(reach, fact) if reach else ""
        if reach and not r.missing:
            r.missing_op, r.missing_parts = missing_parts(reach, fact)
    return r.missing


def _norm_ws(t: str) -> str:
    return " ".join(t.split())


def _not_found(r: Rule, cond: str, tpl: dict) -> str:
    """X7/3: "the goal is not found" for the rule's own condition when it is a bare-local test of a read; else "".
    X8/4: for `a or b` / `a and b` each part is worded alone (a bare-local read: not found; else the code span)."""
    if cond.strip() != (r.condition_text or "").strip():
        return ""
    if r.missing:
        return tpl["not_found"].format_map(_Slots(entity=r.missing))
    if r.missing_parts:   # X8/4: each part of `a or b`: a bare-local read says what is not found, the others stay code
        parts = r.missing_parts
        if _norm_ws(f" {r.missing_op} ".join(p for p, _ in parts)) != _norm_ws(cond):   # X12-1: never fewer parts than the condition
            parts = [(p.strip(), next((e for q, e in r.missing_parts if _norm_ws(q) == _norm_ws(p)), ""))
                     for p in re.split(rf"\s+{r.missing_op}\s+", cond.strip())]
        words = [tpl["not_found"].format_map(_Slots(entity=e)) if e else f"`{p.replace(chr(96), chr(39))}`" for p, e in parts]
        return tpl["glue_" + r.missing_op].join(words)
    return ""


_CLAUSE_SPLIT = re.compile(r"[,;]|\b(?:and|or|when|if|unless|while|because|but)\b", re.I)


def _says_supplied(text: str, ops: dict[str, tuple[str, bool]]) -> bool:
    """X6/4: the sentence says a value is supplied / given / provided / in the request, and no operand of the guard comes
    from the request (every operand read from the database or elsewhere).
    X10/1: when some operand does come from the request, the wording is refused if it names an operand that does not
    (`no goal ID is given` about `goal_id`, read by `select(Task.goal_id)`, while `task_id` is the request's).
    X10b/2: an operand is named by its worded form or its stem (`goal_id` -> "goal" as well as "goal id"), and only the
    clause that holds the "given" word counts, so `no task ID is given and the goal is absent` stays accepted."""
    if not ops or not _SUPPLIED.search(text):
        return False
    if not any(t == "payload" for t, _ in ops.values()):
        return True
    for m in _SUPPLIED.finditer(text):
        clause = _CLAUSE_SPLIT.split(text[:m.start()])[-1] + m.group(0)
        for key, (t, _) in ops.items():
            words = ident_words(key.split(".")[-1])
            if len(words) > 1 and words[-1] == "id":
                words = words[:-1]   # the stem of `goal_id`
            stem = r"\s+".join(re.escape(w) for w in words)
            # Z2/2: a stem of one or two letters (`Task.id`, `.is_(None)`) is not a name: "ID" / "is" must not make an operand named
            if t != "payload" and len(stem) > 2 and re.search(rf"(?i)\b{stem}\b", clause):
                return True
    return False


_GENERIC_TAIL = frozenset("id ids at on value values data".split())
_QUALIFIER_LOST = "leaves out the qualifier of an operand of the code condition"


def _drops_qualifier(text: str, cond: str | None) -> str:
    """X11/1 (Q-FA-11): an operand of the code condition is `<stem>_<qualifier>` (`token_hash`, not `token`); the sentence
    names the stem but not the qualifier ("session token" for `token_hash`). The word asked for, else "". A last segment
    that is generic (`id`, `at`, `value`, `data`) is not a qualifier."""
    try:
        tree = ast.parse((cond or "").strip(), mode="eval")
    except SyntaxError:
        return ""
    have = {w.lower() for w in re.findall(r"[A-Za-z]+", text)}

    def named(word: str) -> bool:
        return any(h.startswith(word[:5]) or word.startswith(h) and len(h) > 3 for h in have)

    for n in ast.walk(tree):
        if not isinstance(n, ast.Attribute):
            continue
        words = [w.lower() for w in ident_words(n.attr)]
        while words and words[-1] in _GENERIC_TAIL:
            words.pop()
        if len(words) >= 2 and not named(words[-1]) and any(named(w) for w in words[:-1] if len(w) > 2):
            return words[-1]
    return ""


def _read_changed_clause(r: Rule, ops: dict[str, tuple[str, bool]], language: str) -> str:
    """X6/4: two operands read from the database at different points (one unlocked, one under the row lock): the code states
    what such a guard checks: the stored value changed between the two reads. "" for any other shape."""
    db = {k: lk for k, (t, lk) in ops.items() if t == "db"}
    if len(db) != 2 or len(set(db.values())) != 2 or len(ops) != 2:
        return ""
    locked = next(k for k, lk in db.items() if lk)
    last = locked.split(".")[-1]
    return _tpl(language)["read_changed"].format_map(_Slots(subject=" ".join(ident_words(last)) or last))


def _guard_neutral(r: Rule, language: str) -> str:
    """P2: the source form is not recognised: no "when" clause, the recorded condition is stated as such."""
    tpl = _tpl(language)
    cond = tpl["guard_neutral"].format_map(_Slots(condition=r.condition_text or ""))
    head = tpl["guard_message"].format_map(_Slots(message=r.message)) if r.message else tpl["guard_rejected"]
    return head + cond + (tpl["guard_code"].format_map(_Slots(code=r.code)) if r.code else "")


_DEDUPE_WORD = re.compile(r"(?i)\b(?:repeat\w*|duplicat\w*|more than once|twice|unique|distinct|dedup\w*)\b")
_CLAUSE_SEP = re.compile(r"(?i)(\s*,?\s+\b(?:or|and)\b\s+|\s*;\s*)")
_QUOTED_TEXT = re.compile(r"\"[^\"]*\"|'[^']*'|`[^`]*`")
_MASK = re.compile(r"@@(\d+)@@")


def strip_dedupe_clause(clause: str) -> str:
    """X5/5: the clause without the parts that test for repeats / duplicates / uniqueness (quoted text is never read);
    "" when nothing else is left. Called only when the rule's dedupe proof holds (`Rule.dead_clauses`)."""
    quoted: list[str] = []
    masked = _QUOTED_TEXT.sub(lambda m: quoted.append(m.group(0)) or f"@@{len(quoted) - 1}@@", clause)
    parts = _CLAUSE_SEP.split(masked)   # [part, sep, part, sep, ...]
    kept = [(parts[i - 1] if i else "", parts[i]) for i in range(0, len(parts), 2) if not _DEDUPE_WORD.search(parts[i])]
    if not kept:
        return ""
    out = kept[0][1] + "".join(sep + part for sep, part in kept[1:])
    return _MASK.sub(lambda m: quoted[int(m.group(1))], out).strip()


_STOP = frozenset("a an the is are was were be been being of to in on at for and or when if it its this that does do did has have with by as".split())


def _content_words(text: str) -> set[str]:
    return {w[:-1] if len(w) > 3 and w.endswith("s") else w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in _STOP}


def restates_message(clause: str, message: str | None) -> bool:
    """X6/5: the clause says nothing the message does not: every content word of it is a content word of the message
    ("the CSRF token is invalid" after "Invalid CSRF token"). English only (the stop list); an empty clause is not one."""
    words = _content_words(clause)
    return bool(words) and bool(message) and words <= _content_words(message or "")


_LEAD_IN = re.compile(r"(?i)^(?:the request is rejected|rejected|yêu cầu bị từ chối|bị từ chối)(?:\s+(?:when|khi)\b|$)\s*")


def _guard_statement(r: Rule, clause: str, language: str) -> str:
    """M5: the frame is code: the message verbatim, the condition clause from the model, an error code after both.
    X6/5: a clause that restates the message is replaced by the raise site's condition (a code span) when the rule has
    one that rejects, else left out."""
    tpl = _tpl(language)
    clause = _LEAD_IN.sub("", clause.strip().rstrip(".").strip(), count=1).strip()   # X8/5
    if clause and language == "en" and restates_message(clause, r.message):
        cond = (r.condition_text or "").strip()
        clause = (_not_found(r, cond, tpl) or f"`{cond.replace(chr(96), chr(39))}`") if cond and r.form == "reject" and len(cond) <= 160 else ""
    if not clause and r.message and (span := _error_code_span(r)):   # Q-FA-15: the error-code test is stated after the message
        clause = span
    r.clause = clause   # X7/2
    if r.message:
        text = tpl["guard_message"].format_map(_Slots(message=r.message))
        text += tpl["guard_when"].format_map(_Slots(condition=clause)) if clause else ""
    else:
        text = tpl["guard_bare"].format_map(_Slots(condition=clause))
    return text + (tpl["guard_code"].format_map(_Slots(code=r.code)) if r.code else "")


def _fact_of(u: Understanding | None, r: Rule):
    return next((x for x in map(u.fact, r.facts) if x is not None), None) if u is not None else None


def _guard_lines(u: Understanding | None, r: Rule, around: int = EXCERPT_LINES) -> str:
    """P2: the source lines of the guard (plus `around` on each side) for the phrasing input."""
    f = _fact_of(u, r)
    return excerpt(u.root, f.path, f.start, f.end, around) if f is not None else ""


def _calc_lines(u: Understanding | None, r: Rule) -> str:
    """Q2-D: the exact source lines of the calculation fact."""
    f = _fact_of(u, r)
    return "\n".join(_lines(u.root, f.path)[f.start - 1:max(f.end, f.start)]) if f is not None else ""


def _calc_label(u: Understanding, r: Rule) -> str:
    """Q2-D: the business label of the target field, else `<Entity label> <field words>`."""
    target = r.target or ""
    label = _target_label(u, target, r.facts, u.brief)
    if label == target:
        words = " ".join(ident_words(target.split(".")[-1])) or target
        entity = _entity_name(u.brief, r.entity) if r.entity else ""
        label = f"{entity} {words}".strip() if entity and not words.startswith(entity.lower()) else words
    return f"{label[:1].upper()}{label[1:]}"


def _calc_statement(u: Understanding, r: Rule, language: str) -> str:
    """Q2-D: what is calculated, built by code from the fact's source lines; never the 'could not be worded' sentence."""
    tpl, f = _tpl(language), _fact_of(u, r)
    label = _calc_label(u, r)
    got = calc_parts(u.root, f.path, f.start, f.end, r.target or "") if f is not None else None
    if got is None:
        return tpl["calc_code"].format_map(_Slots(target=label))
    kind, v = got
    if kind == "plain":
        return tpl["calc_plain"].format_map(_Slots(target=label, expr=code(clip(v))))
    then, cond, other = v
    return tpl["calc_cond"].format_map(_Slots(target=label, then=code(clip(then)), cond=code(clip(cond)),
                                              other=code(clip(other))))


_RULE_HEAD = (
    "You write one business sentence per rule in {language}. Keep numbers, quoted messages, states and "
    "roles exactly as given. No code identifiers or file paths. For kind=guard the text is ONE clause that "
    "completes 'The request is rejected when ...' (no full sentence, no 'must'), and it states the condition "
    "with exactly the polarity given (TRUE or FALSE). For kind=calculation the text is ONE sentence that says what "
    "is calculated and from what, in business words; use only numbers and quoted texts of the source lines. "
    "Use a status word (active, done, disabled ...) only when that word is in the rule or its source lines; "
    "otherwise describe the condition itself (not deleted, not found). Never name an operation, screen or actor that is not in "
    "applies_to or in the rule itself. JSON only: "
    "Answer with exactly the JSON object shown on the last line, every text replaced by its sentence."
)


def _prompt_room(run: Run, language: str) -> tuple[int, int]:
    """(limit, room of one rule block) of a rule.phrase prompt: min(B, 6,000) tokens minus the fixed head and a skeleton."""
    limit = min(run.settings.B(role_of("rule.phrase")), RULE_PROMPT_TOKENS)
    return limit, limit - tok(_RULE_HEAD.format(language=language)) - 2 * SKELETON_ITEM_TOKENS


def _rule_block(r: Rule, sl: dict[str, str], u: Understanding | None, applies: dict[str, list[str]],
                room: int) -> tuple[str, str]:
    """The `<rule>` text of the phrasing prompt and the source lines it shows. A source excerpt too long for `room`
    is cut to the fact's own lines, then to 20 lines (Q2-E1)."""
    kind = r.source
    if kind == "guard":
        sl = dict(sl, message="", condition=f"the request is rejected WHEN the following is "
                  f"{'FALSE' if r.negated else 'TRUE'}: {r.condition_text or ''}")
    elif kind == "calculation" and u is not None:
        sl = dict(sl, message="", condition=f"calculation of {_calc_label(u, r)}: {r.statement}")
    head = f'<rule id="{_attr(r.id)}" kind="{kind}" applies_to="{_attr("; ".join(applies.get(r.id, [])))}">'
    body = "; ".join(f"{k}={v}" for k, v in sl.items() if v and k not in ("source", "states"))   # P1: never offered
    if kind == "guard" and u is not None and (note := _operand_note(rule_operands(u, r))):   # X6/4
        body += f"; value origins (do not call a value supplied, given or in the request unless it comes from the request): {note}"
    if kind not in ("guard", "calculation") or u is None:
        return f"{head}{body}</rule>", ""
    tries = ([_guard_lines(u, r, EXCERPT_LINES), _guard_lines(u, r, 0)] if kind == "guard"
             else [_calc_lines(u, r)])
    tries.append("\n".join(tries[-1].split("\n")[:MAX_SOURCE_LINES]))
    text = src = ""
    for src in dict.fromkeys(tries):
        text = f"{head}{body}" + (f"\nsource lines:\n{src}" if src else "") + "</rule>"
        if tok(text) <= room:
            break
    return text, src


def _split_batches(run: Run, rules: list[Rule], language: str, all_states: set[str], all_roles: set[str],
                   applies: dict[str, list[str]], u: Understanding | None) -> list[list[Rule]]:
    """Q2-E1: rules go into a batch while the prompt stays under min(B, 6,000) tokens and at most 20 rules."""
    _, room = _prompt_room(run, language)
    out: list[list[Rule]] = []
    cur: list[Rule] = []
    cost = 0
    for r in rules:
        c = tok(_rule_block(r, _rule_slots(r, all_states, all_roles), u, applies, room)[0]) + 1 + SKELETON_ITEM_TOKENS
        if cur and (len(cur) >= RULE_BATCH or cost + c > room + 2 * SKELETON_ITEM_TOKENS):
            out.append(cur)
            cur, cost = [], 0
        cur.append(r)
        cost += c
    return out + ([cur] if cur else [])


async def _phrase_batch(run: Run, batch: list[Rule], language: str,
                        all_states: set[str], all_roles: set[str],
                        applies: dict[str, list[str]] | None = None, u: Understanding | None = None) -> int:
    """Phrases one batch; returns 1 when the model call failed (every rule of the batch then gets the fixed sentence).
    A guard rule gets one clause back (M5), framed by code; `applies` = titles of the use cases a rule belongs to (M6).
    A calculation keeps its code-built statement (Q2-D) unless the model's sentence passes the slot check; refused
    sentences get one repair call per batch (Q2-F)."""
    applies = applies or {}
    for r in batch:   # X7/3: the entity a bare-local guard says is not found
        if r.source == "guard":
            rule_missing(u, r)
    limit, room = _prompt_room(run, language)
    slots_of = {r.id: _rule_slots(r, all_states, all_roles) for r in batch}
    blocks = {r.id: _rule_block(r, slots_of[r.id], u, applies, room) for r in batch}   # (text, source lines shown)
    skeleton = {"items": [{"id": r.id, "text": "<sentence>"} for r in batch]}
    prompt = "\n".join([_RULE_HEAD.format(language=language), *(blocks[r.id][0] for r in batch),
                        json.dumps(skeleton, ensure_ascii=False)])
    failed = 0
    try:
        got = await _ask(run, prompt, RulePhraseOut, lambda o: normalize_rules(o, [r.id for r in batch]),
                         step="rule.phrase")
    except Exception:  # noqa: BLE001 - I-8
        got, failed = None, 1
    model = {x.id: x.text for x in got.items} if got else {}

    def refusal(r: Rule, text: str | None) -> str:
        """"" when the model's sentence is kept, else the reason it is refused."""
        allowed = allowed_tokens(r, slots_of[r.id])
        if src := blocks[r.id][1]:
            # the model words the condition from these lines, so a number, a quoted literal, a state or a role
            # found in them is not invented
            allowed["numbers"] |= set(re.findall(r"\d+", src))
            allowed["messages"] |= {a or b for a, b in _LITERAL.findall(src)}
            allowed["states"] |= {n for n in all_states if _mentions(src, n)}
            allowed["roles"] |= {n for n in all_roles if _mentions(src, n)}
        if not text:
            return "no sentence"
        if _STATE_LIST.search(text):
            return "a list of states is not a sentence"
        if r.source == "guard" and _says_supplied(text, rule_operands(u, r)):   # X6/4
            return "says a value is supplied, given or in the request, but it is read from the database"
        if r.source == "guard" and (word := _drops_qualifier(text, r.condition_text)):   # X11/1
            return f"{_QUALIFIER_LOST}: `{word}`"
        if r.source == "guard" and (r.missing or r.missing_parts) and re.search(r"(?i)\bis (?:not )?(?:None|null)\b", text):   # X7/3: the local's name echoed
            return "names a variable of the code (`is None`); say what is not found"
        return slot_violation(text, allowed, all_states=all_states, all_roles=all_roles)

    reasons = {r.id: refusal(r, model.get(r.id)) for r in batch}
    for r in batch:
        if reasons[r.id]:   # diagnostic: why a model sentence was refused (shows in the service log)
            get_logger(__name__).info("rule.phrase refused %s: %r slots=%r", r.id, model.get(r.id), {
                k: v for k, v in slots_of[r.id].items() if k in ("states", "roles", "message")})
    if refused := [r for r in batch if reasons[r.id] and model.get(r.id)]:   # Q2-F: one more try, one call per batch
        head = ("Some sentences below were refused because they use a number, quoted text, state or role that is not "
                "in the rule or its source lines. Write each text again without it: state only what the rule and its "
                f"source lines say, in {language}; guard = ONE clause completing 'The request is rejected when ...', "
                "calculation = ONE sentence. JSON only: answer with exactly the JSON object shown on the last line.")
        parts, sent = [head], []
        for r in refused:
            part = f"{blocks[r.id][0]}\n<refused>{model[r.id]}</refused>\n<reason>{reasons[r.id]}</reason>"
            if sent and tok("\n".join([*parts, part])) + SKELETON_ITEM_TOKENS * (len(sent) + 1) > limit:
                break   # the rest keep their refusal
            parts.append(part)
            sent.append(r)
        parts.append(json.dumps({"items": [{"id": r.id, "text": "<sentence>"} for r in sent]}, ensure_ascii=False))
        run.counters["rule_repairs"] += len(sent)
        try:
            again = await _ask(run, "\n".join(parts), RulePhraseOut,
                               lambda o: normalize_rules(o, [r.id for r in sent]), step="rule.phrase.repair")
        except Exception:  # noqa: BLE001 - the refusal stands
            again = None
        for x in again.items if again else []:
            r = next((y for y in sent if y.id == x.id), None)
            if r is not None and not refusal(r, x.text):
                model[r.id], reasons[r.id] = x.text, ""
                run.counters["rule_repairs_ok"] += 1
    for r in batch:
        text, ok = model.get(r.id), not reasons[r.id]
        if r.source == "guard":
            if (clause := _read_changed_clause(r, rule_operands(u, r), language)) and r.message:   # X6/4: code states it
                r.statement = _guard_statement(r, clause, language)
            elif ok:
                if r.dead_clauses and text:   # X5/5: the dedupe proof holds: the model's "or repeat a task ID" is not a rule
                    text = strip_dedupe_clause(text)
                r.statement = _guard_statement(r, text, language)
            elif r.message:   # the message alone says what happens; no readable condition
                words = _not_found(r, r.condition_text or "", _tpl(language)) if r.form == "reject" else ""   # X7/3: code states it
                if not words and reasons[r.id].startswith(_QUALIFIER_LOST):   # X11/1: the model lost a qualifier: the raise site's condition
                    words = _code_condition(r, _tpl(language))
                r.statement = _guard_statement(r, words, language)
            elif r.form == "reject" and (words := _code_condition(r, _tpl(language))):   # X8/3: not found, else the raise site
                r.statement = _guard_statement(r, words, language)
            else:
                _rule_unworded(r, language, r.condition_text or "")
                if r.code:
                    r.statement += _tpl(language)["guard_code"].format_map(_Slots(code=r.code))
        elif r.source == "calculation":
            if ok:
                r.statement = text.strip()   # otherwise the code-built statement stays
        elif ok:
            r.statement = text.strip()
        else:
            _rule_unworded(r, language, r.condition_text or r.message or "")
    return failed


def _raise_site_clause(r: Rule, statement: str, message: str, cond: str, tpl: dict) -> str:
    """X6/2: a remapped statement that has no "when ..." clause (the model's was refused, or none was asked for) takes the
    condition of the raise site on this path, as a code span, right after the message and its status. Only a rejecting
    guard (`form == "reject"`: the request is rejected when the condition holds) with a message is given one; a statement
    that already has a clause (`when`, `only when`) is returned as it is. The catalogue statement of a guard that is not
    remapped is left alone (X4 M5: an unreadable condition keeps the message alone)."""
    if r.source != "guard" or r.form != "reject" or not r.message or not (cond := cond.strip()):
        return statement
    head = tpl["guard_message"].format_map(_Slots(message=message))
    marker = tpl["guard_when"].split("{")[0]
    m = re.match(re.escape(head) + r"(?: \(HTTP \d+\))?", statement)
    if not m or marker in statement[m.end():]:
        return statement
    words = _not_found(r, cond, tpl)   # X7/3
    return statement[:m.end()] + tpl["guard_when"].format_map(_Slots(condition=words or f"`{cond.replace(chr(96), chr(39))}`")) + statement[m.end():]


def _remapped_statement(r: Rule, status: int, outcome: str, tpl: dict) -> str:
    """The statement of guard rule `r` worded with the answer a catcher gives instead of the raised message (the raised
    text is kept when the statement does not carry it)."""
    old = tpl["guard_message"].format_map(_Slots(message=r.message)) if r.message else ""
    if not old or old not in r.statement:
        return r.statement
    new = tpl["guard_message"].format_map(_Slots(message=outcome or r.message)) + tpl["guard_http"].format(status=status)
    return r.statement.replace(old, new, 1)


def remap_rule_info(uc: UseCase, by_id: dict[str, Rule], language: str) -> None:
    """X5/4: where a catcher on THIS use case's path remaps a guard (catch and re-raise), the use case lists the remapped
    statement and status; the catalogue keeps the raised text (`_apply_remaps` rewrites it only when every use case agrees)."""
    tpl = _tpl(language)
    remapped: set[str] = set()
    for rid, info in uc.rule_info.items():
        r, rows = by_id[rid], [x for x in uc.exceptions if rid in (x.rule or "").split(", ")]
        answers = {(x.status, x.outcome) for x in rows}
        if rows and all(x.caught_by and x.status for x in rows) and len(answers) == 1 and r.user_message is None:
            status, outcome = next(iter(answers))
            if r.message and r.message != outcome:   # X7/1: only a rule that states another raised message is replaced by the row's answer
                remapped.add(rid)
            info["statement"] = _raise_site_clause(r, _remapped_statement(r, status, outcome, tpl), outcome or r.message or "",
                                                   next((x.condition for x in rows if x.condition), r.condition_text or ""), tpl)
    # X6/3: the row states the remapped answer; the raised rule (its catalogue text is another status/message) is not listed.
    # X7/1: one source: the rows' Rule cells drop it as well (`rule_ref` keeps what the row words itself from)
    uc.rules = [x for x in uc.rules if x not in remapped]
    for x in uc.exceptions:
        ids = (x.rule or "").split(", ")
        if remapped.intersection(ids):
            x.rule_ref = x.rule_ref or x.rule or ""
            x.rule = ", ".join(i for i in ids if i not in remapped) or None


def _apply_remaps(rules: list[Rule], ucs: list[UseCase], language: str) -> None:
    """X1/B3: a guard whose rejection a catcher turns into the same status and message in every use case that walks it
    is worded with that answer (the raised text moves to Traceability); where the use cases differ, each answer is added."""
    tpl = _tpl(language)
    for r in rules:
        if r.source != "guard" or not r.statement or r.unworded:
            continue
        rows = [(uc, x) for uc in ucs for x in uc.exceptions if r.id in (x.rule or "").split(", ")]
        remaps = [(uc, x) for uc, x in rows if x.caught_by and x.status]
        if not remaps:
            continue
        walking = [uc for uc in ucs if r.id in uc.rules]
        answers = {(x.status, x.outcome) for _, x in remaps}
        if len(answers) == 1 and len(remaps) == len(rows) and all(any(uc is w for uc, _ in remaps) for w in walking):
            status, outcome = next(iter(answers))
            if (text := _raise_site_clause(r, _remapped_statement(r, status, outcome, tpl), outcome or r.message or "", r.condition_text or "", tpl)) != r.statement:
                r.statement = text
                r.user_message, r.user_status = outcome or r.message, status
        # X3/2: where the use cases differ the statement stays as raised; a client text lives in each use case's Shown column


async def phrase_rules(run: Run, rules: list[Rule], u: Understanding, language: str,
                       ucs: list[UseCase] | None = None) -> int:
    """Sets Rule.statement: templates for standard validations; guards and calculations in model batches.
    Returns the number of batches whose model call failed."""
    all_states, all_roles = _vocab(u.brief, u)
    tpl = _tpl(language)
    pending: list[Rule] = []
    for r in rules:
        if r.source == "validation":
            key = STANDARD_CONSTRAINTS.get(r.constraint or "")
            if language == "en":   # L4: the wording of fn_rules, with the field's business label when there is one
                label = _target_label(u, r.target or "", r.facts, u.brief)
                fact = next((f for f in map(u.fact, r.facts) if f is not None), None)
                raw = str(fact.attrs.get("target") or "") if fact is not None else ""
                field = label if label != r.target else None
                siblings = {x.constraint: v for x in rules   # O6: the same class only, never a field of the same name
                            if x.source == "validation" and (x.owner, x.entity, x.target) == (r.owner, r.entity, r.target)
                            and (v := next((x.values[k] for k in LAYER_ORDER if k in x.values), None)) is not None}
                r.statement = validation_text(raw or r.target or "", siblings, r.constraint or "", r.message, field,
                                              r.collection)
            elif key:
                label = _target_label(u, r.target or "", r.facts, u.brief)
                r.statement = tpl[key].format_map(_Slots(label=label, value=_rule_value(r)))
            else:
                _rule_unworded(r, language, f"{r.target} {r.constraint}")
        elif r.source == "transition":
            r.statement = _transition_statement(r, u, language)
        elif r.source == "guard" and r.form == "reject" and _RAISES.search(r.condition_text or ""):   # X11/2: try/except form, code states it
            r.statement = _guard_statement(r, f"`{r.condition_text}`", language)
        elif r.source == "guard" and r.form == "unknown":   # P2: no direction from the source, no model call
            r.statement = _guard_neutral(r, language)
        elif r.source in ("guard", "calculation"):
            if r.source == "calculation":   # Q2-D: code states what is calculated; the model may only improve on it
                r.statement = _calc_statement(u, r, language)
            pending.append(r)
    applies: dict[str, list[str]] = {}
    for uc in ucs or []:
        for rid in uc.rules:
            applies.setdefault(rid, []).append(uc.title)
    batches = _split_batches(run, pending, language, all_states, all_roles, applies, u)
    failed = sum(await asyncio.gather(*(_phrase_batch(run, b, language, all_states, all_roles, applies, u)
                                        for b in batches)))
    for r in rules:   # O4: a guard that holds only inside a branch says so
        if r.when and r.source == "guard" and r.statement:
            r.statement = f"{r.statement.rstrip()} {tpl['when_only'].format(when=r.when)}"
    _apply_remaps(rules, ucs or [], language)
    by_id = {r.id: r for r in rules if r.source == "guard"}
    for uc in ucs or []:   # S5: use cases are phrased after the rules and reuse their statements
        uc.rule_info = {rid: {"statement": r.statement or "", "form": r.form, "condition": r.condition_text or "", "clause": r.clause, "when_code": _code_condition(r, tpl), "compound": _compound(r.condition_text)}
                        for rid in uc.rules if (r := by_id.get(rid)) is not None}
        remap_rule_info(uc, by_id, language)
    return failed
