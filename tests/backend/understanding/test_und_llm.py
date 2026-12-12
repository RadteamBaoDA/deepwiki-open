import asyncio, pytest
from pydantic import BaseModel
from api.services.wiki.understanding import llm as L
from api.services.wiki.understanding.fake import FakeLLM
pytestmark = pytest.mark.asyncio

class S(BaseModel):
    a: int

def test_budgets():
    s = L.Settings()
    assert (s.out("writer"), s.B("writer")) == (8000, 8000)  # fix wave Y1: prompt_max caps B
    assert (s.room("writer"), s.room("planner")) == (21491, 21491)
    assert s.B("summarizer") == 8000 and s.B("planner") == 8000
    s16 = L.Settings(context_window=16384)
    assert (s16.out("writer"), s16.B("writer"), s16.room("writer")) == (4096, 8000, 10649)
    assert L.Settings().with_budget("writer", 6000).B("writer") == 6000
    with pytest.raises(ValueError, match="context_too_small"):
        L.Settings(context_window=8192)

def test_role_of():
    assert L.role_of("plan.A.repair") == "planner" and L.role_of("write.section") == "writer"
    with pytest.raises(ValueError):
        L.role_of("nope")

def test_parse_json_lenient():
    assert L.parse_json_lenient('```json\n{"a": 1,}\n```') == {"a": 1}
    assert L.parse_json_lenient('Here you go: {"a": [1, 2,]} thanks') == {"a": [1, 2]}
    assert L.parse_json_lenient("") is None and L.parse_json_lenient('{"a": ') is None

async def test_call_json_repair_then_ok():
    run = L.Run.create(FakeLLM({"plan.A": "no json here", "plan.A.repair": '{"a": 2}'}))
    assert (await run.call_json("p", S, step="plan.A")).a == 2
    assert [r.step for r in run.meter.records] == ["plan.A", "plan.A.repair"]

async def test_call_json_gives_none():
    run = L.Run.create(FakeLLM({"plan.A": ["", '{"b": 1}']}))
    assert await run.call_json("p", S, step="plan.A") is None

async def test_call_retries_then_raises():
    n = {"i": 0}
    def boom(p):
        n["i"] += 1
        if n["i"] < 3: raise RuntimeError("transient")
        return "ok"
    run = L.Run.create(FakeLLM({"extract": boom}))
    assert await run.call("p", step="extract") == "ok"
    assert [r.ok for r in run.meter.records] == [False, False, True]

async def test_parallel_limit():
    live = {"now": 0, "max": 0}
    class Slow:
        async def __call__(self, prompt, *, step, temperature=None, max_tokens=None):
            live["now"] += 1; live["max"] = max(live["max"], live["now"])
            await asyncio.sleep(0.01); live["now"] -= 1; return "x"
    run = L.Run.create(Slow(), L.Settings(parallel_requests=2))
    await asyncio.gather(*(run.call("p", step="extract") for _ in range(5)))
    assert live["max"] == 2

async def test_meter_summary():
    run = L.Run.create(FakeLLM({"extract": "abc"}))
    await run.call("hello world", step="extract"); await run.call("hi", step="extract")
    s = run.meter.summary()["extract"]
    assert s["calls"] == 2 and s["max_in"] == L.tok("hello world") and s["out_total"] == 2 * L.tok("abc")

async def test_fake_llm():
    f = FakeLLM({"extract": ["1", "2"]}, echo=True)
    assert [await f("p", step="extract", temperature=None, max_tokens=None) for _ in range(3)] == ["1", "2", "2"]
    assert await f("p", step="preflight", temperature=None, max_tokens=None) == "OK"
    with pytest.raises(KeyError):
        await FakeLLM()("p", step="extract", temperature=None, max_tokens=None)

async def test_generator_llm_overrides(monkeypatch):
    seen = {}
    class FakeStreamer:
        async def respond_stream(self, prompt):
            for c in ["he", "llo"]: yield c
    def create(*, provider, model, model_config):
        seen.update(provider=provider, cfg=model_config); return FakeStreamer()
    monkeypatch.setattr(L.ChatStreamer, "create", staticmethod(create))
    monkeypatch.setattr(L, "get_model_config", lambda p, m: {"model_kwargs": {"model": "m", "temperature": 0.7}})
    out = await L.GeneratorLLM("openai", "m")("p", step="extract", temperature=0.2, max_tokens=100)
    assert out == "hello" and seen["cfg"]["temperature"] == 0.2 and seen["cfg"]["max_tokens"] == 100 + 2048   # I1: always sent, plus thinking headroom
    assert L.GeneratorLLM("openai", "m").model_id == "openai:m"
    monkeypatch.setattr(L, "get_model_config", lambda p, m: {"model_kwargs": {"model": "m"}})
    await L.GeneratorLLM("anthropic", "m")("p", step="extract", temperature=0.0, max_tokens=100)
    assert "temperature" not in seen["cfg"] and seen["cfg"]["max_tokens"] == 100 + 2048   # config has none: not sent
