# Final Windows acceptance and recording checklist

**Do not mark an item complete until you personally observe it in the running Streamlit application.** This checklist also gives you the actions to show in the 15-minute project video.

## Environment and test evidence

- [ ] In PowerShell (project folder), run `py -m venv .venv` and install dependencies from `requirements.txt` (once only).
- [ ] Run `.\.venv\Scripts\python.exe -m pytest -q`. Record the number of passing tests; expected **31 passed** from preparation environment, but your Windows version may report different runtimes.
- [ ] Run `.\.venv\Scripts\python.exe verify_project.py`. Verify 228 rows, IF=12, LOF=12, agreement=99.1% (5% sensitivity).
- [ ] Run `.\.venv\Scripts\python.exe -m streamlit run app.py`; open `http://localhost:8501`.

## Demonstrate every must-have

- [ ] M01: Upload `data/demo_228.csv` and show the loaded success message.
- [ ] M02: Later, upload `data/invalid_24_rows.csv` and `data/invalid_text_only_30.csv`; show helpful error text. Also test `invalid_2001_rows.csv` if time permits.
- [ ] M03: Show ten-row preview and 228 × 4 dimensions.
- [ ] M04: Show numeric feature multiselect and that `Segment` is not an option; try one feature and observe Run is disabled, then restore two.
- [ ] M05: Later, upload `data/missing_values_30.csv` and show 3 + 2 median-imputed values in the preparation panel.
- [ ] M06 + M07: Run both algorithms and show model-specific flagged counts.
- [ ] M08: Scroll the results table to show row identifiers, both labels and both numerical scores.
- [ ] M09: Switch chart between Isolation Forest and LOF; show legend and axes.
- [ ] M10: Show **12 flagged (5.3%)** for each model and **99.1% agreement** (not accuracy); this also verifies original W04 FR-11.
- [ ] M11: Download full annotated CSV, open it (Excel or VS Code), and verify 228 rows / both model outputs.

## Show the stretch features

- [ ] S01: Filter results to flagged observations and restore all rows.
- [ ] S02: Change sensitivity from 5% to 10%, **press Run Analysis**, and show changed results.
- [ ] S03: Select Feature 3 in feature multiselect, run analysis, then set graph X-axis to Feature 3.
- [ ] S04: Download and open two-row comparison summary CSV.

## Submission readiness

- [ ] Keep the full source project in the GitHub repository (exclude `.venv/`).
- [ ] Test app loading from a fresh terminal and ZIP extraction folder.
- [ ] Record screen and voice. Include terminal tests, live UI, invalid inputs, exports and closing discussion.
- [ ] Watch the exported MP4 and ensure audio/video play together, browser text is legible, and total runtime matches the instructor's instruction.
- [ ] Confirm whether the instructor approved a **15-minute video** in place of the meeting; the older public course page mentions a shorter standard presentation.
- [ ] Put the final MP4 and source ZIP in the W14 Project Completion submission as directed by the instructor.
- [ ] Edit and submit the reflection after the verified demonstration.
