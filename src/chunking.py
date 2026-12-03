"""Split long evidence documents into short overlapping passages (chunks)."""

import os

from src.data import read_evidence


def chunk_text(text, size=100, overlap=20):
    """Split a text into windows of `size` words, consecutive windows share `overlap` words."""
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    words = text.split()
    if not words:
        return []
    step = size - overlap
    chunks = []
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break  # the last window already reaches the end of the text
    return chunks


def doc_title(filename):
    """'Guns_of_Navarone_(film).txt' -> 'Guns of Navarone (film)'"""
    name = os.path.splitext(filename)[0]
    return name.replace("_", " ")


def chunk_document(filename, evidence_dir, size=100, overlap=20):
    """Chunk one evidence document. Each chunk starts with the article title,
    since the title often helps to match the question."""
    text = read_evidence(filename, evidence_dir)
    title = doc_title(filename)
    passages = []
    for i, chunk in enumerate(chunk_text(text, size, overlap)):
        passages.append({"doc": filename, "chunk_id": i, "text": f"{title}: {chunk}"})
    return passages


class ChunkCache:
    """Keeps the chunks of documents already read, because several questions share documents."""

    def __init__(self, evidence_dir, size=100, overlap=20):
        self.evidence_dir = evidence_dir
        self.size = size
        self.overlap = overlap
        self.cache = {}

    def get(self, filename):
        if filename not in self.cache:
            self.cache[filename] = chunk_document(filename, self.evidence_dir, self.size, self.overlap)
        return self.cache[filename]

    def get_many(self, filenames):
        passages = []
        for filename in filenames:
            passages.extend(self.get(filename))
        return passages
