"""Collect all results/retrieval/*.json files into one markdown table and one CSV.

Usage:
    python scripts/summarize_retrieval.py
"""

import csv
import glob
import json
import os

RESULTS_DIR = "results/retrieval"
KS = ["R@1", "R@5", "R@10", "R@20", "R@50"]


def main():
    runs = []
    for path in glob.glob(os.path.join(RESULTS_DIR, "*.json")):
        with open(path, encoding="utf-8") as f:
            runs.append(json.load(f))
    runs.sort(key=lambda r: (r["split"], r["setting"], r["chunk_size"], r["retriever"]))

    header = ["split", "setting", "chunk", "retriever"] + KS + ["seconds"]
    rows = []
    for r in runs:
        rows.append([r["split"], r["setting"], r["chunk_size"], r["retriever"]]
                    + [r["recall"][k] for k in KS] + [r["seconds"]])

    with open(os.path.join(RESULTS_DIR, "summary.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for row in rows:
        lines.append("| " + " | ".join(str(x) for x in row) + " |")
    table = "\n".join(lines)
    with open(os.path.join(RESULTS_DIR, "summary.md"), "w", encoding="utf-8") as f:
        f.write(table + "\n")
    print(table)


if __name__ == "__main__":
    main()
