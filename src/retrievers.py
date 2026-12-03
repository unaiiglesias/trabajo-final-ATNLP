"""Retrievers. All of them have the same two methods:

    retriever.index(texts)          # list of passage strings
    retriever.search(query, k)      # -> list of (passage_index, score), best first
"""

import bm25s
import numpy as np
import Stemmer
from sklearn.feature_extraction.text import TfidfVectorizer


class TfidfRetriever:
    def __init__(self):
        self.vectorizer = None
        self.matrix = None

    def index(self, texts):
        self.vectorizer = TfidfVectorizer(lowercase=True, stop_words="english", sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform(texts)

    def search(self, query, k=10):
        query_vec = self.vectorizer.transform([query])
        # rows of the tf-idf matrix are L2-normalised, so the dot product is the cosine similarity
        scores = (self.matrix @ query_vec.T).toarray().ravel()
        return top_k(scores, k)


class BM25Retriever:
    def __init__(self, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.stemmer = Stemmer.Stemmer("english")
        self.model = None
        self.n_docs = 0

    def index(self, texts):
        tokens = bm25s.tokenize(texts, stopwords="en", stemmer=self.stemmer, show_progress=False)
        self.model = bm25s.BM25(k1=self.k1, b=self.b)
        self.model.index(tokens, show_progress=False)
        self.n_docs = len(texts)

    def search(self, query, k=10):
        k = min(k, self.n_docs)  # bm25s raises an error if k > number of passages
        query_tokens = bm25s.tokenize(query, stopwords="en", stemmer=self.stemmer, show_progress=False)
        docs, scores = self.model.retrieve(query_tokens, k=k, show_progress=False)
        return [(int(d), float(s)) for d, s in zip(docs[0], scores[0])]


def top_k(scores, k):
    """Indices and scores of the k highest values of a numpy array."""
    k = min(k, len(scores))
    best = np.argsort(-scores)[:k]
    return [(int(i), float(scores[i])) for i in best]


def make_retriever(name):
    if name == "tfidf":
        return TfidfRetriever()
    if name == "bm25":
        return BM25Retriever()
    raise ValueError(f"unknown retriever: {name}")
