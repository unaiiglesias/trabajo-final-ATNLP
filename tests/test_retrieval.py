import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.chunking import chunk_text, doc_title
from src.retrievers import BM25Retriever, TfidfRetriever

PASSAGES = [
    "The Guns of Navarone is a 1961 film about the Dodecanese Campaign.",
    "Callan Pinckney was an American fitness professional.",
    "Marie Curie won her first Nobel Prize in 1903.",
    "The cat sat on the mat and looked at the dog.",
]


def test_chunk_text_sizes_and_overlap():
    text = " ".join(str(i) for i in range(250))
    chunks = chunk_text(text, size=100, overlap=20)
    assert len(chunks) == 3  # windows start at 0, 80, 160
    assert chunks[0].split()[0] == "0" and chunks[0].split()[-1] == "99"
    assert chunks[1].split()[0] == "80"  # 20 words of overlap
    assert chunks[-1].split()[-1] == "249"  # nothing is lost at the end


def test_chunk_text_short_and_empty():
    assert chunk_text("just a few words", size=100, overlap=20) == ["just a few words"]
    assert chunk_text("", size=100, overlap=20) == []


def test_doc_title():
    assert doc_title("The_Guns_of_Navarone_(film).txt") == "The Guns of Navarone (film)"


def check_retriever(retriever):
    retriever.index(PASSAGES)
    results = retriever.search("When did Marie Curie win the Nobel Prize?", k=2)
    assert results[0][0] == 2
    assert len(results) == 2
    # asking for more passages than there are must not crash
    assert len(retriever.search("fitness", k=50)) == len(PASSAGES)


def test_tfidf_retriever():
    check_retriever(TfidfRetriever())


def test_bm25_retriever():
    check_retriever(BM25Retriever())
