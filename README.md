# Anomaly Lab — CSE 499 Senior Project

**Student:** João Banks  
**Project:** Design and Development of a Machine Learning-Based Anomaly Detection and Analysis System  
**School:** Brigham Young University–Idaho, CSE 499  
**Repository:** https://github.com/Joao-Banks/Anomaly-Lab  
**Status:** Completed and tested — December 12, 2026

## Project Overview

Anomaly Lab is a lightweight, local **machine-learning application** designed to identify, visualize, and analyze unusual observations in numerical CSV datasets.

Built with Python and Streamlit, the application allows users to upload datasets, select numerical features, execute two unsupervised machine-learning algorithms, inspect individual anomaly predictions, compare model results, and export analyzed data.

The two algorithms implemented are:

- **Isolation Forest:** Detects unusual observations by determining how easily individual records can be isolated through random data partitions.
- **Local Outlier Factor (LOF):** Detects observations that differ significantly from their surrounding neighbors based on local density.

Anomaly Lab provides a user-friendly interface that allows individuals to explore anomaly detection without writing their own machine-learning code.

The project was developed as an individual Senior Computer Science Project for **CSE 499 at Brigham Young University–Idaho**.

### Project Completion

Anomaly Lab successfully implements all **11 must-have requirements (M01–M11)** defined in the Week 07 Software Requirements Specification, along with all **4 optional stretch requirements (S01–S04)**.

On December 12, 2026, the completed application was tested on the student's Windows computer.

**Final verification results:**

- **31 automated tests passed** (28 core/visualization tests and 3 simulated interface-flow tests).
- The actual Streamlit browser interface was launched and manually tested.
- All 11 must-have requirements were exercised and verified.
- All 4 stretch features were exercised and verified.
- Valid and invalid dataset boundaries were tested.
- Missing numerical values were handled correctly.
- Both machine-learning algorithms executed successfully.
- Interactive visualizations and CSV exports were verified.

The completed system was also demonstrated in the final CSE 499 presentation.

## Features

### Must-Have Requirements

| Requirement | Description | Status |
|---|---|---|
| M01 | Upload CSV datasets | Complete |
| M02 | Validate uploaded datasets and enforce input limits | Complete |
| M03 | Display dataset dimensions and preview the first 10 rows | Complete |
| M04 | Select 2–10 numerical features for analysis | Complete |
| M05 | Replace missing numerical values using column medians | Complete |
| M06 | Execute Isolation Forest anomaly detection | Complete |
| M07 | Execute Local Outlier Factor anomaly detection | Complete |
| M08 | Display row-level anomaly labels and model-specific scores | Complete |
| M09 | Visualize anomaly predictions using an interactive scatter plot | Complete |
| M10 | Compare anomaly counts and prediction agreement between models | Complete |
| M11 | Export the complete annotated dataset as CSV | Complete |

### Stretch Requirements

| Requirement | Description | Status |
|---|---|---|
| S01 | Filter the results table to display only flagged observations | Complete |
| S02 | Adjust expected anomaly sensitivity from 1% to 10% | Complete |
| S03 | Customize the X and Y axes of the scatter plot | Complete |
| S04 | Export model-comparison statistics as CSV | Complete |

All 15 requirements were implemented and manually verified through the completed application.

## Technologies Used

- **Python:** Primary programming language.
- **Streamlit:** Local browser-based user interface.
- **scikit-learn:** Isolation Forest, Local Outlier Factor, and numerical standardization.
- **Pandas:** CSV processing, data manipulation, missing-value handling, and exports.
- **NumPy:** Numerical computations.
- **Plotly:** Interactive data visualizations.
- **pytest:** Automated software testing.
- **Git and GitHub:** Source-code version control and project publication.

The application is designed to run on an ordinary computer without requiring a dedicated GPU or external cloud infrastructure.

## Software Limits

The application intentionally supports small numerical datasets to maintain predictable performance on a limited-resource computer.

- **File format:** UTF-8, comma-delimited CSV with a header row.
- **Dataset size:** 25–2,000 records.
- **Maximum file size:** 5 MB.
- **Required data:** At least two usable numerical columns.
- **Feature selection:** 2–10 numerical columns.
- **Missing values:** Filled using the median of each selected numerical column.
- **Numerical preprocessing:** Standardization before model execution.
- **Isolation Forest:** 100 trees with random seed 42.
- **Local Outlier Factor:** 20 nearest neighbors, capped according to the number of available rows.
- **Execution:** Local, CPU-based application.
- **Interface:** Streamlit running in a local browser.

