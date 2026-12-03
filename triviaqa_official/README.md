# Official TriviaQA scorer

Unmodified copy of the evaluation code from https://github.com/mandarjoshi90/triviaqa
(`evaluation/triviaqa_evaluation.py`, `utils/dataset_utils.py`, `utils/utils.py`), Apache-2.0 license (see LICENSE).

Run it from this folder:

    python -m evaluation.triviaqa_evaluation --dataset_file <qa json> --prediction_file <predictions json>

For the Wikipedia domain the predictions file is `{QuestionId: answer}`.
