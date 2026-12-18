"""Retrievers. All of them have the same two methods:

    retriever.index(texts)          # list of passage strings
    retriever.search(query, k)      # -> list of (passage_index, score), best first
"""

import hashlib
import os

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


class DenseRetriever:
    """Bi-encoder retrieval with sentence-transformers + a FAISS inner product index.

    Embeddings are normalised, so inner product = cosine similarity.
    Passage embeddings are kept in memory (md5 of the text -> vector), so a passage that is
    indexed again (e.g. a document shared by two questions) is not encoded twice.
    If cache_file (.npz) is given they are also saved to disk and reused in the next runs.
    """

    def __init__(self, model_name, batch_size=64, query_prompt=None, fp16=False, cache_file=None):
        import torch
        from sentence_transformers import SentenceTransformer

        device = "cuda" if torch.cuda.is_available() else "cpu"
        # note: on our GTX 1660 fp16 was 4x SLOWER than fp32, so fp16 is off by default
        # (some models, like Qwen3-Embedding, load in bfloat16 by default, which old GPUs lack)
        dtype = torch.float16 if (fp16 and device == "cuda") else torch.float32
        model_kwargs = {"dtype": dtype}
        self.model = SentenceTransformer(model_name, device=device, model_kwargs=model_kwargs)
        if query_prompt is not None:
            # encode_query() uses the "query" prompt of the model
            self.model.prompts["query"] = query_prompt
        self.batch_size = batch_size
        self.cache = {}
        self.cache_file = cache_file
        if cache_file is not None and os.path.exists(cache_file):
            self.load_cache()
        self.index_ = None
        # if set, the embeddings of the whole corpus are saved in this .npy file
        self.matrix_file = None

    def load_cache(self):
        saved = np.load(self.cache_file)
        self.cache = dict(zip(saved["keys"].tolist(), saved["vectors"]))
        print(f"Loaded {len(self.cache)} embeddings from {self.cache_file}")

    def save_cache(self):
        folder = os.path.dirname(self.cache_file)
        if folder:
            os.makedirs(folder, exist_ok=True)
        # write to a temporary file first, so a crash does not leave a broken cache
        tmp_file = self.cache_file + ".tmp.npz"
        np.savez(tmp_file, keys=np.array(list(self.cache.keys())), vectors=np.stack(list(self.cache.values())))
        os.replace(tmp_file, self.cache_file)

    def encode_passages(self, texts):
        """Encode (and cache) all the passages that are not in the cache yet."""
        new_texts = list(dict.fromkeys(t for t in texts if text_key(t) not in self.cache))
        if new_texts:
            vectors = self.model.encode_document(
                new_texts, batch_size=self.batch_size, normalize_embeddings=True,
                convert_to_numpy=True, show_progress_bar=len(new_texts) > 1000,
            )
            for text, vec in zip(new_texts, vectors):
                self.cache[text_key(text)] = vec.astype(np.float32)
            if self.cache_file is not None:
                self.save_cache()

    def encode_corpus(self, texts, block_size=50000):
        """Embeddings of a big corpus, as one matrix. It is much lighter than the cache
        (no dictionary and no copies). It is saved in matrix_file to reuse it."""
        if os.path.exists(self.matrix_file):
            matrix = np.load(self.matrix_file)
            if len(matrix) != len(texts):
                raise ValueError(f"{self.matrix_file} is from another corpus, delete it")
            return matrix
        dim = self.model.get_embedding_dimension()
        matrix = np.empty((len(texts), dim), dtype=np.float32)
        for start in range(0, len(texts), block_size):
            block = texts[start:start + block_size]
            matrix[start:start + len(block)] = self.model.encode_document(
                block, batch_size=self.batch_size, normalize_embeddings=True,
                convert_to_numpy=True, show_progress_bar=False,
            )
            print(f"Encoded {start + len(block)}/{len(texts)} passages", flush=True)
        os.makedirs(os.path.dirname(self.matrix_file) or ".", exist_ok=True)
        np.save(self.matrix_file, matrix)
        return matrix

    def index(self, texts):
        import faiss

        if self.matrix_file is not None:
            matrix = self.encode_corpus(texts)
        else:
            self.encode_passages(texts)
            matrix = np.stack([self.cache[text_key(t)] for t in texts])
        self.index_ = faiss.IndexFlatIP(matrix.shape[1])
        self.index_.add(matrix)

    def search(self, query, k=10):
        k = min(k, self.index_.ntotal)
        q = self.model.encode_query([query], normalize_embeddings=True, convert_to_numpy=True)
        scores, ids = self.index_.search(q.astype(np.float32), k)
        return [(int(i), float(s)) for i, s in zip(ids[0], scores[0])]


class HybridRetriever:
    """Combines a sparse and a dense retriever with Reciprocal Rank Fusion (RRF):
    score(p) = sum over retrievers of 1 / (rrf_k + rank of p)."""

    def __init__(self, sparse, dense, rrf_k=60, depth=100):
        self.sparse = sparse
        self.dense = dense
        self.rrf_k = rrf_k
        self.depth = depth  # how many results of each retriever are fused

    def index(self, texts):
        self.sparse.index(texts)
        self.dense.index(texts)

    def search(self, query, k=10):
        fused = {}
        for retriever in (self.sparse, self.dense):
            for rank, (idx, _) in enumerate(retriever.search(query, self.depth), start=1):
                fused[idx] = fused.get(idx, 0.0) + 1.0 / (self.rrf_k + rank)
        best = sorted(fused.items(), key=lambda item: item[1], reverse=True)
        return best[:k]


# short names for the embedding models we compare: (hugging face id, query prompt, batch size)
# A query prompt of None means we keep the prompts configured in the model itself.
DENSE_MODELS = {
    # the bge model card recommends this instruction for short queries -> passages
    "bge-small": ("BAAI/bge-small-en-v1.5", "Represent this sentence for searching relevant passages: ", 64),
    # small batch: with 64 it ran out of memory on the Colab T4 (some passages have > 1000 tokens)
    "qwen3-emb": ("Qwen/Qwen3-Embedding-0.6B", None, 8),
}


def make_dense(short_name):
    model_name, query_prompt, batch_size = DENSE_MODELS[short_name]
    cache_file = os.path.join("data", "embeddings", short_name + ".npz")
    return DenseRetriever(model_name, batch_size=batch_size, query_prompt=query_prompt, cache_file=cache_file)


def text_key(text):
    """Short key that identifies a passage in the embedding cache."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def top_k(scores, k):
    """Indices and scores of the k highest values of a numpy array."""
    k = min(k, len(scores))
    best = np.argsort(-scores)[:k]
    return [(int(i), float(scores[i])) for i in best]


def make_retriever(name):
    """Names: tfidf, bm25, dense:<model>, hybrid:<model>  (model = key of DENSE_MODELS)"""
    if name == "tfidf":
        return TfidfRetriever()
    if name == "bm25":
        return BM25Retriever()
    if name.startswith("dense:"):
        return make_dense(name.split(":", 1)[1])
    if name.startswith("hybrid:"):
        return HybridRetriever(BM25Retriever(), make_dense(name.split(":", 1)[1]))
    raise ValueError(f"unknown retriever: {name}")
