"""Fix wave Q2: calculation statements by code, prompts under the budget, one repair for a refused sentence."""
import asyncio
import json
import sys

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_calc import calc_parts, clip
from api.services.wiki.understanding.fn_phrase import _vocab, allowed_tokens, phrase_rules, slot_check, slot_violation
from api.services.wiki.understanding.fn_rules import merge_rules
from api.services.wiki.understanding.llm import Run, Settings, role_of, tok
from api.services.wiki.understanding.model import (
    Component,
    ComponentSummary,
    Fact,
    FileMeta,
    FileSummary,
    KeySymbol,
    RepoSummary,
    Understanding,
)
from api.services.wiki.understanding.rollup import summarize_components, summarize_repo

sys.path.insert(0, "tests/backend/understanding")
from test_und_fixwave_m import SVC, _guard, _source, _world  # noqa: E402


def _calc(key, line, end, target, expr="x"):
    return Fact(kind="rule.calculation", key=key, path="app/svc.py", start=line, end=end, fn=SVC,
                attrs={"target": target, "expression_text": expr})


def _src(tmp_path, text, name="a.py"):
    (tmp_path / name).write_text(text, encoding="utf-8")
    return str(tmp_path), name


# ---------- D: what is calculated ----------

def test_d_plain_assignment_keyword_and_return(tmp_path):
    root, p = _src(tmp_path, "def f():\n    delay = min(2 ** (n - 3), CAP)\n    return round(\n        a * 100.0 / b, 1\n    )\n"
                             "    make(completed_at=now() if ok else None, other=1)\n")
    assert calc_parts(root, p, 2, 2, "delay") == ("plain", "min(2 ** (n - 3), CAP)")
    assert calc_parts(root, p, 3, 5, "progress") == ("plain", "round(a * 100.0 / b, 1)")
    assert calc_parts(root, p, 6, 6, "task.completed_at") == ("cond", ("now()", "ok", "None"))
    assert calc_parts(root, p, 2, 2, "nothing_here") is None


def test_d_ternaries_if_else_blocks_and_augmented(tmp_path):
    root, p = _src(tmp_path, "def f(t):\n    t.at = (\n        p.at\n        if 'at' in fields and p.at is not None\n"
                             "        else (t.at or now())\n    )\n"
                             "    if t.status == 'done':\n        t.done_at = now()\n    else:\n        t.done_at = None\n"
                             "    t.revision += 1\n    const_x = 1\n")
    assert calc_parts(root, p, 2, 6, "t.at") == ("cond", ("p.at", "'at' in fields and p.at is not None",
                                                         "t.at or now()"))
    assert calc_parts(root, p, 7, 10, "done_at") == ("cond", ("now()", "t.status == 'done'", "None"))
    assert calc_parts(root, p, 11, 11, "revision") == ("plain", "t.revision + 1")
    root, p = _src(tmp_path, "const v = ok ? 1 : 2;\nconst w = a ?? b;\n", "a.ts")
    assert calc_parts(root, p, 1, 1, "v") == ("cond", ("1", "ok", "2"))
    assert calc_parts(root, p, 2, 2, "w") == ("plain", "a ?? b")


def test_d_clip_at_a_token_boundary():
    out = clip("alpha, " * 40)
    assert len(out) <= 160 and out.endswith("…") and not out[:-1].endswith((",", " "))
    assert clip("short  text") == "short text"


def _calc_world(tmp_path, lines, target="progress"):
    tmp_path = tmp_path / f"w{len(list(tmp_path.iterdir()))}"   # `_lines` is cached per path: one directory per world
    tmp_path.mkdir()
    f = _calc("c1", 27, 27 + len(lines) - 1, target)
    u = _world([f])
    _source(u, tmp_path, {27: lines})
    rules, _ = merge_rules(u, build_skeleton(u))
    return u, next(r for r in rules if r.source == "calculation"), rules


def test_d_calculation_statement_is_built_by_code_and_never_unworded(tmp_path):
    u, r, rules = _calc_world(tmp_path, ["    progress = completed / total * 100"])
    run = Run.create(FakeLLM({"rule.phrase": "{}"}))
    asyncio.run(phrase_rules(run, rules, u, "en"))
    assert r.statement == "Progress is calculated as `completed / total * 100`." and not r.unworded
    u, r, rules = _calc_world(tmp_path, ["    done_at = now() if ok else None"], target="done_at")
    asyncio.run(phrase_rules(Run.create(FakeLLM({"rule.phrase": "{}"})), rules, u, "en"))
    assert r.statement == "Done at is `now()` when `ok`, otherwise `None`."
    u, r, rules = _calc_world(tmp_path, ["    foo(a, b)"], target="total")
    asyncio.run(phrase_rules(Run.create(FakeLLM({"rule.phrase": "{}"})), rules, u, "vi"))
    assert r.statement == "Total được tính trong mã nguồn (xem Traceability)." and not r.unworded
    u, r, rules = _calc_world(tmp_path, ["    x = 1"], target="total")
    run = Run.create(FakeLLM({"rule.phrase": "{}"}))
    asyncio.run(phrase_rules(run, rules, u, "en"))
    assert r.statement == "Total is calculated in code (see Traceability)."


