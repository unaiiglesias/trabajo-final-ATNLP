"""Run a retriever over a split and compute Recall@k.

Two settings:
- per_question: for each question we only search the chunks of its own evidence documents
- pooled:       one index with the chunks of all evidence documents of the split

The top passages of every question are saved, so the generator can reuse them later.

Usage:
    python scripts/eval_retrieval.py --split test --retriever bm25 --setting per_question
"""

import argparse
import json
import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.chunking import ChunkCache
from src.data import load_jsonl, save_jsonl
from src.evaluation import passage_has_answer, recall_at_k
from src.retrievers import make_retriever

KS = (1, 5, 10, 20, 50)


def run_per_question(questions, chunks, retriever_name, top_n):
    # one retriever object for all questions (index() replaces the previous index),
    # so dense models are loaded only once
    retriever = make_retriever(retriever_name)
    dense = getattr(retriever, "dense", retriever)
    if hasattr(dense, "encode_passages"):
        # encode all passages of the split in big batches first (much faster on GPU)
        all_docs = sorted(set(doc for q in questions for doc in q["docs"]))
        dense.encode_passages([p["text"] for p in chunks.get_many(all_docs)])

    results = []
    for q in questions:
        passages = chunks.get_many(q["docs"])
        retriever.index([p["text"] for p in passages])
        hits = retriever.search(q["question"], k=top_n)
        results.append([(passages[i], score) for i, score in hits])
    return results


def run_pooled(questions, chunks, retriever_name, top_n):
    all_docs = sorted(set(doc for q in questions for doc in q["docs"]))
    passages = chunks.get_many(all_docs)
    print(f"Pooled index: {len(all_docs)} documents, {len(passages)} passages")
    retriever = make_retriever(retriever_name)
    retriever.index([p["text"] for p in passages])
    results = []
    for q in questions:
        hits = retriever.search(q["question"], k=top_n)
        results.append([(passages[i], score) for i, score in hits])
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", default="test")
    parser.add_argument("--retriever", default="bm25")
    parser.add_argument("--setting", default="per_question", choices=["per_question", "pooled"])
    parser.add_argument("--chunk-size", type=int, default=100)
    parser.add_argument("--overlap", type=int, default=20)
    parser.add_argument("--top-n", type=int, default=50, help="number of passages saved per question")
    parser.add_argument("--data-dir", default="data/processed")
    parser.add_argument("--evidence-dir", default="data/raw/triviaqa-rc/evidence/wikipedia")
    parser.add_argument("--out-dir", default="results/retrieval")
    args = parser.parse_args()

    questions = load_jsonl(os.path.join(args.data_dir, args.split + ".jsonl"))
    chunks = ChunkCache(args.evidence_dir, args.chunk_size, args.overlap)

    start = time.time()
    if args.setting == "per_question":
        results = run_per_question(questions, chunks, args.retriever, args.top_n)
    else:
        results = run_pooled(questions, chunks, args.retriever, args.top_n)
    elapsed = time.time() - start

    # mark which retrieved passages contain the answer
    rows = []
    hits_per_question = []
    for q, retrieved in zip(questions, results):
        aliases = q["answer"]["NormalizedAliases"]
        passages = []
        for passage, score in retrieved:
            passages.append({**passage, "score": score, "has_answer": passage_has_answer(passage["text"], aliases)})
        hits_per_question.append([p["has_answer"] for p in passages])
        rows.append({"id": q["id"], "question": q["question"], "passages": passages})

    recall = recall_at_k(hits_per_question, KS)
    retriever_name = args.retriever.replace(":", "-")  # ":" is not allowed in Windows file names
    run_name = f"{args.split}__{args.setting}__{retriever_name}__c{args.chunk_size}"
    metrics = {
        "run": run_name,
        "split": args.split,
        "setting": args.setting,
        "retriever": args.retriever,
        "chunk_size": args.chunk_size,
        "overlap": args.overlap,
        "questions": len(questions),
        "seconds": round(elapsed, 1),
        "recall": {f"R@{k}": round(100 * v, 2) for k, v in recall.items()},
    }
    print(json.dumps(metrics, indent=2))

    os.makedirs(args.out_dir, exist_ok=True)
    with open(os.path.join(args.out_dir, run_name + ".json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    # the passages are big, they go to data/ (not committed)
    save_jsonl(rows, os.path.join("data", "retrieval", run_name + ".jsonl"))


if __name__ == "__main__":
    main()
