"""LLM generator: prompt building, two backends (transformers and vLLM) and answer cleaning.

Both backends have the same method:

    generator.generate(list_of_messages)   # -> list of raw output strings
"""

SYSTEM_PROMPT = "You answer trivia questions. Reply with only the answer (a few words), no explanation."


def build_messages(question, passages=()):
    """Chat messages for one question. Without passages this is the closed-book prompt."""
    prompt = ""
    if passages:
        prompt += "Context:\n"
        for i, passage in enumerate(passages, start=1):
            prompt += f"[{i}] {passage}\n"
        prompt += "\n"
    prompt += f"Question: {question}\nAnswer:"
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]


def clean_answer(text):
    """Keep only the short answer from the raw model output."""
    # some models write an (empty) thinking block first
    text = text.split("</think>")[-1].strip()
    if not text:
        return ""
    answer = text.splitlines()[0].strip()
    if answer.lower().startswith("answer:"):
        answer = answer[len("answer:"):].strip()
    return answer.rstrip(".").strip("\"'*` ")


class HFGenerator:
    """Hugging Face transformers. We use it locally with small models."""

    def __init__(self, model_name, max_new_tokens=32, batch_size=4):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        # the new tokens go after the prompt, so shorter prompts are padded on the left
        self.tokenizer.padding_side = "left"
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        # float32 because fp16 is slow on our GTX 1660 and it does not support bf16
        self.model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32)
        self.model.to(self.device)
        self.model.eval()
        self.max_new_tokens = max_new_tokens
        self.batch_size = batch_size

    def generate(self, list_of_messages):
        import torch

        outputs = []
        for start in range(0, len(list_of_messages), self.batch_size):
            batch = list_of_messages[start:start + self.batch_size]
            prompts = [
                self.tokenizer.apply_chat_template(
                    m, tokenize=False, add_generation_prompt=True, enable_thinking=False)
                for m in batch
            ]
            # the chat template already adds the special tokens
            inputs = self.tokenizer(prompts, return_tensors="pt", padding=True, add_special_tokens=False)
            inputs = inputs.to(self.device)
            with torch.no_grad():
                out = self.model.generate(
                    **inputs, max_new_tokens=self.max_new_tokens, do_sample=False,
                    pad_token_id=self.tokenizer.pad_token_id)
            new_tokens = out[:, inputs["input_ids"].shape[1]:]
            outputs.extend(self.tokenizer.batch_decode(new_tokens, skip_special_tokens=True))
            print(f"{len(outputs)}/{len(list_of_messages)} answers generated")
        return outputs


class VLLMGenerator:
    """vLLM, much faster. We use it on Colab (it does not work on Windows)."""

    def __init__(self, model_name, max_new_tokens=32, max_model_len=8192):
        from vllm import LLM, SamplingParams

        # "half" = fp16, because the T4 of Colab does not support bf16
        # our models also accept images, but we only use text
        self.llm = LLM(model=model_name, dtype="half", max_model_len=max_model_len,
                       language_model_only=True)
        self.params = SamplingParams(temperature=0, max_tokens=max_new_tokens)

    def generate(self, list_of_messages):
        outputs = self.llm.chat(list_of_messages, self.params,
                                chat_template_kwargs={"enable_thinking": False})
        return [o.outputs[0].text for o in outputs]


def make_generator(backend, model_name):
    if backend == "hf":
        return HFGenerator(model_name)
    if backend == "vllm":
        return VLLMGenerator(model_name)
    raise ValueError(f"unknown backend: {backend}")
