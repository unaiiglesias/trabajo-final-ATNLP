"""Rerank the top passages of a retrieval run with a cross-encoder and compute Recall@k again.

The result is saved as a new retrieval run (e.g. test__per_question__bm25+minilm__c100),
so run_qa.py can use it like any other run.

Usage:
    python scripts/rerank.py --run test__per_question__bm25__c100 --reranker minilm
"""

import argparse
import json
import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.data import load_jsonl, save_jsonl
from src.evaluation import recall_at_k
from src.reranker import RERANKER_MODELS, Reranker, sort_passages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True, help="name of the retrieval run")
    parser.add_argument("--reranker", required=True, choices=list(RERANKER_MODELS))
    parser.add_argument("--results-dir", default="results/retrieval")
    parser.add_argument("--passages-dir", default="data/retrieval")
    args = parser.parse_args()

    with open(os.path.join(args.results_dir, args.run + ".json"), encoding="utf-8") as f:
        metrics = json.load(f)
    rows = load_jsonl(os.path.join(args.passages_dir, args.run + ".jsonl"))

    reranker = Reranker(args.reranker)
    # the first call is slower (the GPU has to warm up), so we do not count its time
    reranker.score(rows[0]["question"], [p["text"] for p in rows[0]["passages"]])

    start = time.time()
    for row in rows:
        scores = reranker.score(row["question"], [p["text"] for p in row["passages"]])
        row["passages"] = sort_passages(row["passages"], scores)
    elapsed = time.time() - start

    # the passages are the same in another order, so "has_answer" is still valid
    hits_per_question = [[p["has_answer"] for p in row["passages"]] for row in rows]
    ks = [int(name[2:]) for name in metrics["recall"]]  # "R@5" -> 5
    recall = recall_at_k(hits_per_question, ks)

    # same metrics file as the original run, with the new numbers
    parts = args.run.split("__")  # split, setting, retriever, chunk size
    parts[2] += "+" + args.reranker
    run_name = "__".join(parts)
    metrics["run"] = run_name
    metrics["retriever"] += "+" + args.reranker
    metrics["seconds"] = round(elapsed, 1)  # only the reranking
    metrics["rerank_ms_per_question"] = round(1000 * elapsed / len(rows), 1)
    metrics["recall"] = {f"R@{k}": round(100 * v, 2) for k, v in recall.items()}
    print(json.dumps(metrics, indent=2))

    with open(os.path.join(args.results_dir, run_name + ".json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    save_jsonl(rows, os.path.join(args.passages_dir, run_name + ".jsonl"))


if __name__ == "__main__":
    main()
