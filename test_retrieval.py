import pytest

from corpus import DOCS, QUESTIONS
from evaluate import evaluate, recall_at_k, reciprocal_rank
from retrievers import BM25, CharNgrams, Hybrid


def test_metrics():
    assert recall_at_k(["a", "b"], {"b", "c"}) == 0.5
    assert reciprocal_rank(["a", "b"], {"b"}) == 0.5
    assert reciprocal_rank(["a"], {"b"}) == 0


def test_labels_point_to_real_documents():
    assert all(relevant <= set(DOCS) for _, relevant in QUESTIONS)


def test_rare_words_count_more():
    bm25 = BM25({"a": "grid grid meter", "b": "grid turbine", "c": "grid pump"})
    assert bm25.search("grid turbine", 1) == ["b"]


@pytest.mark.parametrize("make", [BM25, CharNgrams, lambda d: Hybrid([BM25(d), CharNgrams(d)])])
def test_quality_does_not_drop(make):
    result = evaluate(make(DOCS), QUESTIONS, k=3)
    assert result["recall"] >= 0.8
    assert result["mrr"] >= 0.7


def test_fusion_rewards_agreement():
    class Fixed:
        def __init__(self, *ids):
            self.ids = list(ids)

        def search(self, question, k):
            return self.ids[:k]

    assert Hybrid([Fixed("a", "b"), Fixed("c", "b")]).search("", 1) == ["b"]
