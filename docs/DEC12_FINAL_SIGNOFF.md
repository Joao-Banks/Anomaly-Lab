# Final project sign-off — December 12, 2026

**W14 course submission is December 16, 2026.** Internal completion goal is the end of **Friday, December 11** so Saturday, December 12 is contingency time rather than the first test day.

## Current verification status (December 12)

- [x] 11 W07 must-haves implemented in Python and Streamlit source code
- [x] 4 W07 stretch features implemented in source code
- [x] All 12 original W04 functional behaviors mapped, including flagged percentages
- [x] 28 core/Plotly tests plus 3 simulated interface-flow checks: **31 passed**
- [x] Reference sample: 228 rows, IF=12 (5.3%), LOF=12 (5.3%), agreement=99.1% at 5% sensitivity
- [ ] User ran Windows install and all tests in a new virtual environment
- [ ] User opened local Streamlit browser app and finished all W07 UI checks
- [ ] User exported and reopened both CSV files
- [ ] User recorded a genuine app demonstration and verified MP4 playback
- [ ] User finalized the reflection against confirmed results

## Windows commands — paste into VS Code PowerShell, while inside `CSE499_Final_Project`

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe verify_project.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

After Streamlit starts, visit http://localhost:8501. Keep the terminal running. For future launches, only the final Streamlit command is necessary.

## Acceptance order (use for demo recording)

1. Upload `data/demo_228.csv`; see **228 × 4**, preview, and only the three numerical feature options (M01–M04).
2. Run default `Feature 1` + `Feature 2`, 5% sensitivity; verify **12 (5.3%)** flagged each and **99.1% agreement** (M06, M07, M10 and W04 FR-11).
3. Inspect all rows, Source Row index and **both labels plus both scores** (M08).
4. Switch the plot between both models; verify two-axis scatter and legend (M09).
5. Toggle the flagged-only table on/off (S01).
6. Download annotated results; reopen the CSV and verify 228 source rows and model result columns (M11).
7. Download the two-row model comparison; check counts, flagged percentages, and agreement (S04).
8. Set sensitivity 10%, click **Run Analysis** and see the changed counts (S02).
9. Select a third numerical feature, rerun, and change X-axis to `Feature 3` (S03).
10. Upload `data/missing_values_30.csv`, run, and expand preprocessing details: **3** filled for Feature 1 and **2** for Feature 2 (M05).
11. Upload `data/invalid_24_rows.csv`, `data/invalid_2001_rows.csv`, `data/invalid_text_only_30.csv` one at a time; confirm readable error messages and blocked analysis (M02).
12. Stop Streamlit with **Ctrl+C**. Restart to confirm a clean launch.

## Decision points before the 15-minute recording

- If installation fails, capture the full `pip` error and Python version. Do not rewrite the app until we identify the dependency.
- If the app produces an exception, capture the red error and terminal traceback. Report what file was uploaded and which button was pressed.
- If a must-have fails, fix and retest it **before** recording slides, even if that delays stretch features.
- If a stretch feature fails, prioritize the must-haves. Do not claim any feature is finished unless it works in the recorded app.
- Confirm with the professor that a **15-minute recorded demo** replaces the project meeting; the older course overview describes a shorter standard format.

## Earlier planning checkpoints (historical)

| Date | Exit criterion |
|---|---|
| Tue Dec 8 | Install dependencies; run tests and first sample analysis in the browser |
| Wed Dec 9 | Exercise all 11 must-haves and document any exceptions |
| Thu Dec 10 | Verify 4 stretch features, negative cases and downloaded CSV files; fix regressions |
| Fri Dec 11 | Clean restart, final sign-off, record the complete app demonstration and check MP4 |
| Sat Dec 12 | Contingency and rerecording only if necessary |
| Wed Dec 16 | Submit project and the completed reflection by 11:59 PM |

The application is **not** fully signed off until all Windows UI boxes have been marked on the user's machine. Automated tests alone are not sufficient for a final project demonstration.
