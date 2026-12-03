"""Evaluation helpers: answer matching in passages and Recall@k.

We reuse the answer normalization of the official TriviaQA scorer so that
retrieval metrics and QA metrics use the same notion of "contains the answer".
"""

import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "triviaqa_official"))
from evaluation.triviaqa_evaluation import normalize_answer  # noqa: E402


def passage_has_answer(passage, normalized_aliases):
    """True if the normalized passage contains one of the aliases as whole words.

    `normalized_aliases` should be answer["NormalizedAliases"] (already normalized
    by the dataset authors with the same function).
    """
    text = " " + normalize_answer(passage) + " "
    for alias in normalized_aliases:
        alias = alias.strip()
        if alias and (" " + alias + " ") in text:
            return True
    return False


def recall_at_k(hits_per_question, ks=(1, 5, 10)):
    """Compute Recall@k.

    hits_per_question: list with one entry per question. Each entry is a list of
    booleans saying if the passage at that rank contains the answer.
    Returns a dict {k: recall}.
    """
    results = {}
    n = len(hits_per_question)
    for k in ks:
        found = sum(1 for hits in hits_per_question if any(hits[:k]))
        results[k] = found / n if n > 0 else 0.0
    return results
