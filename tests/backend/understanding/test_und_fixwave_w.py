"""Fix wave W: guards reachable on the walk only, size/uniqueness bounds, catcher remaps, test column wording, mock, ER."""
import re

from api.services.wiki.understanding.brief import build_skeleton
from api.services.wiki.understanding.fn_diagrams import data_model
from api.services.wiki.understanding.fn_mock import _requires
from api.services.wiki.understanding.fn_rules import Rule, merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.graph import find_entries
from api.services.wiki.understanding.model import Edge, Fact, Function, Understanding
from api.services.wiki.understanding.reach import Reach

H = "app/routes.py::create"


def _world(tmp_path, routes, svc, calls, guards, etype="ValueError"):
    """routes/svc: source lines; calls: (dst name, line in routes) from the handler plus (src, dst, line) in svc;
    guards: key -> (function name, first line, last line, message) in svc."""
    (tmp_path / "app").mkdir(exist_ok=True)
    (tmp_path / "app" / "routes.py").write_text("\n".join(routes), encoding="utf-8")
    (tmp_path / "app" / "svc.py").write_text("\n".join(svc), encoding="utf-8")
    defs = [(i + 1, m.group(1)) for i, ln in enumerate(svc) if (m := re.match(r"(?:async )?def (\w+)", ln))]
    fns = {H: Function(id=H, name="create", qualified="create", path="app/routes.py", start=1, end=len(routes))}
    for n, (line, name) in enumerate(defs):
        end = defs[n + 1][0] - 1 if n + 1 < len(defs) else len(svc)
        fid = f"app/svc.py::{name}"
        fns[fid] = Function(id=fid, name=name, qualified=name, path="app/svc.py", start=line, end=end)
    edges = []
    for c in calls:
        src, dst, line = (H, c[0], c[1]) if len(c) == 2 else c
        edges.append(Edge(src=src if "::" in src else f"app/svc.py::{src}", dst=f"app/svc.py::{dst}", line=line, kind="call", conf="exact"))
    facts = [Fact(kind="contract.http.provides", key="POST /api/x", path="app/routes.py", start=1, end=len(routes), fn=H,
                  attrs={"method": "POST", "path": "/api/x", "handler": "create"}),
             Fact(kind="data.effect", key="effect", path="app/svc.py", start=len(svc), end=len(svc), fn=f"app/svc.py::{defs[0][1]}",
                  attrs={"entity": "Thing", "op": "create"})]
    for key, (fn, a, b, msg) in guards.items():
        facts.append(Fact(kind="rule.guard", key=key, path="app/svc.py", start=a, end=b, fn=f"app/svc.py::{fn}",
                          attrs={"condition_text": "x", "outcome": "throw", "exception_type": etype, "message": msg, "subjects": ["x"]}))
    return Understanding(root=str(tmp_path), facts=facts, functions=fns, edges=edges, entries=find_entries(facts, fns, edges))


def _dead(u):
    reach = Reach(u, {H}, u.edges)
    return {f.key for f in u.facts_of("rule.guard") if reach.dead_fact(f)}


def _uc(u):
    rules, _ = merge_rules(u, build_skeleton(u))
    return build_use_cases(u, build_skeleton(u), rules)[0]


BOUND_ROUTES = ["async def create(body, xs):",
                "    ids = [body.a]",
                "    await one(ids)",
                "    await dup(sorted(set(xs)))",
                "    await dup2(list(dict.fromkeys(xs)))",
                "    await mixed(['a'])",
                "    await mixed(xs)",
                "    await nokey(None)",
                "    await three([1, 2, 3])",
                "    await plain(xs)"]
