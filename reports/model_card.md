\# Model Card: Healthcare SLM Assistant



\## Model Overview

An academic prototype for clinical abbreviation resolution and basic discharge-document simplification.



\## Intended Use

\- Expand supported clinical abbreviations.

\- Produce basic simplified English and Hindi text.

\- Assist clinicians with documentation review.



\## Not Intended Use

\- Medical diagnosis.

\- Treatment recommendations.

\- Medication dose calculations.

\- Independent patient-care decisions.



\## Architecture

The working offline demo uses Python rule-based processing.



Qwen2.5-0.5B-Instruct was experimentally tested but not accepted for clinical use because it changed medication schedules and numerical information in safety tests.



\## Evaluation

\- MeDAL test records: 1,000,000.

\- MeDAL exact-match baseline accuracy: 33.17%.

\- Indian abbreviation examples: 100.

\- Indian test agreement: 100/100.



The Indian test score measures agreement with curated labels, not clinical accuracy.



\## Limitations

\- Contextual abbreviation resolution is limited.

\- Hindi translation is incomplete.

\- Readability, factual consistency and omission metrics remain unevaluated.

\- Clinical validation has not been performed.



\## Safety

Every output must be reviewed by a qualified clinician before use. The prototype is not a medical device.



\## Privacy

The offline demonstration processes text locally and does not require an external API.

