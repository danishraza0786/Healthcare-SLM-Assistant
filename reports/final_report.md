\# Healthcare SLM Assistant

\## Project Evaluation Report



\### 1. Introduction

The project develops an offline clinical documentation assistant that expands clinical abbreviations and simplifies clinician-authored medical text into English and Hindi.



The system is an academic prototype. It does not diagnose diseases or recommend treatments.



\### 2. Dataset

\- MeDAL training dataset: 3,000,000 records.

\- MeDAL test dataset: 1,000,000 records.

\- Indian abbreviation test dataset: 100 manually curated examples.

\- Download date: 4 December 2026.

\- No real patient data was used.



\### 3. Task 1: Abbreviation Resolution



MeDAL baseline:

\- Method: Training majority-label lookup.

\- Training records: 3,000,000.

\- Test records: 1,000,000.

\- Exact-match accuracy: 33.17%.

\- Coverage: 100%.



Indian clinical test:

\- Test examples: 100.

\- Passed: 100.

\- Failed: 0.



The Indian result represents agreement with hand-curated expected outputs, not proven clinical accuracy.



\### 4. Task 2: Discharge Instruction Simplification



The prototype generates simple English and basic Hindi text using rule-based processing.



A complete validated evaluation of readability, factual consistency and omission rate has not yet been completed. These metrics must not be assumed to be 100%.



Hindi translation is limited and needs further review.



\### 5. Model Experiments



Qwen2.5-0.5B-Instruct was tested experimentally.



The model changed medication schedules and numerical information in some test examples. Therefore, it was not accepted for clinical use.



The working offline demonstration currently uses deterministic rule-based processing.



\### 6. Offline Demonstration



Run the application using:



python demo.py



The demonstration:

\- Accepts clinician-authored text.

\- Expands supported abbreviations.

\- Produces simple English and basic Hindi.

\- Flags certain ambiguous abbreviations.

\- Displays a clinician verification warning.



The rule-based demo does not require an external API.



\### 7. Safety and Limitations



\- No diagnosis or treatment recommendations.

\- No medication dose calculations.

\- Ambiguous abbreviations require manual review.

\- All outputs require clinician verification.

\- Hindi translation is incomplete.

\- The prototype is not a medical device.



\### 8. Conclusion



The project demonstrates an offline rule-based approach to clinical abbreviation resolution and basic documentation simplification.



MeDAL evaluation achieved 33.17% exact-match accuracy, while the Indian test achieved 100/100 agreement with its curated labels.



Further work is required to improve contextual accuracy, evaluate discharge instruction simplification, and validate clinical safety.



\### 9. AI Assistance Disclosure



AI coding assistance was used during development and debugging. Dataset evaluation and model limitations are reported based on the experiments performed.

