"""Helpers to load TriviaQA (Wikipedia domain) and our processed splits."""

import hashlib
import json
import os
from urllib.parse import unquote


def load_triviaqa_json(path):
    """Load one of the original TriviaQA qa/*.json files.

    If the file is a verified eval file, only the questions that are part of the
    verified evaluation are kept (same filter as the official scorer).
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    questions = data["Data"]
    if data.get("VerifiedEval", False):
        questions = [q for q in questions if q.get("QuestionPartOfVerifiedEval", False)]
    return questions


def simplify_question(raw):
    """Keep only the fields we need from a raw TriviaQA question."""
    answer = raw["Answer"]
    return {
        "id": raw["QuestionId"],
        "question": raw["Question"],
        "answer": {
            "Value": answer["Value"],
            "Aliases": answer.get("Aliases", []),
            "NormalizedAliases": answer.get("NormalizedAliases", []),
            "NormalizedValue": answer.get("NormalizedValue", ""),
        },
        "docs": [page["Filename"] for page in raw.get("EntityPages", [])],
    }


def save_jsonl(rows, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def load_jsonl(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def to_scorer_format(questions):
    """Build a dict in the format expected by the official scorer
    (triviaqa_official/evaluation/triviaqa_evaluation.py)."""
    data = []
    for q in questions:
        data.append({"QuestionId": q["id"], "Question": q["question"], "Answer": q["answer"]})
    return {"Version": 1.0, "Domain": "Wikipedia", "VerifiedEval": False, "Data": data}


# Characters that are not allowed in Windows file names. Some TriviaQA evidence files
# contain them (e.g. "Do_They_Know_It's_Christmas?.txt" or "Chevrolet_C/K.txt"), so we
# percent-encode them when extracting the archive (see scripts/extract_evidence.py).
# Also, Windows file names are case-insensitive and some documents only differ in
# case, so we add a short hash of the original name to make every name unique.
UNSAFE_CHARS = '%<>:"/\\|?*'


def safe_filename(filename):
    """Turn a TriviaQA evidence filename into a unique name that works on every OS.

    Example: "Chevrolet_C/K.txt" -> "Chevrolet_C%2FK__1a2b3c4d.txt"
    """
    out = []
    for ch in filename:
        if ch in UNSAFE_CHARS:
            out.append("%{:02X}".format(ord(ch)))
        else:
            out.append(ch)
    name = "".join(out)
    short_hash = hashlib.md5(filename.encode("utf-8")).hexdigest()[:8]
    base, ext = os.path.splitext(name)
    return f"{base}__{short_hash}{ext}"


def original_filename(safe_name):
    """Inverse of safe_filename(): remove the hash and decode the characters."""
    base, ext = os.path.splitext(safe_name)
    return unquote(base.rsplit("__", 1)[0]) + ext


def list_evidence(evidence_dir):
    """Original names of all the extracted evidence documents, always in the same order."""
    return sorted(original_filename(name) for name in os.listdir(evidence_dir))


def read_evidence(filename, evidence_dir):
    """Read the text of one Wikipedia evidence document.

    `filename` is the original name from the dataset ("Filename" field).
    """
    path = os.path.join(evidence_dir, safe_filename(filename))
    with open(path, encoding="utf-8") as f:
        return f.read()
