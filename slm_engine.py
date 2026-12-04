
"""
Healthcare SLM Assistant - Local Qwen Engine
Experimental use only. Clinician review is mandatory.
"""

import re
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "qwen2.5-0.5b-instruct"

_tokenizer = None
_model = None


def load_model():
    global _tokenizer, _model

    if _model is not None:
        return _tokenizer, _model

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Local model not found: {MODEL_PATH}")

    _tokenizer = AutoTokenizer.from_pretrained(
        str(MODEL_PATH), local_files_only=True
    )

    _model = AutoModelForCausalLM.from_pretrained(
        str(MODEL_PATH),
        local_files_only=True,
        torch_dtype=torch.float32
    )

    _model.eval()
    return _tokenizer, _model


def extract_numbers(text):
    return re.findall(
        r"\b\d+(?:\.\d+)?\s*(?:mg|mcg|g|kg|ml|l|units?|iu|%)?\b",
        text.lower()
    )


def simplify_instruction(text, language="English"):
    if not isinstance(text, str) or not text.strip():
        return {
            "status": "error",
            "message": "Please enter medical text.",
            "output": ""
        }

    original = text.strip()

    # Ambiguous abbreviations are never automatically expanded.
    ambiguous = re.findall(
        r"\b(?:OD|QD|U|IU|MS|HS)\b",
        original,
        flags=re.IGNORECASE
    )

    if ambiguous:
        return {
            "status": "review_required",
            "message": "Ambiguous medical abbreviation detected. Verify with a clinician.",
            "output": original
        }

    try:
        tokenizer, model = load_model()

        target_language = (
            "simple Hindi" if language.lower() == "hindi"
            else "simple English"
        )

        prompt = (
            "You are a cautious medical text simplification assistant. "
            "Rewrite the clinical instruction in " + target_language + ". "
            "Preserve every number, dose, unit, frequency, timing and route. "
            "Do not diagnose, prescribe, add facts or give advice. "
            "If uncertain, return the original text unchanged. "
            "Return only the rewritten text.\n\n"
            "Clinical text: " + original + "\n"
            "Rewritten text:"
        )

        inputs = tokenizer(prompt, return_tensors="pt")

        with torch.inference_mode():
            generated = model.generate(
                **inputs,
                max_new_tokens=120,
                do_sample=False,
                pad_token_id=tokenizer.eos_token_id
            )

        output = tokenizer.decode(
            generated[0][inputs["input_ids"].shape[1]:],
            skip_special_tokens=True
        ).strip()

        output = output.splitlines()[0].strip()

        if not output:
            output = original

        if extract_numbers(original) != extract_numbers(output):
            output = original
            reason = "Number or medical unit changed. Original retained."
            status = "rejected"
        else:
            reason = "Basic number-preservation check passed. Clinician review required."
            status = "review_required"

        return {
            "status": status,
            "message": reason,
            "output": output
        }

    except Exception as error:
        return {
            "status": "error",
            "message": f"Local model error: {error}",
            "output": original
        }
