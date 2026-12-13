# START HERE — Complete Senior Project Code

**Goal:** Run and verify the W07 SRS application on your Windows laptop before recording the final PowerPoint demonstration.

## 1. Get everything into VS Code

1. Extract the whole ZIP file using **Extract All** in Windows.
2. In VS Code choose **File → Open Folder**, then choose **CSE499_Final_Project** (the folder containing `app.py`).
3. Open **Terminal → New Terminal**; it should show the project folder.

Do **not** run the new app with `python prototype.py`; that was only the Week 5 experiment, preserved under `w05_reference/`.

## 2. Run exactly these PowerShell commands in order

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe verify_project.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Expected: pytest reports **31 passed**, verification reports **228 input rows, 12 IF flags, 12 LOF flags, 99.1% agreement**, and your browser opens at **http://localhost:8501**. If the browser does not open automatically, enter that address manually. Leave PowerShell open while the app runs.

## 3. First browser acceptance test

1. Upload **`data/demo_228.csv`**. You should see **228 rows × 4 columns**; numerical feature options `Feature 1`, `Feature 2`, and `Feature 3`. `Segment` is text and cannot be selected.
2. Keep **Feature 1** and **Feature 2** selected, sensitivity **5%**, and click **Run Analysis**.
3. Check that each detector flags **12 (5.3%)**, and that their predictions agree on **99.1%** of rows. Agreement is **not accuracy**.
4. Inspect the plot and row-level table, then download both CSV reports.
5. Complete **`docs/WINDOWS_FINAL_CHECKLIST.md`** for every M01–M11 and S01–S04 action.

## 4. What is in the code

- `app.py` — interactive Streamlit dashboard: input, preview, settings, charts, result table and downloads.
- `anomaly_core.py` — CSV checks, median imputation, scaling, Isolation Forest, LOF, outputs and comparison.
- `plots.py` — Plotly model-specific scatter chart, using imputed feature coordinates so no accepted record disappears from the chart due to missing values.
- `tests/` — 31 tests (28 core/plot + 3 **simulated** interface flow).
- `data/` — five ready-made acceptance-test CSV files.
- `w05_reference/` — your uploaded original Week 5 prototype code and graph, preserved unchanged.
- `docs/` — SRS feature traceability and final sign-off checklist.

## 5. If you encounter an error

Copy the complete terminal message, including the first and last line of any traceback, and note which command you ran. Do not reinstall Python or delete folders unless a specific fix requires it. If PowerShell blocks activating `.venv`, that is okay: the commands above call its `python.exe` directly.

**Testing honesty:** Automated checks passed in the development environment, but Streamlit could not be installed there because external package downloads were blocked. The actual Windows browser interface remains to be verified by you; do not describe it as tested until you successfully run the checklist.