BOUND_SVC = ["def one(ids):", "    if len(ids) > 1:", "        raise ValueError('one many')",
             "def dup(ids):", "    if len(ids) != len(set(ids)):", "        raise ValueError('dup')",
             "def dup2(ids):", "    if len(ids) != len(set(ids)):", "        raise ValueError('dup2')",
             "def mixed(ids):", "    if len(ids) > 1:", "        raise ValueError('mixed')",
             "def nokey(key=None):", "    if key is not None:", "        raise ValueError('nokey')",
             "def three(ids):", "    if len(ids) > 2:", "        raise ValueError('three')",
             "def plain(ids):", "    if len(ids) != len(set(ids)):", "        raise ValueError('plain')"]
BOUND_CALLS = [("one", 3), ("dup", 4), ("dup2", 5), ("mixed", 6), ("mixed", 7), ("nokey", 8), ("three", 9), ("plain", 10)]
BOUND_GUARDS = {k: (k, 2 + 3 * i, 3 + 3 * i, m) for i, (k, m) in enumerate(
    [("one", "one many"), ("dup", "dup"), ("dup2", "dup2"), ("mixed", "mixed"), ("nokey", "nokey"), ("three", "three"), ("plain", "plain")])}


def test_w2_each_bound_kind_drops_its_guard_and_unproven_ones_stay(tmp_path):
    dead = _dead(_world(tmp_path, BOUND_ROUTES, BOUND_SVC, BOUND_CALLS, BOUND_GUARDS))
    assert "one" in dead      # a local name assigned once to a one-element display
    assert "dup" in dead      # sorted(set(...)): no duplicates
    assert "dup2" in dead     # list(dict.fromkeys(...)): no duplicates
    assert "nokey" in dead    # `key is not None` with the argument None
    assert "three" not in dead   # three elements exceed `> 2`
    assert "plain" not in dead   # a raw list may hold duplicates


def test_w2_two_callers_one_can_trigger_the_guard_is_kept(tmp_path):
    u = _world(tmp_path, BOUND_ROUTES, BOUND_SVC, BOUND_CALLS, BOUND_GUARDS)
    assert "mixed" not in _dead(u)   # mixed(['a']) cannot trigger it, mixed(xs) can


def test_w2_a_collection_display_within_the_limit_is_dropped(tmp_path):
    routes = ["async def create(body):", "    await cap([1, 2])"]
    svc = ["def cap(ids):", "    if len(ids) > 2:", "        raise ValueError('cap')"]
    u = _world(tmp_path, routes, svc, [("cap", 2)], {"cap": ("cap", 2, 3, "cap")})
    assert _dead(u) == {"cap"}


def test_w2_dropped_guard_moves_to_unreachable_with_the_reason(tmp_path):
    routes = ["async def create(body, xs):", "    await dup(sorted(set(xs)))", "    await plain(xs)"]
    svc = ["def dup(ids):", "    if len(ids) != len(set(ids)):", "        raise ValueError('dup')",
           "def plain(ids):", "    if len(ids) != len(set(ids)):", "        raise ValueError('plain')"]
    uc = _uc(_world(tmp_path, routes, svc, [("dup", 2), ("plain", 3)],
                    {"dup": ("dup", 2, 3, "dup"), "plain": ("plain", 5, 6, "plain")}))
    shown = {x.outcome for x in uc.exceptions}
    assert "plain" in shown and "dup" not in shown
    dropped = [x for x in uc.unreachable if x.startswith("rule.guard:")]
    assert len(dropped) == 1 and dropped[0].startswith("rule.guard:dup:") and "no duplicates" in dropped[0]


# ---------- W1: only guards of functions on the walk ----------

def test_w1_a_guard_of_a_function_off_the_walk_is_not_attached(tmp_path):
    routes = ["async def create(body):", "    await used(body)"]
    svc = ["def used(b):", "    return 1", "def other(b):", "    if b:", "        raise ValueError('off the walk')"]
    uc = _uc(_world(tmp_path, routes, svc, [("used", 2)], {"off": ("other", 4, 5, "off the walk")}))
    assert not [x for x in uc.exceptions if x.outcome == "off the walk"]


# ---------- W3: the catcher's status and message ----------

