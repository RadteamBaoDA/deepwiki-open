"""TokenBudgetToEmbeddings: batches stay under the token budget and vectors map back in order."""

from types import SimpleNamespace

from adalflow.core.types import Document

from api.rag.pipeline import TokenBudgetToEmbeddings


class FakeEmbedder:
    def __init__(self):
        self.batches = []

    def __call__(self, input):
        self.batches.append(list(input))
        return SimpleNamespace(
            error=None, data=[SimpleNamespace(embedding=[float(len(t))]) for t in input]
        )


def test_batches_respect_token_budget_and_order():
    docs = [Document(text="word " * n) for n in (30, 30, 30, 5, 80)]
    fake = FakeEmbedder()
    out = TokenBudgetToEmbeddings(fake, batch_size=10, max_batch_tokens=70)(docs)

    assert [len(b) for b in fake.batches] == [2, 2, 1]  # 60 | 30+5 | 80 (oversized chunk alone)
    assert [d.vector[0] for d in out] == [float(len(d.text)) for d in docs]
    assert docs[0].vector in (None, [])  # input not mutated
