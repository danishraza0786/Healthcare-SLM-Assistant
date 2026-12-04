
"""
Healthcare SLM Assistant
Indian Medical Abbreviation Rule-Based Baseline Evaluation.
This does NOT measure Qwen model accuracy.
"""

import json
from pathlib import Path
from backend import simplify_medical_text

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "indian_abbreviation_test_100.json"
RESULT_FILE = BASE_DIR / "evaluation" / "indian_abbreviation_results.json"


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    with DATA_FILE.open("r", encoding="utf-8") as file:
        test_cases = json.load(file)

    results = []
    passed = 0
    failed = 0

    print("\n========== INDIAN ABBREVIATION EVALUATION ==========\n")

    for test in test_cases:
        result = simplify_medical_text(test["input"])

        expected = test["expected_english"]
        expected_review = test["needs_review"]

        actual = result["simple_english"]
        actual_review = result["needs_review"]

        english_pass = actual.strip() == expected.strip()
        review_pass = actual_review == expected_review

        status = "PASS" if english_pass and review_pass else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(f"Test {test['id']}: {status}")

        results.append({
            "id": test["id"],
            "input": test["input"],
            "expected_english": expected,
            "actual_english": actual,
            "expected_review": expected_review,
            "actual_review": actual_review,
            "english_exact_match": english_pass,
            "review_flag_match": review_pass,
            "status": status
        })

    total = len(test_cases)
    pass_rate = (passed / total * 100) if total else 0

    RESULT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULT_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print("\n========== FINAL RESULT ==========")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print(f"Pass rate: {pass_rate:.2f}%")
    print("Results saved:", RESULT_FILE)
    print("\nNote: This is rule-based baseline evaluation, not Qwen SLM evaluation.")


if __name__ == "__main__":
    main()
