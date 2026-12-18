"""Analyze the QA results: tables, plots and example questions.

Reads the files written by run_qa.py and eval_retrieval.py, and saves everything
in results/analysis/<split>/:
- qa_scores.md, qa_scores.csv   EM and F1 of every run
- retrieval_vs_qa.md            was the answer retrieved? was the model right?
- rag_vs_closed_book.md         questions where retrieval helps or hurts
- reranker.md                   Recall@k before and after the reranker
- examples.md                   example questions of each type
- em_vs_k.png, recall.png       plots

Usage:
    python scripts/analyze.py --split test
    python scripts/analyze.py --split val_dev500 --qa-dir data/qa_check --out-dir data/analysis_check
"""

import argparse
import csv
import glob
import json
import os
import random

import matplotlib
matplotlib.use("Agg")  # save the plots to files, without opening windows
import matplotlib.pyplot as plt

MODE_ORDER = ["closed_book", "rag", "oracle"]
# a color and a marker for each type of retriever, the same in all the plots
STYLES = {
    "tfidf": ("#4a3aa7", "D"),
    "bm25": ("#2a78d6", "o"),
    "dense": ("#eb6834", "s"),
    "hybrid": ("#1baf7a", "^"),
}
# the same, for the runs with a reranker
RERANKER_STYLES = {
    "minilm": ("#eda100", "v"),
    "bge-m3": ("#4a3aa7", "D"),
}
# our main system, chosen on val_dev500. We take the examples from it
MAIN_RETRIEVER = "full hybrid-bge-small+bge-m3"
MAIN_K = 10


# ---------- loading the results ----------

def load_qa_runs(qa_dir, split):
    """Load the metrics and the questions of all the runs of a split."""
    runs = []
    for path in glob.glob(os.path.join(qa_dir, "*__metrics.json")):
        with open(path, encoding="utf-8") as f:
            run = json.load(f)
        if run["split"] != split:
            continue
        run["model_name"] = run["model"].split("/")[-1]
        run["retriever"] = get_retriever(run)
        with open(path.replace("__metrics.json", "__questions.csv"), newline="", encoding="utf-8") as f:
            run["rows"] = {row["id"]: row for row in csv.DictReader(f)}
        for row in run["rows"].values():
            row["correct"] = row["em"] == "1"
            row["has_answer"] = row["context_has_answer"] == "1"
        runs.append(run)
    runs.sort(key=lambda r: (r["model_name"], MODE_ORDER.index(r["mode"]), r["retriever"], r["k"]))
    return runs


def get_retriever(run):
    # val_dev500__per_question__bm25__c100 -> "per_question bm25"
    if run["mode"] != "rag":
        return ""
    return " ".join(run["retrieval"].split("__")[1:3])


def get_label(run):
    if run["mode"] == "rag":
        return f"RAG {run['retriever']}, k={run['k']}"
    if run["mode"] == "oracle":
        return f"oracle, k={run['k']}"
    return "closed-book"


def find_closed_book(runs, rag_run):
    """Closed-book run of the same model on the same questions, or None."""
    for run in runs:
        if run["mode"] == "closed_book" and run["model"] == rag_run["model"] \
                and run["rows"].keys() == rag_run["rows"].keys():
            return run
    return None


# ---------- comparing runs question by question ----------

def group_by_retrieval(rag_run):
    """Split the questions by: is the answer in the passages? is the model right?"""
    groups = {"retrieved_right": [], "retrieved_wrong": [], "missing_right": [], "missing_wrong": []}
    for qid, row in rag_run["rows"].items():
        name = "retrieved" if row["has_answer"] else "missing"
        name += "_right" if row["correct"] else "_wrong"
        groups[name].append(qid)
    return groups


def group_by_effect(rag_run, closed_run):
    """Split the questions by the effect of retrieval, compared with closed-book."""
    groups = {"helps": [], "hurts": [], "both_right": [], "both_wrong": []}
    for qid, row in rag_run["rows"].items():
        rag, closed = row["correct"], closed_run["rows"][qid]["correct"]
        if rag and closed:
            groups["both_right"].append(qid)
        elif rag:
            groups["helps"].append(qid)
        elif closed:
            groups["hurts"].append(qid)
        else:
            groups["both_wrong"].append(qid)
    return groups


# ---------- tables ----------

def markdown_table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for row in rows:
        lines.append("| " + " | ".join(str(x) for x in row) + " |")
    return "\n".join(lines) + "\n"


def percent(part, total):
    return f"{100 * part / total:.1f}" if total > 0 else "-"


def save_text(out_dir, name, text):
    with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
        f.write(text)


