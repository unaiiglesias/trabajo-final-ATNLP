#!/bin/bash
# QA experiments on a rented GPU (RunPod). Same models and settings as notebooks/colab_qa.ipynb
#
# A retriever can have a reranker, e.g. dense:bge-small+minilm
#
# Usage (from the project folder):
#   bash scripts/runpod.sh setup                    install the libraries and prepare the data
#   bash scripts/runpod.sh check                    quick check with 20 questions
#   bash scripts/runpod.sh retrieval                all retrievers and rerankers over the full corpus
#   bash scripts/runpod.sh val                      validation runs, to choose the retriever and k
#   bash scripts/runpod.sh val bm25+minilm          validation runs with other retrievers
#   bash scripts/runpod.sh test dense:bge-small 5   test runs with the chosen retriever and k
#   bash scripts/runpod.sh test "bm25 hybrid:bge-small+bge-m3" "1 5"
#   bash scripts/runpod.sh pack                     put the results in qa_results.tar.gz

set -e  # stop at the first error

MODELS="Qwen/Qwen3.5-2B Qwen/Qwen3.5-4B google/gemma-4-E2B-it"
BASE_RETRIEVERS="tfidf bm25 dense:bge-small hybrid:bge-small"
RERANKERS="minilm bge-m3"
# retrievers used in the validation QA runs
RETRIEVERS="bm25 dense:bge-small hybrid:bge-small hybrid:bge-small+minilm hybrid:bge-small+bge-m3"
SETTING="full"

VENV=/workspace/venv
export HF_HOME=/workspace/huggingface  # where the models are downloaded
export VLLM_USE_FLASHINFER_SAMPLER=0  # it does not compile on the pod, and greedy decoding does not need it

# name of a retrieval run, e.g. test__per_question__dense-bge-small__c100
run_name() {
    echo "$1__${SETTING}__${2//:/-}__c100"
}

# run the retriever (and the reranker, if it has one), unless its passages already exist
retrieve() {
    if [ -f "data/retrieval/$(run_name "$1" "$2").jsonl" ]; then
        return
    fi
    if [[ "$2" == *+* ]]; then
        retrieve "$1" "${2%+*}"
        python scripts/rerank.py --run "$(run_name "$1" "${2%+*}")" --reranker "${2##*+}"
    elif [ "$SETTING" = "full" ]; then
        # both splits at once, so the big index is built only one time
        python scripts/eval_retrieval.py --split val_dev500 test --setting full --retriever "$2"
    else
        python scripts/eval_retrieval.py --split "$1" --setting "$SETTING" --retriever "$2"
    fi
}

setup() {
    [ -d "$VENV" ] || python3 -m venv "$VENV"
    source "$VENV/bin/activate"
    # vLLM installs its own versions of torch and transformers
    pip install -q vllm==0.34.0 bm25s==0.3.17 PyStemmer==3.1.0 faiss-cpu==1.16.0 \
        sentence-transformers==6.3.0 scikit-learn
    python -c "import torch; assert torch.cuda.is_available(), 'no GPU'; print(torch.cuda.get_device_name())"

    # prepare_data.py writes this file last
    if [ ! -f data/processed/test_scorer.json ]; then
        mkdir -p data/raw
        wget -c -nv -O data/raw/triviaqa-rc.tar.gz https://nlp.cs.washington.edu/triviaqa/data/triviaqa-rc.tar.gz
        python scripts/extract_evidence.py
        python scripts/prepare_data.py
    fi
    echo "Setup finished"
}

check() {
    retrieve val_dev500 bm25
    python scripts/run_qa.py --backend vllm --model Qwen/Qwen3.5-0.8B --split val_dev500 --limit 20 \
        --mode closed_book oracle rag --retrieval "$(run_name val_dev500 bm25)" --k 3 --out-dir data/qa_check
}

retrieval() {
    for split in val_dev500 test; do
        for retriever in $BASE_RETRIEVERS; do
            retrieve "$split" "$retriever"
            for reranker in $RERANKERS; do
                retrieve "$split" "$retriever+$reranker"
            done
        done
    done
    echo "Retrieval finished"
}

val() {
    names=""
    for retriever in ${*:-$RETRIEVERS}; do
        retrieve val_dev500 "$retriever"
        names="$names $(run_name val_dev500 "$retriever")"
    done
    for model in $MODELS; do
        # if a model fails we continue with the next one
        python scripts/run_qa.py --backend vllm --model "$model" --split val_dev500 \
            --mode closed_book oracle rag --retrieval $names --k 1 3 5 10 || echo "FAILED: $model"
    done
    echo "Validation finished"
}

run_test() {
    if [ -z "$1" ] || [ -z "$2" ]; then
        echo "Usage: bash scripts/runpod.sh test <retriever> <k>"
        exit 1
    fi
    names=""
    for retriever in $1; do
        retrieve test "$retriever"
        names="$names $(run_name test "$retriever")"
    done
    for model in $MODELS; do
        python scripts/run_qa.py --backend vllm --model "$model" --split test \
            --mode closed_book oracle rag --retrieval $names --k $2 || echo "FAILED: $model"
    done
    echo "Test finished"
}

if [ "$1" != "setup" ] && [ -f "$VENV/bin/activate" ]; then
    source "$VENV/bin/activate"
fi

case "$1" in
    setup) setup ;;
    check) check ;;
    retrieval) retrieval ;;
    val)   shift; val "$@" ;;
    test)  run_test "$2" "$3" ;;
    pack)  tar -czf qa_results.tar.gz results/qa results/retrieval && echo "Created qa_results.tar.gz" ;;
    *)     echo "Usage: bash scripts/runpod.sh {setup|check|retrieval|val|test|pack}"; exit 1 ;;
esac
