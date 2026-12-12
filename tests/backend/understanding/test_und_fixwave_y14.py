"""Fix wave Y14 (audit accuracy-audit-developer-slice13, must-fix 1-4): guard claims on `return None` exits, the verb
check's clause boundary, the dangling chain after clause-level meta removals, and Sources lines that stay put.
Each rule has a must-fire and a must-not-fire case taken from the audit text. No model is called."""
from api.services.wiki.understanding import page_checks as pc
from api.services.wiki.understanding.files import SourceFile
from api.services.wiki.understanding.model import Fact, FileMeta, Function, Understanding


def sf(path, text, component="c"):
    return SourceFile(path=path, text=text, lines=text.split("\n"), sha256="0", kind="code", component=component,
                      is_test=False)


def world(files, fns=(), facts=()):
    """files: {path: text}; fns: (path, name, start, end)."""
    snap = {p: sf(p, t) for p, t in files.items()}
    functions = {f"{p}::{n}": Function(id=f"{p}::{n}", name=n, qualified=n, path=p, start=a, end=b)
                 for p, n, a, b in fns}
    fmeta = {p: FileMeta(lines=len(t.split("\n")), sha256="0", kind="code", component="c", is_test=False)
             for p, t in files.items()}
    return Understanding(root="/r", files=fmeta, functions=functions, facts=list(facts)), snap


# ---- Item 1: a guard whose exit is `return None` makes a true "returns None" claim -------------------------------

ACCOUNT_P = "core/auth/public.py"
# the signature is annotated as in core/auth/public.py:55-60 (`-> AccountRead | None`)
ACCOUNT_NONE = "\n".join([
    "async def get_active_account(session, account_id, multi) -> AccountRead | None:",   # 1
    "    if account_id != 1 and not multi:",                       # 2
    "        return None",                                         # 3
    "    return session",                                          # 4
])
ACCOUNT_BARE_TYPED = ACCOUNT_NONE.replace("        return None", "        return")
ACCOUNT_BARE = ACCOUNT_BARE_TYPED.replace(" -> AccountRead | None:", ":")


def _guarded(text):
    fid = f"{ACCOUNT_P}::get_active_account"
    facts = [Fact(kind="rule.guard", key="g:1", attrs={"condition_text": "account_id != 1"}, path=ACCOUNT_P,
                  start=2, end=3, fn=fid)]
    return world({ACCOUNT_P: text}, fns=[(ACCOUNT_P, "get_active_account", 1, 4)], facts=facts)


def test_1_return_none_exit_keeps_the_returns_none_claim():   # audit key_flows #82
    u, snap = _guarded(ACCOUNT_NONE)
    md = ("`get_active_account` itself returns `None` for disabled or incomplete accounts, and for any account "
          "other than account 1 when `multi_workspace_enabled` is off.\n")
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


def test_1_bare_return_still_removes_a_returns_none_claim():   # must fire: no None on the exit
    u, snap = _guarded(ACCOUNT_BARE)
    md = "`get_active_account` returns `None` for disabled accounts.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1_return_none_exit_without_a_none_annotation_still_removes_the_claim():   # Y9-3 keeps its removal
    u, snap = _guarded(ACCOUNT_NONE.replace(" -> AccountRead | None:", ":"))
    md = "`get_active_account` returns `None` for disabled accounts.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1_returns_error_claim_on_a_return_none_exit_still_goes():   # must fire: the claim is wrong either way
    u, snap = _guarded(ACCOUNT_NONE)
    md = "`get_active_account` returns an error for disabled accounts.\n"
    out, n = pc.check_guard_exits(md, u, snap)
    assert n == 1 and out.strip() == ""


def test_1_bare_return_in_a_function_annotated_none_able_keeps_the_returns_none_claim():
    u, snap = _guarded(ACCOUNT_BARE_TYPED)
    md = "`get_active_account` returns `None` for disabled accounts.\n"
    assert pc.check_guard_exits(md, u, snap) == (md, 0)


# ---- Item 2: a code span is the subject only of its own clause ----------------------------------------------------

TASK_TEXT = "\n".join([
    "def create_task_in_uow(s):",     # 1
    "    s.add(1)",                   # 2
    "    s.flush()",                  # 3
])


def test_2_later_and_the_clause_is_not_judged_against_the_subject():   # audit modules-tasks #63
    u, snap = world({"m/t.py": TASK_TEXT}, [("m/t.py", "create_task_in_uow", 1, 3)])
    md = ("`create_task_in_uow` handles task creation, and the update path reconciles goal links and validates "
          "entity and goal references.\n")
    assert pc.check_verb_families(md, u, snap) == (md, 0)