The application does not require an account, database, external API, GPU, or online deployment.

**Important:** An anomaly prediction indicates that a record deserves further investigation. It does not establish that the record is fraudulent, incorrect, or otherwise problematic. Prediction agreement between unsupervised models is not equivalent to model accuracy.

## Installation and Setup

### Requirements

- Windows computer.
- Python and pip installed.
- Visual Studio Code or another suitable development environment.
- Internet access for the initial installation of Python dependencies.

### 1. Download the Project

Clone the GitHub repository:

```powershell
git clone https://github.com/Joao-Banks/Anomaly-Lab.git
```

Open the downloaded `Anomaly-Lab` folder in Visual Studio Code.

Alternatively, select **Code → Download ZIP** on GitHub, extract the archive, and open the extracted folder.

### 2. Create a Python Virtual Environment

Open a PowerShell terminal in the project directory and execute:

```powershell
py -m venv .venv
```

### 3. Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

This installs the packages needed to run the application.

### 4. Run the Automated Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The project passed all 31 automated tests during final verification on December 12, 2026.

### 5. Run the Project Verification Script

```powershell
.\.venv\Scripts\python.exe verify_project.py
```

This provides an additional readable verification of the machine-learning analysis workflow.

### 6. Launch Anomaly Lab

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit should open the application in the default browser.

If the browser does not open automatically, navigate to:

**http://localhost:8501**

Keep the terminal running while using the application.

To stop Streamlit, press `Ctrl+C` in the terminal.

### Subsequent Launches

After completing the initial installation, the application can be launched using:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Alternative Windows Setup

The repository also includes two helper scripts:

- `SETUP_ON_WINDOWS.bat` — Creates the environment, installs dependencies, and runs tests.
- `RUN_ON_WINDOWS.bat` — Launches the Streamlit application after setup.

**Note:** PowerShell environment activation is not necessary because the commands above invoke the virtual environment's Python executable directly.

## Guided Demonstration

The repository includes a reproducible synthetic dataset named `data/demo_228.csv`.

### 1. Upload the Sample Dataset

Open Anomaly Lab in the browser and upload:

`data/demo_228.csv`

The application recognizes:

- **228 rows**
- **4 columns**
- **3 numerical columns**
- **1 text column (`Segment`)**

A preview of the first ten rows is displayed.

### 2. Choose Numerical Features

Select:

- `Feature1`
- `Feature2`

Keep the default anomaly sensitivity at **5%**.

The `Segment` column is excluded from the numerical feature selector because it contains text.

### 3. Run the Analysis

Click **Run Analysis**.

The completed application produced the following verified results on the reference dataset:

| Metric | Verified Result |
|---|---|
| Records analyzed | 228 |
| Selected numerical features | 2 |
| Sensitivity | 5% |
| Isolation Forest flagged observations | 12 (5.3%) |
| Local Outlier Factor flagged observations | 12 (5.3%) |
| Model prediction agreement | 99.1% |

These results were verified in the Windows browser during final acceptance testing.

The **99.1% agreement** represents the percentage of rows for which the two algorithms assigned the same classification. It does not represent prediction accuracy.

### 4. Inspect the Results

The application provides:

- A scatter plot distinguishing normal and flagged observations.
- A control for switching between Isolation Forest and LOF predictions.
- A results table retaining the source records.
- Separate anomaly labels and numerical scores for each algorithm.
- Model-comparison statistics.

### 5. Filter Anomalies

Enable the flagged-only filter to display only observations classified as anomalies by the selected model.

On the reference dataset at 5% sensitivity, the filter displays **12 of 228 rows** for each model.

Disable the filter to restore the complete results table.

### 6. Adjust Sensitivity

Increase the anomaly sensitivity from **5% to 10%** and select **Run Analysis** again.

With the original two numerical features, the final Windows test produced **23 flagged observations from each algorithm**.

This demonstrates that the application responds to the user's selected sensitivity setting.

### 7. Customize the Visualization

Add `Feature3` to the numerical feature selection and run the analysis again.

Change the scatter plot's X-axis from `Feature1` to `Feature3`, while retaining `Feature2` on the Y-axis.

The plot updates to display the selected features. Changing the plot axes does not require rerunning the already completed analysis.

### 8. Export Results

Download the complete annotated CSV.

The verified export contains:

