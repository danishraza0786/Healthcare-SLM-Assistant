# Healthcare SLM Assistant

## Project Overview
An offline clinical documentation assistant designed to simplify clinician-authored medical text into simple English and Hindi.

The system focuses on clinical abbreviation resolution and documentation simplification. It does not provide diagnosis or treatment recommendations.

## Key Features
- Clinical abbreviation resolution using rule-based processing.
- Simple English output.
- Basic Hindi translation.
- Ambiguous abbreviation detection.
- Clinician review warning.
- Offline command-line demonstration.

## Technologies
- Python 3.12
- Flask
- Python Regular Expressions
- Hugging Face Transformers
- PyTorch (experimental model testing)

## Datasets
- MeDAL: 3,000,000 training records and 1,000,000 test records.
- Indian clinical abbreviation test set: 100 manually curated examples.

## Evaluation Results

### MeDAL
- Baseline: Training majority-label lookup.
- Training records: 3,000,000.
- Test records: 1,000,000.
- Exact-match accuracy: 33.17%.
- Coverage: 100%.

### Indian Abbreviation Test
- Test examples: 100.
- Passed: 100.
- Failed: 0.

Note: The 100/100 result measures agreement with the current hand-curated expected outputs. It does not establish clinical accuracy.

## Model Safety
The local Qwen2.5-0.5B-Instruct model was experimentally tested. It produced unsafe changes to medication schedules and numerical information in some examples. Therefore, it is not enabled for clinical use.

## Run the Offline Demo

1. Create and activate a Python virtual environment.
2. Install the required dependencies.
3. Run:

```bash
python demo.py