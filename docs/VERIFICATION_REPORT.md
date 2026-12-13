# Verification report — Dec 12, 2026

## Automated results executed in the preparation environment

- Command: `PYTHONPATH=. python -m pytest -q`
- Result: **31 passed** in approximately 3 seconds.
- Command: `python -m compileall -q .`
- Result: completed, no syntax errors reported.
- Core deterministic reference CSV: **228 rows**, 4 original columns (3 numeric, 1 text).
- Default selected features: `Feature 1`, `Feature 2`; detection sensitivity **5%**.
- Core result: **Isolation Forest flagged 12; LOF flagged 12; prediction agreement 99.1%.**
- The 31 checks include 28 core/Plotly tests and three simulated interface-flow tests (these use a fake Streamlit module, **not** an actual browser). Tests also include CSV invalid input boundaries, median fills, both algorithms, numerical scores, row alignment, Plotly figure data/labels, agreement arithmetic, flagged-row percentages (original W04 FR-11), CSV export, anomaly-only filtering, sensitivity, custom axes and comparison download data.

## What was NOT yet tested

**Streamlit itself could not be installed in the preparation environment due to network restrictions.** The running Windows browser UI, layout, buttons, and embedded download behavior therefore remain **manual acceptance checks** for the student. The automated tests provide strong evidence of the analysis logic and simulated orchestration, but do not independently prove the complete user-facing workflow.

## Correct interpretation of results

99.1% is **label agreement between two unsupervised algorithms**, not accuracy, recall, precision or a guarantee that any flagged point is a true anomaly. The reference data is synthetic and contains deliberately unusual points; neither model receives labels during training.

## Current project/grade status

The submitted software package contains code implementing all 11 must-haves and 4 stretches. **Final instructor credit depends on successfully running and demonstrating each feature on Windows, and on the course's documented holistic grading.** Do not claim full acceptance before the Windows GUI check.