CATCH_SVC = ["def svc(b):", "    if b:", "        raise ValueError('bad input')"]
CATCH_G = {"g": ("svc", 2, 3, "bad input")}


def _catch(tmp_path, routes, calls=None):
    return _uc(_world(tmp_path, routes, CATCH_SVC, calls or [("svc", 3)], CATCH_G))


def test_w3_a_route_handler_that_maps_the_error_to_a_status_and_message(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
                           "        raise HTTPException(status_code=422, detail='Invalid filters')"])
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (422, "Invalid filters") and x.caught_by


def test_w3_a_handler_that_passes_str_exc_on_keeps_the_guards_message(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError as exc:",
                           "        raise HTTPException(status_code=422, detail=str(exc))"])
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (422, "bad input")


def test_w3_a_base_class_or_tuple_catches_the_type(tmp_path):
    for i, clause in enumerate(("except (KeyError, ValueError):", "except Exception:")):
        (tmp_path / str(i)).mkdir()
        uc = _catch(tmp_path / str(i), ["async def create(body):", "    try:", "        await svc(body)", "    " + clause,
                                        "        raise HTTPException(status_code=409, detail='Conflict')"])
        assert [x.status for x in uc.exceptions] == [409], clause


def test_w3_a_quiet_swallow_removes_the_row(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:", "        return None"])
    assert uc.exceptions == []


def test_w3_another_exception_type_does_not_change_the_row(tmp_path):
    uc = _catch(tmp_path, ["async def create(body):", "    try:", "        await svc(body)", "    except KeyError:",
                           "        raise HTTPException(status_code=404, detail='Missing')"])
    [x] = uc.exceptions
    assert (x.status, x.outcome) == (0, "bad input")


def test_w3_paths_that_disagree_leave_the_row_as_it_is(tmp_path):
    routes = ["async def create(body):", "    try:", "        await svc(body)", "    except ValueError:",
              "        raise HTTPException(status_code=422, detail='Invalid')", "    await svc(body)"]
    uc = _catch(tmp_path, routes, [("svc", 3), ("svc", 6)])
    assert all(x.status == 0 and x.outcome == "bad input" for x in uc.exceptions)


def test_w3_a_wrapper_that_awaits_its_parameter_inside_try_is_a_catcher(tmp_path):
    routes = ["async def create(body):", "    await _call(svc(body))"]
    svc = CATCH_SVC + ["async def _call(op):", "    try:", "        return await op", "    except ValueError:",
                       "        raise HTTPException(status_code=422, detail='Wrapped')"]
    uc = _uc(_world(tmp_path, routes, svc, [("svc", 2), ("_call", 2)], CATCH_G))
    assert [(x.status, x.outcome) for x in uc.exceptions] == [(422, "Wrapped")]


# ---------- W4: the test page never claims a gap ----------

def test_w4_header_says_what_a_dash_means_and_never_reports_gaps():
    from api.services.wiki.understanding import fn_pages
    src = open(fn_pages.__file__, encoding="utf-8").read()
    assert "does not say that none exists" in src
    assert "not covered" not in src.replace("# W4: never a claim that something is not covered", "")


# ---------- W5: mock and ER ----------

def test_w5_required_flag_comes_from_a_required_or_min_length_rule():
    def r(c, **v):
        return Rule(source="x", merge_key="k", constraint=c, values=v)
    assert _requires(r("required")) and _requires(r("min_length", min=1)) and not _requires(r("min_length", min=0))


def test_w5_a_nullable_foreign_key_is_zero_or_one():
    ents = [("Task", "Task", [{"name": "goal_id", "type": "UUID | None"}]), ("Goal", "Goal", [{"name": "id", "type": "UUID"}])]
    assert '}o--o| e2 : "goal"' in data_model(ents, {})
    ents[0][2][0]["type"] = "UUID"
    assert '}o--|| e2 : "goal"' in data_model(ents, {})
