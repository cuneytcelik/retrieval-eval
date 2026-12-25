"""Compare retrievers on labelled questions. Run: python evaluate.py"""

from corpus import DOCS, QUESTIONS
from retrievers import BM25, CharNgrams, Hybrid


def recall_at_k(found, relevant):
    return len(set(found) & relevant) / len(relevant)


def reciprocal_rank(found, relevant):
    return next((1 / rank for rank, d in enumerate(found, start=1) if d in relevant), 0.0)


def evaluate(retriever, questions, k=3):
    found = [(retriever.search(q, k), relevant) for q, relevant in questions]
    n = len(questions)
    return {
        "recall": sum(recall_at_k(f, r) for f, r in found) / n,
        "mrr": sum(reciprocal_rank(f, r) for f, r in found) / n,
        "missed": [q for (q, _), (f, r) in zip(questions, found) if not set(f) & r],
    }


def main(k=3):
    bm25, ngrams = BM25(DOCS), CharNgrams(DOCS)
    for name, retriever in {"bm25": bm25, "char n-grams": ngrams, "hybrid": Hybrid([bm25, ngrams])}.items():
        result = evaluate(retriever, QUESTIONS, k)
        print(f"{name:<13} recall@{k} {result['recall']:.2f}   mrr {result['mrr']:.2f}")
        for question in result["missed"]:
            print(f"{'':<13} missed: {question}")


if __name__ == "__main__":
    main()
