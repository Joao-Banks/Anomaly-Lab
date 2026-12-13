# Anomaly Lab — CSE 499 Senior Project

**Student:** João Banks  
**Project:** Design and Development of a Machine Learning-Based Anomaly Detection and Analysis System  
**School:** Brigham Young University–Idaho, CSE 499  
**Repository:** https://github.com/Joao-Banks/Anomaly-Detection-System

## What it does

Anomaly Lab is a lightweight **local Streamlit web application** for investigating unusual observations in numerical CSV datasets. It lets users upload a CSV, check validation feedback, choose two to ten numerical columns, fill missing values using column medians, run **Isolation Forest** and **Local Outlier Factor**, inspect predicted labels and separate anomaly scores, plot predictions, compare model agreement, and download annotated CSV data. The dashboard also displays both models’ flagged-row counts **and percentages**, as requested in Week 04.

It implements the **11 W07 must-have** requirements (M01–M11) and includes **4 optional stretch** features (S01–S04) in the code. The Python analysis functions and Plotly chart logic passed 31 automated checks (28 core/visualization tests and 3 simulated interface-flow tests) in the preparation environment. **The complete browser interface still needs to be launched and manually verified on the student's Windows computer** before final submission.

### Software limits

- One user on a Windows computer; **runs locally** (browser opens `http://localhost:8501`).
- UTF-8, comma-delimited CSV with a header row, **25–2,000 records**, **up to 5 MB**, and at least **2 usable numerical columns**.
- Choose **2–10 numerical columns** for analysis. Text columns remain visible in output but are not model features.
- The app fills missing values of selected numerical columns with the **median** and standardizes model inputs. Infinite values in selected features cause an actionable error.
- CPU-friendly: scikit-learn Isolation Forest (100 trees, random seed 42) and LOF (20 nearest neighbors, capped by row count).
- No login, database, external API, neural network, GPU, or online hosting.
- **Important:** Unsupervised agreement is not model accuracy, and flagged rows are candidates for investigation, not verified fraud or errors.

## Windows setup (VS Code PowerShell)

**Use the same Python setup that successfully ran the W05 prototype.** Open the extracted `CSE499_Final_Project` folder in VS Code. Then run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe verify_project.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

After the last command, Streamlit should open your local browser. If it doesn't, visit **http://localhost:8501**. Keep the PowerShell window open while using the app. Stop the server with `Ctrl+C` in the terminal.

For later launches you only need:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Alternatively, `SETUP_ON_WINDOWS.bat` performs setup and tests, and `RUN_ON_WINDOWS.bat` launches Streamlit after setup.

**If PowerShell reports execution-policy restrictions:** Do not activate the environment; the commands above invoke `python.exe` directly and bypass the need for script activation.

## Guided first run

1. Upload **`data/demo_228.csv`** from the ZIP extraction directory.
2. Verify **228 rows**, **4 columns** and a table preview. Three columns are numerical; `Segment` is text.
3. Use the default features **Feature 1** and **Feature 2**, and default **5% sensitivity**.
4. Click **Run Analysis**. On the deterministic supplied demo data, the Python analysis engine returned **12 Isolation Forest anomalies, 12 LOF anomalies, and 99.1% agreement** when tested in the preparation environment. The Windows UI should display matching values if dependencies behave the same way.
5. Change the visualized model between Isolation Forest and LOF; inspect the different orange anomaly dots. The model agreement percentage indicates identical *classifications* for most rows, **not 99.1% accuracy**.
6. Select **Show flagged rows only**; switch to other model; uncheck to return all 228 rows.
7. Download **complete annotated dataset**. Reopen in Excel and check **228 rows** plus `Source Row`, two label columns, and two numeric score columns.
8. Download model-comparison summary (two model rows, including flagged percentages), and optionally change the sensitivity from 5% to 10% **then click Run Analysis again**.
9. Try selecting **Feature 3** along with the first two features, then change the X-axis to Feature 3. The chart must update.
10. Upload **`data/missing_values_30.csv`**; select first two features; click Run Analysis; expand **Data preparation & model settings** to see exactly **3 and 2** values filled, respectively.
11. Upload the invalid test files (below); verify they are **rejected with a clear reason**, not a crash.

