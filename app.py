
"""
Healthcare SLM Assistant
Local Qwen2.5-0.5B clinical assistant.
Experimental only. Clinician review is mandatory.
"""

import io
import re
from pathlib import Path

from flask import Flask, request, jsonify, render_template
from pypdf import PdfReader
from PIL import Image, ImageOps, ImageEnhance
import pytesseract

from backend import simplify_medical_text
from slm_engine import simplify_instruction, load_model
import torch

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

LAST_REPORT_CONTEXT = ""

# Update this path if Tesseract is installed elsewhere.
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def analyze_text(text):
    global LAST_REPORT_CONTEXT

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please provide medical text.")

    text = text.strip()
    LAST_REPORT_CONTEXT = text[:3000]

    baseline = simplify_medical_text(text)

    # Ambiguous abbreviations must not be automatically expanded.
    if baseline["possible_meanings"]:
        return {
            "simple_english": text,
            "simple_hindi": text,
            "tests": [],
            "needs_review": True,
            "review_reasons": baseline["review_reasons"]
        }

    english_result = simplify_instruction(
        baseline["simple_english"], "English"
    )
    hindi_result = simplify_instruction(
        baseline["simple_english"], "Hindi"
    )

    reasons = []

    for result in (english_result, hindi_result):
        if result.get("status") != "review_required":
            reasons.append(result.get("message", "Model output needs verification."))

    return {
        "simple_english": english_result.get("output") or text,
        "simple_hindi": hindi_result.get("output") or text,
        "tests": [],
        "needs_review": True,
        "review_reasons": list(dict.fromkeys(
            reasons + baseline["review_reasons"]
        ))
    }


def generate_chat_reply(message, language="Automatic"):
    tokenizer, model = load_model()

    context = LAST_REPORT_CONTEXT or "No report has been uploaded yet."

    language_instruction = (
        "Reply in Hindi." if language.lower() == "hindi"
        else "Reply in simple English." if language.lower() == "english"
        else "Reply in the language used by the user."
    )

    prompt = (
        "You are a cautious healthcare information assistant. "
        "Explain general medical terms in simple language. "
        "Do not diagnose, prescribe medicines, recommend doses, "
        "or invent information. Encourage clinician verification. "
        + language_instruction + "\n\n"
        "Available report context:\n" + context + "\n\n"
        "User question: " + message + "\n"
        "Assistant:"
    )

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.inference_mode():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=180,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    reply = tokenizer.decode(
        output_ids[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    ).strip()

    return reply or "I could not generate a response. Please try again."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/explain", methods=["POST"])
@app.route("/analyze_text", methods=["POST"])
def explain():
    try:
        data = request.get_json(silent=True) or {}
        result = analyze_text(data.get("text", ""))
        return jsonify(result)
    except Exception as error:
        return jsonify({"error": str(error)}), 500


@app.route("/upload_pdf", methods=["POST"])
def upload_pdf():
    try:
        file = request.files.get("file") or request.files.get("pdf")

        if not file or not file.filename.lower().endswith(".pdf"):
            return jsonify({"error": "Please upload a PDF file."}), 400

        reader = PdfReader(io.BytesIO(file.read()))
        extracted_text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        ).strip()

        if not extracted_text:
            return jsonify({
                "error": "No selectable text found. Scanned PDFs are not supported by this route."
            }), 400

        return jsonify(analyze_text(extracted_text))

    except Exception as error:
        return jsonify({"error": f"PDF processing failed: {error}"}), 500


@app.route("/upload_image", methods=["POST"])
def upload_image():
    try:
        file = request.files.get("file") or request.files.get("image")

        if not file:
            return jsonify({"error": "Please select an image."}), 400

        image = Image.open(io.BytesIO(file.read()))
        image = ImageOps.exif_transpose(image).convert("RGB")

        image = image.resize(
            (image.width * 2, image.height * 2)
        )
        image = ImageOps.grayscale(image)
        image = ImageOps.autocontrast(image)
        image = ImageEnhance.Sharpness(image).enhance(2)

        extracted_text = pytesseract.image_to_string(
            image, config="--psm 6"
        ).strip()

        if not extracted_text:
            return jsonify({"error": "No readable text found in image."}), 400

        return jsonify(analyze_text(extracted_text))

    except Exception as error:
        return jsonify({"error": f"Image processing failed: {error}"}), 500


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        message = data.get("message", "").strip()
        language = data.get("language", "Automatic")

        if not message:
            return jsonify({"error": "Please enter a question."}), 400

        reply = generate_chat_reply(message, language)

        return jsonify({
            "reply": reply,
            "response": reply,
            "needs_review": True
        })

    except Exception as error:
        return jsonify({"error": f"Chat failed: {error}"}), 500


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({"error": "File is too large. Maximum size is 10 MB."}), 413


if __name__ == "__main__":
    print("Starting Healthcare SLM Assistant...")
    app.run(host="127.0.0.1", port=5000, debug=False)
