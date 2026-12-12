import re

import pytest
from fixture_llm import fixture_understanding

from api.services.wiki.content import RepoUrlContext
from api.services.wiki.understanding.fake import FakeLLM
from api.services.wiki.understanding.fn_matrix import build_matrix, build_scenarios
from api.services.wiki.understanding.fn_pages import (
    _CITE, PageBuilder, _all_cited, cites, llm_part, render_citations,
)
from api.services.wiki.understanding.fn_rules import build_state_machines, label_transitions, merge_rules
from api.services.wiki.understanding.fn_usecases import build_use_cases
from api.services.wiki.understanding.llm import Run

pytestmark = pytest.mark.asyncio


async def _builder(caps_update=None, goals=None):
    u, _, _ = await fixture_understanding()
    rules, _ = merge_rules(u, u.brief)
    ucs = build_use_cases(u, u.brief, rules)
    machines = build_state_machines(u, rules)
    label_transitions(machines, ucs)
    matrix = build_matrix(u, ucs)
    scen = build_scenarios(u, ucs, rules, matrix)
    caps = list(u.brief.capabilities)
    if caps_update:
        caps = [c.model_copy(update=caps_update) for c in caps]
    run = Run.create(FakeLLM(echo=True))
    b = PageBuilder(run, u, u.brief, caps=caps, rules=rules, ucs=ucs, machines=machines, matrix=matrix,
                    scenarios=scen, phrased={}, titles={}, goals=goals or {}, unknowns=[],
                    standalone={"UC-ORD-02"}, language="en")
    return b, run


def test_cites_default_limit_and_zero_means_all():
    labels = ["a.py:1", "b.py:1", "c.py:1", "d.py:1", "e.py:1"]
    assert cites(labels) == "[a.py:1]() [b.py:1]()"
    assert cites(labels, limit=0) == " ".join(f"[{lb}]()" for lb in labels)
    assert cites(["a", "a", "b", "c"]) == "[a]() [b]()"          # duplicates removed before the limit


def test_render_citations_short_label_keeps_full_url():
    ctx = RepoUrlContext(type="github", repo_url="https://github.com/o/r", default_branch="main")
    out = render_citations("Text [a/b/c/d.py:3-9]().", ctx)
    assert out.startswith("Text [c/d.py:3-9](https://github.com/o/r/blob/main/a/b/c/d.py")
    assert "[a/b/c/d.py" not in out


async def test_llm_part_cites_a_repeated_run_once_at_its_end():   # F1 + F3
    records = [("Sentence one.", ["a.py:1-2"]), ("Sentence two.", ["b.py:3-4"])]
    answer = "Sentence one. [E1]\nSentence two. [E1]\nSentence three. [E2]"
    text, removed = await llm_part(Run.create(FakeLLM({"fn.page": answer})), "x", "d", records, "en")
    assert text == "Sentence one. Sentence two. [a.py:1-2]() Sentence three. [b.py:3-4]()"
    assert len(_CITE.findall(text)) == 2 and removed == 0
    assert _all_cited(text)


def test_all_cited_rejects_an_uncited_tail():                     # F3: only a later citation covers an earlier sentence
    assert _all_cited("A. B [a.py:1-2]().") is True
    assert _all_cited("A [a.py:1-2](). B.") is False
    assert _all_cited("A.\nB [a.py:1-2]().") is False              # a citation in another paragraph does not count


async def test_feature_prompt_has_use_case_record_and_lines_stay_within_two_citations():   # F1 + F4
    b, run = await _builder()
    cap = b.caps[0]
    md = await b.feature(cap)
    prompts = [p for step, p, _ in run.llm.calls if step == "fn.page"]
    assert prompts and 'Use case "' in prompts[0]
    body = md.split("## Traceability", 1)[0]
    # one paragraph is one line of sentences, so the limit is checked per run of adjacent citation groups
    # (one sentence's group; F1: each sentence gets at most 2 labels)
    for line in body.splitlines():
        for m in re.finditer(r"(?:%s\s*)+" % _CITE.pattern, line):
            assert len(_CITE.findall(m.group(0))) <= 2, m.group(0)


async def test_who_uses_it_shows_actor_name_not_id():              # F5
    b, _ = await _builder(caps_update={"actors": ["actor-manager"]})
    md = await b.feature(b.caps[0])
    section = md.split("## Who Uses It", 1)[1].split("## Use Cases", 1)[0]
    assert "- MANAGER\n" in section  # J4: no citation on actor bullets
    assert "actor-manager" not in md
