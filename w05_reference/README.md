# W05 Technology Prototype — Anomaly Detection

This is a small proof-of-concept for the Senior Project, **An Intelligent System for Anomaly Detection Using Unsupervised Machine Learning**.

## What it demonstrates
- Creates a reproducible 2-feature synthetic dataset containing a dense cluster and unusual points.
- Fits two unsupervised models: Isolation Forest and Local Outlier Factor (LOF).
- Flags observations and saves a two-panel visualization as `anomaly_results.png`.
- Prints the number flagged by each model and their percentage agreement.

The models do not receive ground-truth labels. The `contamination=0.04` setting means each model is instructed to flag roughly 4% of observations; this is **not** an accuracy score. Agreement is also **not** accuracy.

## Windows PowerShell setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python prototype.py
```

The first install requires internet access. If PowerShell blocks activation, skip activation and run:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prototype.py
```

## What comes later
The final application will add CSV uploading, data validation and preprocessing, selectable features, a Streamlit interface, model scoring and comparison, and export functionality. These are **not** implemented in the W05 prototype.