## Sample files for demonstration

| File | Intended result |
|---|---|
| `data/demo_228.csv` | Valid 228-row synthetic reference data; 3 numeric + 1 text column |
| `data/missing_values_30.csv` | Valid, with 3 blanks in Feature 1 and 2 blanks in Feature 2 |
| `data/invalid_24_rows.csv` | Rejected (fewer than 25 rows) |
| `data/invalid_2001_rows.csv` | Rejected (more than 2,000 rows) |
| `data/invalid_text_only_30.csv` | Rejected (no usable numeric columns) |

An optional oversized-file case can be generated manually by repeating CSV content to exceed 5 MB; the core validates bytes before parsing. Streamlit's upload widget may also impose its own limit.

## Project layout

```text
CSE499_Final_Project/
├── app.py                 # Streamlit UI and interaction workflow
├── anomaly_core.py        # Loading, validation, imputation, models, results, export
├── plots.py               # Plotly interactive comparison scatter plot
├── verify_project.py      # Readable single-run engine verification
├── requirements.txt       # Free Python dependencies
├── data/                  # 5 reproducible demonstration datasets
├── tests/                 # 28 core/Plotly tests + 3 simulated UI-flow checks
├── docs/                  # SRS mapping, demo steps and verification summary
├── w05_reference/         # The original Week 5 prototype and graph
├── .streamlit/config.toml # Dark-themed local dashboard
├── START_HERE.md          # First run on Windows
├── SETUP_ON_WINDOWS.bat   # Windows setup helper
└── RUN_ON_WINDOWS.bat     # Windows launch helper
```

## How the machine learning works

1. `read_csv_bytes` checks the file name, size, row count, header names and numerical availability.
2. `prepare_features` validates the selected numeric columns, fills missing entries with column medians, and applies `StandardScaler`.
3. `analyze` trains and predicts **on the current dataset** using Isolation Forest and LOF in outlier-detection mode (no labels provided during training).
4. The result table retains the original records and adds `Source Row`, both predicted labels and both numeric scores. The plot uses median-filled coordinates so that all accepted records appear even when the original CSV had blank numerical cells.
5. The plot labels model-flagged points as **Anomaly** and others **Normal**. The raw scores are **not directly comparable across algorithms**.
6. Agreement = `100 × (# rows where the two predicted labels match) / # rows`. It is never called accuracy.

For LOF, the application uses the training-set `negative_outlier_factor_` scores and reverses their sign so **larger model-specific scores indicate more unusual rows**. This is the documented appropriate approach for LOF `novelty=False` (outlier detection).

## Verification and honest completion status

Run `python -m pytest -q` using your project interpreter. All **31 automated checks passed** here (28 analysis/visualization checks and 3 simulated interface-flow checks). The latter use a test double rather than an installed Streamlit server and are **not** a substitute for a real Windows GUI check. `app.py` also passed Python syntax compilation. A **Windows GUI acceptance run is still required**; use `docs/WINDOWS_FINAL_CHECKLIST.md` and sign off requirements only after watching them work.

## Sources

- [scikit-learn: IsolationForest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)
- [scikit-learn: LocalOutlierFactor](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- [scikit-learn: Outlier detection](https://scikit-learn.org/stable/modules/outlier_detection.html)
- [Streamlit: API documentation](https://docs.streamlit.io/develop/api-reference)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [pytest](https://docs.pytest.org/en/stable/)

**Attribution:** W05 prototype data-generation ideas were retained and extended; scikit-learn, Pandas, NumPy, Streamlit and Plotly perform their documented open-source functions. AI-assisted coding and explanations were used with review and automated testing; the student remains responsible for understanding and verifying all delivered behavior.

## Original Week 05 prototype

The files you uploaded (`prototype.py`, W05 `README.md`, W05 `requirements.txt`, and its graph) are preserved under `w05_reference/`. They are historical evidence of the project progression and are not needed to launch the final Streamlit application. The old script used 4% contamination; the W07 SRS specifies 5% as the default.
