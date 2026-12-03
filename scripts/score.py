"""Score a predictions file with the official TriviaQA scorer.

Usage:
    python scripts/score.py --dataset-file data/processed/test_scorer.json \
        --predictions results/qa/run.json --out results/qa/run_metrics.json
"""

import argparse
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "triviaqa_official"))
from evaluation.triviaqa_evaluation import evaluate_triviaqa  # noqa: E402
from utils.dataset_utils import get_key_to_ground_truth, read_triviaqa_data  # noqa: E402


def score(dataset_file, predictions):
    dataset = read_triviaqa_data(dataset_file)
    ground_truth = get_key_to_ground_truth(dataset)
    return evaluate_triviaqa(ground_truth, predictions, mute=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset-file", required=True)
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--out", default=None, help="optional path to save the metrics as json")
    args = parser.parse_args()

    with open(args.predictions, encoding="utf-8") as f:
        predictions = json.load(f)
    metrics = score(args.dataset_file, predictions)
    print(metrics)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(metrics, f, indent=2)


if __name__ == "__main__":
    main()
