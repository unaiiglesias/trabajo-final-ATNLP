"""Print some statistics about the processed splits and plot document lengths.

For each split we report:
- number of questions and evidence documents per question
- length of the evidence documents (in words)
- % of questions whose evidence documents contain the answer (an upper bound
  for retrieval and for the oracle baseline)

Usage:
    python scripts/explore_data.py --splits test val_dev500
"""

import argparse
import json
import os
import statistics
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.data import load_jsonl, read_evidence
from src.evaluation import passage_has_answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--splits", nargs="+", default=["test", "val_dev500"])
    parser.add_argument("--data-dir", default="data/processed")
    parser.add_argument("--evidence-dir", default="data/raw/triviaqa-rc/evidence/wikipedia")
    parser.add_argument("--out-dir", default="results/data_stats")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    all_stats = {}
    doc_lengths_per_split = {}
    for split in args.splits:
        questions = load_jsonl(os.path.join(args.data_dir, split + ".jsonl"))
        docs_per_q = [len(q["docs"]) for q in questions]

        doc_lengths = {}
        answer_in_docs = 0
        for q in questions:
            found = False
            for doc in q["docs"]:
                text = read_evidence(doc, args.evidence_dir)
                doc_lengths[doc] = len(text.split())
                if not found and passage_has_answer(text, q["answer"]["NormalizedAliases"]):
                    found = True
            if found:
                answer_in_docs += 1

        lengths = list(doc_lengths.values())
        stats = {
            "questions": len(questions),
            "unique_docs": len(doc_lengths),
            "docs_per_question_mean": statistics.mean(docs_per_q),
            "docs_per_question_max": max(docs_per_q),
            "questions_without_docs": sum(1 for d in docs_per_q if d == 0),
            "doc_words_mean": statistics.mean(lengths),
            "doc_words_median": statistics.median(lengths),
            "doc_words_max": max(lengths),
            "answer_in_docs_pct": 100.0 * answer_in_docs / len(questions),
        }
        all_stats[split] = stats
        doc_lengths_per_split[split] = lengths
        print(f"== {split}")
        for key, value in stats.items():
            print(f"  {key:26s} {value:.2f}" if isinstance(value, float) else f"  {key:26s} {value}")

    with open(os.path.join(args.out_dir, "stats.json"), "w", encoding="utf-8") as f:
        json.dump(all_stats, f, indent=2)

    # histogram of document lengths
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6, 3.5))
    for split, lengths in doc_lengths_per_split.items():
        ax.hist(lengths, bins=50, alpha=0.6, label=split)
    ax.set_xlabel("evidence document length (words)")
    ax.set_ylabel("number of documents")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(args.out_dir, "doc_lengths.png"), dpi=150)
    print("Saved stats and plot to", args.out_dir)


if __name__ == "__main__":
    main()