def test_d_model_sentence_used_only_when_slot_check_passes_with_the_source_numbers(tmp_path):
    u, r, rules = _calc_world(tmp_path, ["    progress = done * 100 / total"])
    ok = json.dumps({"items": [{"id": r.id, "text": "Progress is the share of done items out of total, as a percentage of 100."}]})
    asyncio.run(phrase_rules(Run.create(FakeLLM({"rule.phrase": ok})), rules, u, "en"))
    assert r.statement.startswith("Progress is the share")
    u, r, rules = _calc_world(tmp_path, ["    progress = done * 100 / total"])
    bad = json.dumps({"items": [{"id": r.id, "text": "Progress is capped at 99."}]})
    asyncio.run(phrase_rules(Run.create(FakeLLM({"rule.phrase": bad})), rules, u, "en"))
    assert r.statement == "Progress is calculated as `done * 100 / total`."


# ---------- F: one repair ----------

def _guard_world(tmp_path, n=1, cond="position < 100"):
    gs = [_guard(f"g{i}", 27, SVC, "ValueError", f"if {cond}:", cond=cond, message=f"Too big {i}")
          for i in range(n)]
    u = _world(gs)
    _source(u, tmp_path, {27: [f"    if {cond}:", "        raise ValueError('x')"]})
    rules, _ = merge_rules(u, build_skeleton(u))
    return u, [r for r in rules if r.source == "guard"], rules


def test_f_slot_violation_names_the_token():
    a = {"numbers": {"100"}, "messages": set(), "states": set(), "roles": set()}
    kw = {"all_states": {"done"}, "all_roles": {"admin"}}
    assert "99" in slot_violation("outside 0 to 99", a, **kw)
    assert "done" in slot_violation("it is done", a, **kw) and "admin" in slot_violation("admin only", a, **kw)
    assert slot_violation("below 100", a, **kw) == "" and slot_check("below 100", a, **kw)
    assert not slot_check("", a, **kw)


def test_f_refused_clause_gets_one_repair_and_ends_worded(tmp_path):
    u, gs, rules = _guard_world(tmp_path)
    g = gs[0]
    fake = FakeLLM({"rule.phrase": json.dumps({"items": [{"id": g.id, "text": "position is outside 0 to 99"}]}),
                    "rule.phrase.repair": json.dumps({"items": [{"id": g.id, "text": "position is below 100"}]})})
    run = Run.create(fake)
    asyncio.run(phrase_rules(run, rules, u, "en"))
    assert g.statement == 'Rejected with "Too big 0" when position is below 100' and not g.unworded
    assert (run.counters["rule_repairs"], run.counters["rule_repairs_ok"]) == (1, 1)
    repair = next(p for s, p, _ in fake.calls if s == "rule.phrase.repair")
    assert "position is outside 0 to 99" in repair and "the number 99" in repair
    assert [s for s, _, _ in fake.calls].count("rule.phrase.repair") == 1


def test_f_one_repair_call_per_batch_and_still_refused_stays_as_before(tmp_path):
    u, gs, rules = _guard_world(tmp_path, n=3)
    bad = json.dumps({"items": [{"id": g.id, "text": "outside 0 to 99"} for g in gs]})
    fake = FakeLLM({"rule.phrase": bad})   # the repair call is answered with the same refused text
    run = Run.create(fake)
    asyncio.run(phrase_rules(run, rules, u, "en"))
    assert [s for s, _, _ in fake.calls].count("rule.phrase.repair") == 1
    assert (run.counters["rule_repairs"], run.counters["rule_repairs_ok"]) == (3, 0)
    assert all(g.statement == f'Rejected with "Too big {i}"' for i, g in enumerate(gs))   # message alone, as today


def test_f_repair_step_has_a_role_and_a_parse_repair_of_it_too():
    assert role_of("rule.phrase.repair") == role_of("rule.phrase.repair.repair") == "summarizer"
    assert role_of("rollup.group") == role_of("rollup.component.part") == "summarizer"
    assert role_of("rollup.repo.repair") == "summarizer"


# ---------- E1: rule.phrase batches by tokens ----------

def test_e1_batches_are_cut_by_tokens_not_by_count(tmp_path):
    u, gs, rules = _guard_world(tmp_path, n=30, cond="alpha_beta_gamma and delta_epsilon_zeta and " * 6 + "x")
    s = Settings().with_budget("summarizer", 700)
    fake = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": []})})
    run = Run.create(fake, s)
    asyncio.run(phrase_rules(run, rules, u, "en"))
    prompts = [p for st, p, _ in fake.calls if st == "rule.phrase"]
    assert len(prompts) > 2 and all(tok(p) <= run.settings.B("summarizer") for p in prompts)
    assert all(p.count("<rule id=") <= 20 for p in prompts)
    assert sum(p.count("<rule id=") for p in prompts) == 30


