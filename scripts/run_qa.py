r"""Answer the questions of a split with an LLM and score the answers.

Three modes, all with the same prompt format:
- closed_book: only the question
- rag:         question + top-k passages of a retrieval run (saved by eval_retrieval.py)
- oracle:      question + up to k passages of its own documents that contain the answer

Several modes, retrieval runs and values of k can be given, so the model is loaded only once.
Conditions that already have results are skipped.

Usage:
    python scripts/run_qa.py --mode closed_book --model Qwen/Qwen3.5-0.8B --limit 20
    python scripts/run_qa.py --mode closed_book oracle rag --k 1 5 --model Qwen/Qwen3.5-0.8B \
        --retrieval test__per_question__bm25__c100
"""

import argparse
import csv
import json
import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.chunking import ChunkCache
from src.data import load_jsonl
from src.evaluation import passage_has_answer
from src.generator import build_messages, clean_answer, make_generator
from src.retrievers import BM25Retriever

# src.evaluation already added the official scorer to the path
from evaluation.triviaqa_evaluation import evaluate_triviaqa


def rag_contexts(questions, retrieval_run, k):
    rows = load_jsonl(os.path.join("data", "retrieval", retrieval_run + ".jsonl"))
    passages_by_id = {row["id"]: row["passages"] for row in rows}
    return [[p["text"] for p in passages_by_id[q["id"]][:k]] for q in questions]


def oracle_contexts(questions, evidence_dir, k):
    """Passages that contain the answer, best BM25 score first.
    The list is empty if no passage of the question contains the answer."""
    chunks = ChunkCache(evidence_dir)
    contexts = []
    for q in questions:
        aliases = q["answer"]["NormalizedAliases"]
        gold = []
        texts = [p["text"] for p in chunks.get_many(q["docs"])]
        if texts:
            retriever = BM25Retriever()
            retriever.index(texts)
            for i, _ in retriever.search(q["question"], k=len(texts)):
                if passage_has_answer(texts[i], aliases):
                    gold.append(texts[i])
                if len(gold) == k:
                    break
        contexts.append(gold)
    n_empty = sum(1 for c in contexts if not c)
    print(f"Oracle: {n_empty} questions have no passage with the answer")
    return contexts


def get_run_name(args, mode, retrieval, k):
    # e.g. test__Qwen3.5-0.8B__rag__per_question__bm25__c100__k5
    parts = [args.split, args.model.split("/")[-1], mode]
    if mode == "rag":
        parts.append(retrieval[len(args.split) + 2:])
    if mode != "closed_book":
        parts.append(f"k{k}")
    if args.limit is not None:
        parts.append(f"first{args.limit}")
    return "__".join(parts)


def list_conditions(args):
    """All the (mode, retrieval run, k) combinations to run."""
    conditions = []
    for mode in args.mode:
        if mode == "closed_book":
            conditions.append((mode, None, 0))
        elif mode == "oracle":
            conditions += [(mode, None, k) for k in args.k]
        else:
            conditions += [(mode, retrieval, k) for retrieval in args.retrieval for k in args.k]
    return conditions


def run_condition(args, generator, questions, mode, retrieval, k):
    if mode == "closed_book":
        contexts = [[] for _ in questions]
    elif mode == "rag":
        contexts = rag_contexts(questions, retrieval, k)
    else:
        contexts = oracle_contexts(questions, args.evidence_dir, k)

    start = time.time()
    raw_outputs = generator.generate([build_messages(q["question"], c) for q, c in zip(questions, contexts)])
    seconds = time.time() - start

    predictions = {q["id"]: clean_answer(raw) for q, raw in zip(questions, raw_outputs)}
    ground_truth = {q["id"]: q["answer"] for q in questions}
    metrics = evaluate_triviaqa(ground_truth, predictions, mute=True)

    run_name = get_run_name(args, mode, retrieval, k)
    summary = {
        "run": run_name,
        "split": args.split,
        "model": args.model,
        "backend": args.backend,
        "mode": mode,
        "retrieval": retrieval,
        "k": k,
        "questions": len(questions),
        "no_context": sum(1 for c in contexts if not c),
        "seconds": round(seconds, 1),
        "exact_match": round(metrics["exact_match"], 2),
        "f1": round(metrics["f1"], 2),
    }
    print(json.dumps(summary, indent=2))

    out_path = os.path.join(args.out_dir, run_name)
    # predictions in the format of the official scorer
    with open(out_path + "__predictions.json", "w", encoding="utf-8") as f:
        json.dump(predictions, f, indent=1, ensure_ascii=False)
    # one row per question, for the analysis
    with open(out_path + "__questions.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "question", "gold", "prediction", "raw_output", "em", "f1", "context_has_answer"])
        for q, context, raw in zip(questions, contexts, raw_outputs):
            qid = q["id"]
            m = evaluate_triviaqa({qid: q["answer"]}, predictions, qid_list=[qid], mute=True)
            hit = any(passage_has_answer(p, q["answer"]["NormalizedAliases"]) for p in context)
            writer.writerow([qid, q["question"], q["answer"]["Value"], predictions[qid], raw,
                             int(m["exact_match"] == 100), round(m["f1"] / 100, 4), int(hit)])
    # the metrics go last: if this file exists, the condition is finished
    with open(out_path + "__metrics.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, nargs="+", choices=["closed_book", "rag", "oracle"])
    parser.add_argument("--model", required=True, help="Hugging Face model id")
    parser.add_argument("--backend", default="hf", choices=["hf", "vllm"])
    parser.add_argument("--split", default="test")
    parser.add_argument("--retrieval", nargs="+", default=[], help="names of the retrieval runs (rag mode)")
    parser.add_argument("--k", type=int, nargs="+", default=[5], help="number of passages in the prompt")
    parser.add_argument("--limit", type=int, default=None, help="only use the first N questions")
    parser.add_argument("--data-dir", default="data/processed")
    parser.add_argument("--evidence-dir", default="data/raw/triviaqa-rc/evidence/wikipedia")
    parser.add_argument("--out-dir", default="results/qa")
    args = parser.parse_args()
    if "rag" in args.mode and not args.retrieval:
        parser.error("rag mode needs --retrieval")
    for retrieval in args.retrieval:
        if not retrieval.startswith(args.split + "__"):
            parser.error(f"{retrieval} is from another split")

    os.makedirs(args.out_dir, exist_ok=True)
    pending = []
    for condition in list_conditions(args):
        run_name = get_run_name(args, *condition)
        if os.path.exists(os.path.join(args.out_dir, run_name + "__metrics.json")):
            print("Already done:", run_name)
        else:
            pending.append(condition)
    if not pending:
        return

    questions = load_jsonl(os.path.join(args.data_dir, args.split + ".jsonl"))
    questions = questions[:args.limit]
    generator = make_generator(args.backend, args.model)
    for mode, retrieval, k in pending:
        run_condition(args, generator, questions, mode, retrieval, k)


if __name__ == "__main__":
    main()
