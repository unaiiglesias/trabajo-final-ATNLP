"""Reranker: a cross-encoder reads the question and a passage together and gives a score.

It is slower but more precise than the retrievers, so we only use it to sort again
the top passages that a retriever found.
"""

# short names of the models we compare
RERANKER_MODELS = {
    "minilm": "cross-encoder/ms-marco-MiniLM-L6-v2",  # small and fast (23M parameters)
    "bge-m3": "BAAI/bge-reranker-v2-m3",              # bigger (568M parameters)
}


class Reranker:
    def __init__(self, short_name, batch_size=32):
        import torch
        from sentence_transformers import CrossEncoder

        # fp32, the same as the embedding models
        self.model = CrossEncoder(RERANKER_MODELS[short_name], max_length=512,
                                  model_kwargs={"dtype": torch.float32})
        self.batch_size = batch_size

    def score(self, question, texts):
        pairs = [(question, text) for text in texts]
        return self.model.predict(pairs, batch_size=self.batch_size, show_progress_bar=False)


def sort_passages(passages, scores):
    """Sort the passages (dicts) by the scores of the reranker, best first."""
    scored = [{**passage, "score": float(score)} for passage, score in zip(passages, scores)]
    return sorted(scored, key=lambda p: p["score"], reverse=True)
