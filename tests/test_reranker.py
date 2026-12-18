import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.reranker import sort_passages


def test_sort_passages():
    passages = [{"text": "a", "score": 9.0}, {"text": "b", "score": 8.0}, {"text": "c", "score": 7.0}]
    result = sort_passages(passages, [0.1, 0.5, 0.3])
    assert [p["text"] for p in result] == ["b", "c", "a"]
    assert result[0]["score"] == 0.5  # the score of the reranker replaces the old one
    assert passages[0]["score"] == 9.0  # the original passages do not change
