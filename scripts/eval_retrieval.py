"""Run a retriever over a split and compute Recall@k.

Three settings:
- per_question: for each question we only search the chunks of its own evidence documents
- pooled:       one index with the chunks of all evidence documents of the split
- full:         one index with the chunks of all the Wikipedia evidence documents of TriviaQA

The top passages of every question are saved, so the generator can reuse them later.

Usage:
    python scripts/eval_retrieval.py --split test --retriever bm25 --setting per_question
    python scripts/eval_retrieval.py --split val_dev500 test --retriever bm25 --setting full
"""

import argparse
import json
import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.chunking import ChunkCache
from src.data import list_evidence, load_jsonl, save_jsonl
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


def build_index(docs, chunks, retriever_name, matrix_file=None):
    """One index with all the passages of the documents."""
    passages = chunks.get_many(docs)
    print(f"Index: {len(docs)} documents, {len(passages)} passages", flush=True)
    retriever = make_retriever(retriever_name)
    dense = getattr(retriever, "dense", retriever)
    if matrix_file is not None and hasattr(dense, "encode_corpus"):
        dense.matrix_file = matrix_file
    retriever.index([p["text"] for p in passages])
    return retriever, passages


def search_all(questions, retriever, passages, top_n):
    results = []
    for q in questions:
        hits = retriever.search(q["question"], k=top_n)
        results.append([(passages[i], score) for i, score in hits])
    return results


def save_run(args, split, questions, results, elapsed):
    """Compute Recall@k of one split and save the metrics and the passages."""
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
    run_name = f"{split}__{args.setting}__{retriever_name}__c{args.chunk_size}"
    metrics = {
        "run": run_name,
        "split": split,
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
    save_jsonl(rows, os.path.join(args.passages_dir, run_name + ".jsonl"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", nargs="+", default=["test"], help="one or more splits")
    parser.add_argument("--retriever", default="bm25")
    parser.add_argument("--setting", default="per_question", choices=["per_question", "pooled", "full"])
    parser.add_argument("--chunk-size", type=int, default=100)
    parser.add_argument("--overlap", type=int, default=20)
    parser.add_argument("--top-n", type=int, default=50, help="number of passages saved per question")
    parser.add_argument("--max-docs", type=int, default=None, help="smaller full corpus, only for quick checks")
    parser.add_argument("--data-dir", default="data/processed")
    parser.add_argument("--evidence-dir", default="data/raw/triviaqa-rc/evidence/wikipedia")
    parser.add_argument("--out-dir", default="results/retrieval")
    parser.add_argument("--passages-dir", default="data/retrieval")
    args = parser.parse_args()

    chunks = ChunkCache(args.evidence_dir, args.chunk_size, args.overlap)

    if args.setting == "full":
        # the corpus does not depend on the split, so it is indexed only once
        start = time.time()
        docs = list_evidence(args.evidence_dir)[:args.max_docs]
        dense_name = args.retriever.split(":")[-1]
        matrix_file = os.path.join("data", "embeddings", f"full__{dense_name}__c{args.chunk_size}__{len(docs)}docs.npy")
        retriever, passages = build_index(docs, chunks, args.retriever, matrix_file)
        print(f"Index built in {time.time() - start:.0f} s", flush=True)

    for split in args.split:
        questions = load_jsonl(os.path.join(args.data_dir, split + ".jsonl"))
        start = time.time()
        if args.setting == "per_question":
            results = run_per_question(questions, chunks, args.retriever, args.top_n)
        elif args.setting == "pooled":
            split_docs = sorted(set(doc for q in questions for doc in q["docs"]))
            results = search_all(questions, *build_index(split_docs, chunks, args.retriever), args.top_n)
        else:
            # here "seconds" is only the search, without building the index
            results = search_all(questions, retriever, passages, args.top_n)
        save_run(args, split, questions, results, time.time() - start)


if __name__ == "__main__":
    main()