def test_e1_default_budget_keeps_twenty_rules_and_a_huge_excerpt_is_cut(tmp_path):
    u, gs, rules = _guard_world(tmp_path, n=25)
    fake = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": []})})
    asyncio.run(phrase_rules(Run.create(fake), rules, u, "en"))
    counts = [p.count("<rule id=") for st, p, _ in fake.calls if st == "rule.phrase"]
    assert counts == [20, 5]
    # one rule whose own lines are far over the limit: excerpt cut to 20 lines
    big = ["    if position < 100:", "        raise ValueError('x')"] + [f"        value_{i} = {i}  # " + "word " * 40 for i in range(120)]
    g = _guard("big", 27, SVC, "ValueError", "if position < 100:", cond="position < 100", message="Big")
    g.end = 27 + len(big)
    u = _world([g])
    (tmp_path / "big").mkdir()   # `_lines` is cached per path
    _source(u, tmp_path / "big", {27: big})
    rules, _ = merge_rules(u, build_skeleton(u))
    fake = FakeLLM({"rule.phrase": lambda p: json.dumps({"items": []})})
    run = Run.create(fake, Settings().with_budget("summarizer", 1500))
    asyncio.run(phrase_rules(run, rules, u, "en"))
    prompt = next(p for st, p, _ in fake.calls if st == "rule.phrase")
    assert 0 < prompt.count("value_") <= 20 and tok(prompt) <= 1500


# ---------- E2 / E3: roll-up in levels ----------

def _repo(n_comps, files_per=1, words=120):
    comps, files, fs, summaries = {}, {}, {}, {}
    for c in range(n_comps):
        key = f"c{c:02d}"
        paths = [f"{key}/f{i}.py" for i in range(files_per)]
        comps[key] = Component(key=key, unit=key, files=paths)
        for p in paths:
            files[p] = FileMeta(lines=5, sha256="x", kind="code", component=key, is_test=False)
            fs[p] = FileSummary(path=p, purpose=("purpose of " + p + " ") * (words // 4),
                                key_symbols=[KeySymbol(name="f")], sources=[f"{p}:1-2"])
        summaries[key] = ComponentSummary(key=key, purpose=("long purpose " * words).strip(),
                                          responsibilities=["handles things " * (words // 4)])
    return Understanding(root=".", files=files, components=comps, file_summaries=fs, component_summaries=summaries)


def test_e2_repo_prompt_stays_under_the_budget_with_groups():
    u = _repo(60)
    s = Settings().with_budget("summarizer", 3000)
    assert sum(tok(f"{k}: {c.purpose}; {'; '.join(c.responsibilities)}") for k, c in u.component_summaries.items()) > 3000
    fake = FakeLLM(echo=True)
    out = asyncio.run(summarize_repo(Run.create(fake, s), u, "# readme " * 50))
    steps = [st for st, _, _ in fake.calls]
    assert isinstance(out, RepoSummary) and out.purpose == "Repository summary"
    assert "rollup.group" in steps and steps[-1] == "rollup.repo" and steps.count("rollup.repo") == 1
    assert all(tok(p) <= 3000 for _, p, _ in fake.calls)
    again = FakeLLM(echo=True)
    asyncio.run(summarize_repo(Run.create(again, s), u, "# readme " * 50))
    assert [(a, b) for a, b, _ in fake.calls] == [(a, b) for a, b, _ in again.calls]   # same groups, same prompts


def test_e2_small_repo_is_one_call_as_before():
    u = _repo(3, words=8)
    fake = FakeLLM(echo=True)
    asyncio.run(summarize_repo(Run.create(fake), u, ""))
    assert [st for st, _, _ in fake.calls] == ["rollup.repo"]


def test_e2_a_failed_group_still_gives_a_repo_summary():
    u = _repo(40)
    s = Settings().with_budget("summarizer", 3000)
    fake = FakeLLM({"rollup.group": "not json", "rollup.repo": '{"purpose": "R", "main_flows": []}'})
    out = asyncio.run(summarize_repo(Run.create(fake, s), u, ""))
    assert out.purpose == "R" and all(tok(p) <= 3000 for _, p, _ in fake.calls)


def test_e3_component_parts_then_component_call():
    u = _repo(1, files_per=40, words=60)
    s = Settings().with_budget("summarizer", 1500)
    fake = FakeLLM(echo=True)
    out = asyncio.run(summarize_components(Run.create(fake, s), u))
    steps = [st for st, _, _ in fake.calls]
    assert "rollup.component.part" in steps and steps[-1] == "rollup.component"
    assert all(tok(p) <= 1500 for _, p, _ in fake.calls) and out["c00"].purpose


def test_e2_default_budget_is_capped_at_8000_tokens():
    u = _repo(60)
    fake = FakeLLM(echo=True)
    asyncio.run(summarize_repo(Run.create(fake), u, "# readme " * 50))
    assert Run.create(fake).settings.B("summarizer") == 8000 and all(tok(p) <= 8000 for _, p, _ in fake.calls)
    assert "rollup.group" in [st for st, _, _ in fake.calls]
