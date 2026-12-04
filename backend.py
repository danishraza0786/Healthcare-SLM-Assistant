
"""
Healthcare SLM Assistant - Rule-Based Baseline
Experimental only. Clinician verification is mandatory.
"""

import re

ABBREVIATIONS = {
    "BD": "twice daily",
    "BID": "twice daily",
    "TDS": "three times daily",
    "TID": "three times daily",
    "QID": "four times daily",
    "SOS": "if needed",
    "PRN": "as needed",
    "PO": "by mouth",
    "AC": "before meals",
    "PC": "after meals"
}

AMBIGUOUS_ABBREVIATIONS = {
    "OD": ["Once daily", "Right eye"],
    "QD": ["Once daily"],
    "U": ["Unit"],
    "IU": ["International Unit"],
    "MS": ["Multiple possible meanings"],
    "HS": ["At bedtime or other meanings; verify context"]
}

HINDI_TRANSLATIONS = {
    "twice daily": "दिन में दो बार",
    "three times daily": "दिन में तीन बार",
    "four times daily": "दिन में चार बार",
    "if needed": "जरूरत पड़ने पर",
    "as needed": "जरूरत के अनुसार",
    "by mouth": "मुंह से",
    "before meals": "खाना खाने से पहले",
    "after meals": "खाना खाने के बाद"
}

MEDICAL_KEYWORDS = {
    "medicine", "medication", "tablet", "capsule",
    "prescription", "patient", "doctor", "nurse",
    "hospital", "medical", "treatment", "dose",
    "clinical", "pharmacy", "drug", "take",
    "eye", "drops", "ointment", "injection",
    "medication", "diagnosis", "mg", "ml"
}

NON_MEDICAL_KEYWORDS = {
    "music", "musical", "school", "computer",
    "poster", "lesson", "classroom", "document",
    "programming", "software", "keyboard",
    "assignment", "homework"
}


def contains_keyword(text, keywords):
    words = set(re.findall(r"\b[a-z]+\b", text.lower()))
    return bool(words.intersection(keywords))


def simplify_medical_text(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Please provide non-empty medical text.")

    original = text.strip()

    is_medical = contains_keyword(original, MEDICAL_KEYWORDS)
    is_non_medical = contains_keyword(original, NON_MEDICAL_KEYWORDS)

    # Do not interpret abbreviations in clearly non-medical text.
    if is_non_medical or not is_medical:
        return {
            "original_text": original,
            "simple_english": original,
            "simple_hindi": original,
            "needs_review": False,
            "review_reasons": [],
            "possible_meanings": {}
        }

    review_reasons = []
    possible_meanings = {}

    words = re.findall(r"\b[A-Za-z]+\b", original)

    for word in words:
        key = word.upper()

        if key in AMBIGUOUS_ABBREVIATIONS and key not in possible_meanings:
            possible_meanings[key] = AMBIGUOUS_ABBREVIATIONS[key]
            review_reasons.append(
                f"Ambiguous abbreviation requires verification: {key}"
            )

    # Retain original text if an ambiguous medical abbreviation is found.
    if possible_meanings:
        english = original
    else:
        def replace(match):
            word = match.group(1)
            punctuation = match.group(2)
            expansion = ABBREVIATIONS.get(word.upper(), word)
            return expansion + punctuation

        english = re.sub(
            r"\b([A-Za-z]+)([.,;:!?]*)",
            replace,
            original
        )

    hindi = english

    for phrase in sorted(HINDI_TRANSLATIONS, key=len, reverse=True):
        hindi = re.sub(
            re.escape(phrase),
            HINDI_TRANSLATIONS[phrase],
            hindi,
            flags=re.IGNORECASE
        )

    return {
        "original_text": original,
        "simple_english": english,
        "simple_hindi": hindi,
        "needs_review": bool(review_reasons),
        "review_reasons": review_reasons,
        "possible_meanings": possible_meanings
    }


# Compatibility with existing project imports.
def resolve_abbreviations(text):
    result = simplify_medical_text(text)
    return (
        result["simple_english"],
        result["needs_review"],
        result["review_reasons"],
        result["possible_meanings"]
    )