def test_2_verb_in_the_subjects_own_clause_is_still_judged():   # must fire
    u, snap = world({"m/t.py": TASK_TEXT}, [("m/t.py", "create_task_in_uow", 1, 3)])
    md = "`create_task_in_uow` reconciles goal links, and the update path validates entity references.\n"
    out, n = pc.check_verb_families(md, u, snap)
    assert n == 1 and out.strip() == ""


# ---- Item 3: a referent opener after a clause-level or sentence-level meta removal goes too -----------------------

def test_3_their_left_by_a_clause_level_meta_removal_goes():   # audit overview :43
    md = ("The web UI modules, which consume these modules through client API layers, are not covered by the "
          "provided context, so their folders are not described here.\n")
    out, n = pc.strip_meta(md)
    assert "Their folders" not in out and "folders are not described" not in out


def test_3_this_section_left_by_a_clause_level_meta_removal_goes():   # audit overview :74
    md = ("This section lists the main user actions and the endpoints behind them. The context does not name the "
          "flow pages, so this section does not link to them.\n")
    out, n = pc.strip_meta(md)
    assert "does not link to them" not in out


def test_3_those_sections_after_a_removed_sentence_goes():   # audit configuration :32
    md = ("The supplied material is limited. Build and Deployment and Environments are also unsupported: the "
          "context contains no build tool configuration. Those sections cannot be documented from this material.\n")
    out, n = pc.strip_meta(md)
    assert "Those sections" not in out and "The supplied material is limited." in out


def test_3_page_subject_after_a_removed_sentence_is_kept():   # page-subject exemption
    md = "The context does not name the flow pages. This component also keeps rows.\n"
    out, n = pc.strip_meta(md)
    assert out.strip() == "This component also keeps rows."


def test_3_clause_kept_half_without_a_referent_opener_is_kept():   # must not fire
    md = "The context does not name the flow pages, so the flow pages stay unlisted.\n"
    out, n = pc.strip_meta(md)
    assert out.strip() == "The flow pages stay unlisted."


# ---- Item 4: a Sources line that belongs to a table or a paragraph never moves into a later paragraph -------------

def test_4_sources_line_under_a_table_stays_in_place_when_a_later_paragraph_names_its_function():   # audit #25, #84
    text = "def g_one(x):\n    return x\n"
    u, _ = world({"app/g.py": text}, fns=[("app/g.py", "g_one", 1, 2)])
    md = ("| Route | Handler |\n|---|---|\n| `GET /x` | `g_one` |\n\n"
          "Sources: [app/g.py:1-2]()\n\n"
          "Filtering is applied in the service layer by `g_one`.\n")
    assert pc.realign_sources(md, u) == (md, 0)


def test_4_sources_line_under_a_table_with_no_paragraph_after_it_stays():
    text = "def g_one(x):\n    return x\n"
    u, _ = world({"app/g.py": text}, fns=[("app/g.py", "g_one", 1, 2)])
    md = "| Route | Handler |\n|---|---|\n| `GET /x` | `g_one` |\n\nSources: [app/g.py:1-2]()\n"
    assert pc.realign_sources(md, u) == (md, 0)


def test_4_paragraph_line_is_not_moved_into_a_later_paragraph_that_has_its_own_line():   # audit modules-goals
    # Z5-6: superseded; a line whose cites sit only in the next paragraph now moves there (its twin there merges)
    text = "def g_one(x):\n    return x\n\ndef h_one(x):\n    return x\n"
    u, _ = world({"app/g.py": text}, fns=[("app/g.py", "g_one", 1, 2), ("app/g.py", "h_one", 4, 5)])
    md = ("Intro paragraph about the page.\n\n"
          "Sources: [app/g.py:1-2]()\n\n"
          "The function `g_one` returns its input.\n\n"
          "Sources: [app/g.py:4-5]()\n\n"
          "The function `h_one` returns its output.\n\n"
          "Sources: [app/g.py:4-5]()\n")
    out, n = pc.realign_sources(md, u)
    merged, m = pc.merge_sources(out)
    assert merged == ("Intro paragraph about the page.\n\nThe function `g_one` returns its input.\n\n"
                      "Sources: [app/g.py:1-2]()\n\nThe function `h_one` returns its output.\n\n"
                      "Sources: [app/g.py:4-5]()\n")
