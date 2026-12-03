"""Create the train / val / test splits required by the statement.

- test  = qa/verified-wikipedia-dev.json (only verified questions)
- val   = the first 7900 questions of qa/wikipedia-train.json
- train = the rest of qa/wikipedia-train.json

Usage:
    python scripts/prepare_data.py --raw-dir data/raw/triviaqa-rc --out-dir data/processed
"""

import argparse
import json
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.data import load_triviaqa_json, save_jsonl, simplify_question, to_scorer_format

NUM_VAL = 7900
NUM_VAL_SMALL = 500


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", default="data/raw/triviaqa-rc")
    parser.add_argument("--out-dir", default="data/processed")
    args = parser.parse_args()

    qa_dir = os.path.join(args.raw_dir, "qa")

    print("Loading wikipedia-train.json ...")
    train_raw = load_triviaqa_json(os.path.join(qa_dir, "wikipedia-train.json"))
    print("Loading verified-wikipedia-dev.json ...")
    test_raw = load_triviaqa_json(os.path.join(qa_dir, "verified-wikipedia-dev.json"))

    # keep the original order of the file: the first 7900 questions are validation
    all_train = [simplify_question(q) for q in train_raw]
    splits = {
        "val": all_train[:NUM_VAL],
        "train": all_train[NUM_VAL:],
        "val_dev500": all_train[:NUM_VAL_SMALL],
        "test": [simplify_question(q) for q in test_raw],
    }

    # sanity checks
    val_ids = set(q["id"] for q in splits["val"])
    train_ids = set(q["id"] for q in splits["train"])
    assert len(splits["val"]) == NUM_VAL
    assert not (val_ids & train_ids), "val and train overlap"

    for name, questions in splits.items():
        save_jsonl(questions, os.path.join(args.out_dir, name + ".jsonl"))
        # file for the official scorer
        with open(os.path.join(args.out_dir, name + "_scorer.json"), "w", encoding="utf-8") as f:
            json.dump(to_scorer_format(questions), f, ensure_ascii=False)
        n_docs = sum(len(q["docs"]) for q in questions)
        print(f"{name:12s} {len(questions):6d} questions, {n_docs / len(questions):.2f} docs/question")


if __name__ == "__main__":
    main()
