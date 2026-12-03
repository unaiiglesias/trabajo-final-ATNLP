import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.data import safe_filename


def test_safe_filename_removes_invalid_characters():
    for name in ["Chevrolet_C/K.txt", "Do_They_Know_It's_Christmas?.txt", "Reba:_Duets.txt"]:
        safe = safe_filename(name)
        assert not any(ch in safe for ch in '<>:"/\\|?*')
        assert safe.endswith(".txt")


def test_safe_filename_is_unique_for_case_and_encoding():
    # names that only differ in case must not collide on Windows
    assert safe_filename("Abc.txt").lower() != safe_filename("ABC.txt").lower()
    # "%3F" written literally must not collide with an encoded "?"
    assert safe_filename("a?.txt") != safe_filename("a%3F.txt")
