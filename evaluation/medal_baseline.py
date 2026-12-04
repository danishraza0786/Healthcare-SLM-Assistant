import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

def extract(row):
    words = row["TEXT"].split()
    try:
        pos = int(row["LOCATION"])
        token = words[pos].strip(".,;:()[]{}").upper()
        label = row["LABEL"].strip().lower()
        return token, label
    except (ValueError, IndexError, KeyError):
        return None, None

counts = defaultdict(Counter)
train_total = 0
train_invalid = 0

print("Reading MeDAL training data...")
with open("data/medal_train.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        train_total += 1
        token, label = extract(row)
        if token and label:
            counts[token][label] += 1
        else:
            train_invalid += 1

lookup = {token: labels.most_common(1)[0][0] for token, labels in counts.items()}
print("Training records:", train_total)
print("Unique abbreviations:", len(lookup))
print("Evaluating test data...")

total = 0
correct = 0
covered = 0
invalid = 0

with open("data/medal_test.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        total += 1
        token, expected = extract(row)
        if not token:
            invalid += 1
            continue
        prediction = lookup.get(token)
        if prediction is not None:
            covered += 1
            if prediction == expected:
                correct += 1

accuracy = (correct / total * 100) if total else 0
coverage = (covered / total * 100) if total else 0

result = {
    "baseline": "Training majority-label lookup",
    "training_records": train_total,
    "training_invalid": train_invalid,
    "unique_abbreviations": len(lookup),
    "test_records": total,
    "test_invalid": invalid,
    "covered": covered,
    "correct": correct,
    "exact_match_accuracy_percent": round(accuracy, 2),
    "coverage_percent": round(coverage, 2)
}

Path("evaluation/medal_baseline_results.json").write_text(
    json.dumps(result, indent=4), encoding="utf-8"
)

print(json.dumps(result, indent=4))
print("Saved: evaluation/medal_baseline_results.json")
