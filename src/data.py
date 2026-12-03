"""Helpers to load TriviaQA (Wikipedia domain) and our processed splits."""

import json
import os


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


def read_evidence(filename, evidence_dir):
    """Read the text of one Wikipedia evidence document."""
    path = os.path.join(evidence_dir, filename)
    with open(path, encoding="utf-8") as f:
        return f.read()
