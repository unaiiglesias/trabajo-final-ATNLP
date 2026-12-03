import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.evaluation import normalize_answer, passage_has_answer, recall_at_k


def test_normalize_answer():
    assert normalize_answer("The Guns of Navarone!") == "guns of navarone"
    assert normalize_answer("  An   apple ") == "apple"


def test_passage_has_answer_whole_words():
    passage = "The 1961 movie The Guns of Navarone was a success."
    assert passage_has_answer(passage, ["guns of navarone"])
    assert passage_has_answer(passage, ["1961"])
    # "gun" is only part of the word "guns", so it should not match
    assert not passage_has_answer(passage, ["gun"])
    assert not passage_has_answer(passage, ["fitness"])


def test_passage_has_answer_ignores_empty_alias():
    assert not passage_has_answer("some text", ["", "  "])


def test_recall_at_k():
    hits = [
        [True, False, False],   # found at rank 1
        [False, False, True],   # found at rank 3
        [False, False, False],  # never found
        [False, True, False],   # found at rank 2
    ]
    r = recall_at_k(hits, ks=(1, 2, 3))
    assert r[1] == 0.25
    assert r[2] == 0.5
    assert r[3] == 0.75