- All **228 source rows**.
- All original dataset columns.
- A source-row identifier.
- Isolation Forest predictions and scores.
- Local Outlier Factor predictions and scores.

A separate model-comparison CSV can also be downloaded. It includes model-specific flagged counts, percentages, sensitivity information, and overall prediction agreement.

## Sample Datasets

The `data/` directory contains seven CSV files used for demonstration and validation.

| File | Purpose | Verified Behavior |
|---|---|---|
| `demo_228.csv` | Reference dataset containing 228 records | Accepted |
| `missing_values_30.csv` | Dataset containing missing numerical entries | Accepted; missing values filled |
| `invalid_24_rows.csv` | Dataset below the minimum row limit | Rejected |
| `invalid_2001_rows.csv` | Dataset above the maximum row limit | Rejected |
| `invalid_text_only_30.csv` | Dataset without usable numerical columns | Rejected |
| `valid_25_rows.csv` | Dataset at the minimum valid row count | Accepted |
| `valid_2000_rows.csv` | Dataset at the maximum valid row count | Accepted |

The application was also tested with an oversized synthetic CSV exceeding 5 MB. It correctly rejected the file with an explanatory error message.

The oversized test file is excluded from this repository because it is a generated testing artifact rather than a necessary demonstration dataset.

### Missing-Value Verification

The `missing_values_30.csv` dataset contains 30 records with incomplete numerical values.

During the final Windows test, Anomaly Lab reported:

- **Feature1:** 3 missing values filled.
- **Feature2:** 2 missing values filled.

Missing values were replaced with the corresponding column medians, and both machine-learning algorithms successfully analyzed the 30 records.

## Project Structure

```text
CSE499_Final_Project/
├── app.py
├── anomaly_core.py
├── plots.py
├── verify_project.py
├── requirements.txt
├── README.md
├── START_HERE.md
├── SETUP_ON_WINDOWS.bat
├── RUN_ON_WINDOWS.bat
├── .gitignore
├── .streamlit/
│   └── config.toml
├── data/
│   ├── demo_228.csv
│   ├── missing_values_30.csv
│   ├── invalid_24_rows.csv
│   ├── invalid_2001_rows.csv
│   ├── invalid_text_only_30.csv
│   ├── valid_25_rows.csv
│   └── valid_2000_rows.csv
├── tests/
│   ├── test_core.py
│   └── test_ui_simulated.py
├── docs/
│   ├── AUTOMATED_TEST_OUTPUT.txt
│   ├── CORE_RESULTS_VERIFIED.png
│   ├── DEC12_FINAL_SIGNOFF.md
│   ├── VERIFICATION_REPORT.md
│   ├── W07_REQUIREMENTS_TRACEABILITY.md
│   ├── W14_DEMO_ORDER.md
│   └── WINDOWS_FINAL_CHECKLIST.md
└── w05_reference/
    ├── README.md
    ├── prototype.py
    ├── requirements.txt
    └── anomaly_results.webp
```

### Main Components

**`app.py`**  
Implements the Streamlit user interface, dataset upload workflow, analysis controls, result presentation, and CSV downloads.

**`anomaly_core.py`**  
Handles CSV validation, numerical preprocessing, missing-value replacement, model execution, anomaly scoring, and result assembly.

**`plots.py`**  
Generates the interactive Plotly scatter plots used to visualize anomaly predictions.

**`tests/`**  
Contains the automated tests for the project's analytical functionality and simulated interface workflows.

**`docs/`**  
Contains requirements traceability, verification results, final acceptance documentation, and demonstration guidance.

**`w05_reference/`**  
Preserves the original Week 05 technology prototype as evidence of the project's development progression.

## How the Machine Learning Works

Anomaly Lab uses **unsupervised anomaly detection**, meaning that the algorithms do not require a training dataset containing known anomaly labels.

The processing workflow consists of the following stages.

### 1. Input Validation

The `read_csv_bytes` functionality checks the uploaded CSV against the application's supported requirements, including file size, row count, headers, and usable numerical columns.

Invalid datasets are rejected with explanatory messages instead of proceeding to model execution.

### 2. Data Preparation

The `prepare_features` functionality validates the selected numerical columns.

Missing numerical values are replaced using the median of their respective columns.

The numerical inputs are then standardized using scikit-learn's `StandardScaler`.

### 3. Anomaly Detection

The `analyze` functionality executes both Isolation Forest and Local Outlier Factor on the prepared dataset.

Isolation Forest uses random partitions to identify observations that are comparatively easy to isolate.

