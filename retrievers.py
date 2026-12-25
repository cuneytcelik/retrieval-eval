"""Three retrievers with the same interface: search(question, k) returns document ids."""

import math
import re
from collections import Counter

from sklearn.feature_extraction.text import TfidfVectorizer

STOPWORDS = set("a an and are at be by can do does for from has have how i if in is it its my of on or should that the to what when where which why with".split())


def tokenize(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS]


class BM25:
    """Okapi BM25, a ranking by shared words."""

    def __init__(self, docs, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.counts = {i: Counter(tokenize(t)) for i, t in docs.items()}
        self.length = {i: sum(c.values()) for i, c in self.counts.items()}
        self.mean_length = sum(self.length.values()) / len(docs)
        df = Counter(term for c in self.counts.values() for term in c)
        self.idf = {t: math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) for t, n in df.items()}

    def score(self, terms, doc_id):
        counts = self.counts[doc_id]
        norm = self.k1 * (1 - self.b + self.b * self.length[doc_id] / self.mean_length)
        return sum(self.idf[t] * counts[t] * (self.k1 + 1) / (counts[t] + norm) for t in terms if t in counts)

    def search(self, question, k):
        terms = tokenize(question)
        return sorted(self.counts, key=lambda i: -self.score(terms, i))[:k]


class CharNgrams:
    """TF-IDF on parts of words, so 'trade' also finds 'traders'."""

    def __init__(self, docs):
        self.ids = list(docs)
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(" ".join(tokenize(t)) for t in docs.values())

    def search(self, question, k):
        scores = (self.matrix @ self.vectorizer.transform([" ".join(tokenize(question))]).T).toarray().ravel()
        return [self.ids[i] for i in (-scores).argsort(kind="stable")[:k]]


class Hybrid:
    """Reciprocal rank fusion of several retrievers."""

    def __init__(self, retrievers, depth=10, c=60):
        self.retrievers, self.depth, self.c = retrievers, depth, c

    def search(self, question, k):
        scores = Counter()
        for retriever in self.retrievers:
            for rank, doc_id in enumerate(retriever.search(question, self.depth), start=1):
                scores[doc_id] += 1 / (self.c + rank)
        return [doc_id for doc_id, _ in scores.most_common(k)]