def write_scores(runs, out_dir):
    header = ["model", "mode", "retriever", "k", "questions", "answer in passages (%)", "EM", "F1"]
    rows = []
    for run in runs:
        n = len(run["rows"])
        hits = sum(1 for row in run["rows"].values() if row["has_answer"])
        in_passages = percent(hits, n) if run["mode"] != "closed_book" else "-"
        rows.append([run["model_name"], run["mode"], run["retriever"] or "-", run["k"], n,
                     in_passages, run["exact_match"], run["f1"]])
    with open(os.path.join(out_dir, "qa_scores.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    table = markdown_table(header, rows)
    save_text(out_dir, "qa_scores.md", table)
    print(table)


def write_retrieval_vs_qa(rag_runs, out_dir):
    header = ["model", "run", "retrieved, right", "retrieved, wrong", "not retrieved, right",
              "not retrieved, wrong", "EM if retrieved", "EM if not retrieved"]
    rows = []
    for run in rag_runs:
        n = {name: len(ids) for name, ids in group_by_retrieval(run).items()}
        rows.append([run["model_name"], get_label(run), n["retrieved_right"], n["retrieved_wrong"],
                     n["missing_right"], n["missing_wrong"],
                     percent(n["retrieved_right"], n["retrieved_right"] + n["retrieved_wrong"]),
                     percent(n["missing_right"], n["missing_right"] + n["missing_wrong"])])
    text = "Number of questions. Retrieved: the passages contain the answer. Right: EM = 1.\n\n"
    save_text(out_dir, "retrieval_vs_qa.md", text + markdown_table(header, rows))


def write_rag_vs_closed_book(runs, rag_runs, out_dir):
    header = ["model", "run", "helps", "hurts", "no effect (both right)", "no effect (both wrong)"]
    rows = []
    for run in rag_runs:
        closed = find_closed_book(runs, run)
        if closed is None:
            print("No closed-book run to compare with", run["run"])
            continue
        n = {name: len(ids) for name, ids in group_by_effect(run, closed).items()}
        rows.append([run["model_name"], get_label(run), n["helps"], n["hurts"], n["both_right"], n["both_wrong"]])
    text = ("Number of questions. Helps: closed-book is wrong and RAG is right. "
            "Hurts: closed-book is right and RAG is wrong.\n\n")
    save_text(out_dir, "rag_vs_closed_book.md", text + markdown_table(header, rows))


def write_reranker(retrieval_dir, split, out_dir):
    """Recall@k of the retrieval runs that were reranked, before and after."""
    header, rows = None, []
    for file in sorted(glob.glob(os.path.join(retrieval_dir, f"{split}__*+*.json"))):
        with open(file, encoding="utf-8") as f:
            after = json.load(f)
        base_name = after["run"].replace("+" + after["retriever"].split("+")[1], "")
        with open(os.path.join(retrieval_dir, base_name + ".json"), encoding="utf-8") as f:
            before = json.load(f)
        header = ["setting", "retriever"] + list(after["recall"]) + ["reranking ms/question"]
        before_row = [before["setting"], before["retriever"]] + list(before["recall"].values()) + ["-"]
        if before_row not in rows:
            rows.append(before_row)
        rows.append([after["setting"], after["retriever"]] + list(after["recall"].values())
                    + [after["rerank_ms_per_question"]])
    if rows:
        save_text(out_dir, "reranker.md", markdown_table(header, rows))


# ---------- examples ----------

def write_examples(runs, rag_runs, out_dir, n_examples):
    """Random examples of each type, for the main system with each model (or the best RAG run, if missing)."""
    rng = random.Random(0)  # fixed seed, so we always get the same examples
    text = "# Examples\n\nWe use our main system with each model.\n"
    for model in sorted({run["model_name"] for run in rag_runs}):
        model_runs = [r for r in rag_runs if r["model_name"] == model]
        main_runs = [r for r in model_runs if r["retriever"] == MAIN_RETRIEVER and r["k"] == MAIN_K]
        best = max(main_runs or model_runs, key=lambda r: r["exact_match"])
        closed = find_closed_book(runs, best)
        by_retrieval = group_by_retrieval(best)
        sections = [("Answer retrieved but the model is wrong", by_retrieval["retrieved_wrong"]),
                    ("Answer not retrieved but the model is right", by_retrieval["missing_right"])]
        if closed is not None:
            by_effect = group_by_effect(best, closed)
            sections += [("Retrieval helps", by_effect["helps"]), ("Retrieval hurts", by_effect["hurts"])]

        text += f"\n## {model} ({get_label(best)})\n"
        for title, ids in sections:
            text += f"\n### {title} ({len(ids)} questions)\n\n"
            for qid in rng.sample(ids, min(n_examples, len(ids))):
                row = best["rows"][qid]
                text += f"- **{row['question']}** ({qid})\n"
                text += f"  - gold: {row['gold']}\n"
                text += f"  - RAG: {row['prediction']} (F1 = {float(row['f1']):.2f})\n"
                if closed is not None:
                    text += f"  - closed-book: {closed['rows'][qid]['prediction']}\n"
    save_text(out_dir, "examples.md", text)


# ---------- plots ----------

def get_line_style(retriever):
    """Plot style of a retriever such as "bm25", "dense-bge-small" or "bm25+minilm" (with a reranker)."""
    color, marker = STYLES[retriever.split("+")[0].split("-")[0]]
    style = {"color": color, "marker": marker, "linestyle": "-", "linewidth": 2, "markersize": 7}
    if "qwen3" in retriever:  # same color as the other embedding model, but dashed and hollow
        style["linestyle"] = "--"
        style["markerfacecolor"] = "white"
    if "+" in retriever:
        style["color"], style["marker"] = RERANKER_STYLES[retriever.split("+")[1]]
    return style


def clean_axes(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)


def plot_em_vs_k(runs, path):
    """One panel per model: EM as we put more passages in the prompt."""
    ks = sorted({run["k"] for run in runs if run["mode"] == "rag"})
    if len(ks) < 2:
        print("Only one value of k: skipping the EM vs k plot")
        return
    models = sorted({run["model_name"] for run in runs})
    fig, axes = plt.subplots(1, len(models), figsize=(4.5 * len(models), 4.2), sharey=True, squeeze=False)
    for ax, model in zip(axes[0], models):
        model_runs = [r for r in runs if r["model_name"] == model]
        # only the full corpus is plotted (if there are runs), so there is one line per retriever
        rag = [r for r in model_runs if r["mode"] == "rag"]
        setting = "full" if any(r["retriever"].startswith("full ") for r in rag) else "per_question"
        rag = [r for r in rag if r["retriever"].startswith(setting + " ")]
        for name in sorted({r["retriever"] for r in rag}):
            line = [r for r in rag if r["retriever"] == name]
            short = name.split()[1]
            ax.plot([r["k"] for r in line], [r["exact_match"] for r in line],
                    label="RAG " + short, **get_line_style(short))
        oracle = [r for r in model_runs if r["mode"] == "oracle"]
        ax.plot([r["k"] for r in oracle], [r["exact_match"] for r in oracle],
                color="#333333", linestyle="--", linewidth=2, label="oracle")
        for r in model_runs:
            if r["mode"] == "closed_book":
                ax.axhline(r["exact_match"], color="#888888", linestyle=":", linewidth=2, label="closed-book")
        ax.set_title(model)
        ax.set_xlabel("passages in the prompt (k)")
        ax.set_xticks(ks)
        ax.set_ylim(0, 100)
        clean_axes(ax)
    axes[0][0].set_ylabel("Exact Match (%)")
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside lower center", ncols=4, frameon=False)
    fig.set_layout_engine("constrained")
    fig.savefig(path, dpi=200)
    plt.close(fig)


def plot_recall(retrieval_dir, split, path):
    """One panel per corpus setting: Recall@k of every retriever (100-word chunks)."""
    results = []
    for file in sorted(glob.glob(os.path.join(retrieval_dir, f"{split}__*__c100.json"))):
        with open(file, encoding="utf-8") as f:
            result = json.load(f)
        if "+" not in result["retriever"]:  # the runs with a reranker have their own table
            results.append(result)
    if not results:
        print("No retrieval results for", split)
        return
    settings = sorted({r["setting"] for r in results})
    fig, axes = plt.subplots(1, len(settings), figsize=(5 * len(settings), 4.2), sharey=True, squeeze=False)
    handles = {}
    for ax, setting in zip(axes[0], settings):
        for r in results:
            if r["setting"] != setting:
                continue
            name = r["retriever"].replace(":", "-")
            # the k values are placed at the same distance, if not the small ones overlap
            line, = ax.plot(list(r["recall"]), list(r["recall"].values()), **get_line_style(name))
            handles[name] = line
        ax.set_title(setting.replace("_", "-") + " corpus")
        clean_axes(ax)
    axes[0][0].set_ylabel("questions with the answer in the top k (%)")
    fig.legend(handles.values(), handles.keys(), loc="outside lower center", ncols=3, frameon=False,
               handlelength=3.5)
    fig.set_layout_engine("constrained")
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", default="test")
    parser.add_argument("--qa-dir", default="results/qa")
    parser.add_argument("--retrieval-dir", default="results/retrieval")
    parser.add_argument("--out-dir", default="results/analysis")
    parser.add_argument("--examples", type=int, default=5, help="examples of each type")
    args = parser.parse_args()

    out_dir = os.path.join(args.out_dir, args.split)
    os.makedirs(out_dir, exist_ok=True)
    plot_recall(args.retrieval_dir, args.split, os.path.join(out_dir, "recall.png"))
    write_reranker(args.retrieval_dir, args.split, out_dir)

    runs = load_qa_runs(args.qa_dir, args.split)
    if not runs:
        print(f"No QA results for {args.split} in {args.qa_dir}")
        return
    rag_runs = [run for run in runs if run["mode"] == "rag"]
    write_scores(runs, out_dir)
    write_retrieval_vs_qa(rag_runs, out_dir)
    write_rag_vs_closed_book(runs, rag_runs, out_dir)
    write_examples(runs, rag_runs, out_dir, args.examples)
    plot_em_vs_k(runs, os.path.join(out_dir, "em_vs_k.png"))
    print("Saved in", out_dir)


if __name__ == "__main__":
    main()