Local Outlier Factor compares observations with nearby records to identify unusual local-density patterns.

Both algorithms produce classifications for every analyzed record.

### 4. Anomaly Scores

Each model produces a numerical score for its predictions.

For LOF in outlier-detection mode (`novelty=False`), the application uses the training-set `negative_outlier_factor_` values and reverses their sign so that larger model-specific scores indicate more unusual observations.

Because the two algorithms use different scoring approaches, their raw anomaly scores should not be compared directly.

### 5. Visualization and Export

The application generates an interactive scatter plot showing the selected numerical features.

It distinguishes observations classified as normal from those flagged as anomalies.

The exported dataset retains the original source records and appends the model results.

### 6. Model Agreement

Agreement between the algorithms is calculated as:

**Agreement (%) = 100 × (Number of matching model classifications ÷ Total number of records)**

This measures how frequently the two algorithms assign the same classification.

**It does not measure accuracy**, since the application does not use trusted ground-truth labels to verify whether flagged records are genuine anomalies.

## Testing and Final Verification

Testing was an important part of the project's development.

The completed application underwent automated testing and manual acceptance testing on a Windows computer.

### Automated Tests

The project contains **31 automated tests**:

- **28 tests** covering core analytical functions and visualization logic.
- **3 tests** covering simulated Streamlit interface workflows.

All 31 tests passed during final verification on December 12, 2026.

The simulated interface tests use test doubles and do not independently demonstrate the operation of a live Streamlit server. For that reason, additional manual browser testing was performed.

### Manual Windows Acceptance Testing

The actual Streamlit application was launched successfully at `http://localhost:8501`.

Manual verification covered:

- CSV upload and dataset preview.
- Rejection of invalid datasets.
- Acceptance of valid minimum and maximum row counts.
- Rejection of files larger than 5 MB.
- Numerical feature selection.
- Median replacement of missing values.
- Isolation Forest execution.
- Local Outlier Factor execution.
- Per-row anomaly predictions and scores.
- Interactive scatter plots.
- Model comparison and agreement.
- Complete annotated CSV exports.
- Flagged-only filtering.
- Sensitivity adjustment.
- Plot-axis customization.
- Model-comparison CSV exports.

The final acceptance process verified all **11 must-have requirements and 4 stretch requirements**.

Supporting documentation can be found in the `docs/` directory.

### Limitations

Although Anomaly Lab successfully meets its defined requirements, its scope is intentionally limited.

The software is designed for relatively small CSV datasets and local execution on an ordinary computer.

It is not a production fraud-detection system or a substitute for domain-specific investigation.

The algorithms identify observations that differ from the patterns in the supplied dataset, but they cannot establish whether those observations are genuinely erroneous, fraudulent, or harmful.

Evaluating true detection accuracy would require suitable datasets with reliable ground-truth labels.

## Project Development

Anomaly Lab began as a smaller Week 05 technology prototype demonstrating unsupervised anomaly detection in Python.

Over the semester, it developed into a more complete application with:

- A Streamlit user interface.
- Two integrated machine-learning algorithms.
- Dataset validation and preprocessing.
- Interactive visualizations.
- Exportable results.
- Automated tests.
- Manual acceptance testing.
- Documented requirements and verification results.

The original prototype is preserved in the `w05_reference/` directory.

Its initial analysis used a 4% contamination setting, while the final application follows the Week 07 Software Requirements Specification with a default sensitivity of 5%.

This progression demonstrates the transition from an initial machine-learning experiment to a finished, tested software application.

## References

- [scikit-learn — Isolation Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)
- [scikit-learn — Local Outlier Factor](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.LocalOutlierFactor.html)
- [scikit-learn — Outlier Detection](https://scikit-learn.org/stable/modules/outlier_detection.html)
- [Streamlit — API Documentation](https://docs.streamlit.io/develop/api-reference)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [pytest Documentation](https://docs.pytest.org/en/stable/)

## Attribution

This project was developed as an individual Senior Computer Science Project.

Open-source Python libraries, including scikit-learn, Pandas, NumPy, Streamlit, and Plotly, provide the documented analytical and interface functionality.

AI-assisted tools were used during requirements analysis, software development, debugging, documentation, and testing. Generated suggestions and code were reviewed and verified through automated tests and manual execution.

The student is responsible for understanding, evaluating, and demonstrating the completed software.

---

**Anomaly Lab — CSE 499 Senior Project**  
**João Banks | Brigham Young University–Idaho | December 2026**