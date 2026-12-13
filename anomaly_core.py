"""Validated, CPU-friendly, deterministic anomaly-analysis pipeline.

Implements must-have requirements M01-M11 in the approved W07 SRS.
The models are *unsupervised*: agreement is not accuracy.
"""
from __future__ import annotations

from dataclasses import dataclass
from io import BytesIO
from typing import Sequence

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler

MAX_UPLOAD_BYTES = 5_000_000
MIN_ROWS = 25
MAX_ROWS = 2_000
MIN_FEATURES = 2
MAX_FEATURES = 10
DEFAULT_CONTAMINATION = 0.05


class InputError(ValueError):
    """Actionable user-input error; safe to display in the interface."""


@dataclass(frozen=True)
class PreparedData:
    raw: pd.DataFrame
    scaled: np.ndarray
    fill_counts: dict[str, int]
    features: tuple[str, ...]


@dataclass(frozen=True)
class Analysis:
    records: pd.DataFrame
    features: tuple[str, ...]
    fill_counts: dict[str, int]
    if_flagged: int
    lof_flagged: int
    agreement_percent: float
    contamination: float
    plot_values: pd.DataFrame  # median-filled feature coordinates, indexed by original data row


def read_csv_bytes(data: bytes, filename: str = "uploaded.csv") -> pd.DataFrame:
    """Read a user-selected CSV from memory and validate basic input bounds."""
    if not filename.lower().endswith('.csv'):
        raise InputError("Choose a .csv file with a header row (comma-delimited).")
    if not data:
        raise InputError("The uploaded file is empty. Choose a populated CSV file.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise InputError("File is too large: the supported limit is 5 MB.")
    try:
        frame = pd.read_csv(BytesIO(data), sep=",", encoding="utf-8-sig", low_memory=False)
    except (UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError, ValueError) as exc:
        raise InputError("Could not read the file as a UTF-8, comma-delimited CSV with a header row.") from exc
    validate_frame(frame)
    return frame


def usable_numeric_columns(frame: pd.DataFrame) -> list[str]:
    """Return numeric columns with at least one finite value; exclude booleans and text."""
    numeric = frame.select_dtypes(include=[np.number]).columns
    usable: list[str] = []
    for col in numeric:
        values = pd.to_numeric(frame[col], errors="coerce").to_numpy(dtype=float)
        if np.isfinite(values).any():
            usable.append(str(col))
    return usable


def validate_frame(frame: pd.DataFrame) -> None:
    """M02: an accepted CSV has 25-2,000 rows and >=2 usable numeric fields."""
    if not MIN_ROWS <= len(frame) <= MAX_ROWS:
        raise InputError(f"Dataset has {len(frame):,} rows; supported range is {MIN_ROWS:,}–{MAX_ROWS:,} rows.")
    if len(frame.columns) == 0 or any(not str(c).strip() or str(c).startswith('Unnamed:') for c in frame.columns):
        raise InputError("The CSV needs a header row with a name for each column.")
    reserved = {"Source Row", "Isolation Forest Label", "Isolation Forest Score", "LOF Label", "LOF Score"}
    overlap = reserved.intersection(set(map(str, frame.columns)))
    if overlap:
        raise InputError("This CSV already contains analysis output columns (" + ", ".join(sorted(overlap)) + "). Remove those columns before rerunning.")
    if len(usable_numeric_columns(frame)) < MIN_FEATURES:
        raise InputError("Dataset needs at least two usable numerical columns. Text-only files are not supported.")


def prepare_features(frame: pd.DataFrame, features: Sequence[str]) -> PreparedData:
    """M04/M05: median imputation, then StandardScaler for consistent model inputs."""
    validate_frame(frame)
    selected = tuple(features)
    if len(selected) != len(set(selected)) or not MIN_FEATURES <= len(selected) <= MAX_FEATURES:
        raise InputError("Select between 2 and 10 different numerical columns.")
    valid = set(usable_numeric_columns(frame))
    if not set(selected).issubset(valid):
        raise InputError("Every selected feature must be a usable numerical column.")

    values = frame.loc[:, list(selected)].copy()
    arr = values.to_numpy(dtype=float)
    # Reject infinity explicitly, rather than silently treating it like missing data.
    if np.isinf(arr).any():
        raise InputError("Selected columns contain infinity; remove infinite values in the CSV before analysis.")
    missing_counts = values.isna().sum().astype(int).to_dict()
    medians = values.median(numeric_only=True)
    filled = values.fillna(medians)
    if filled.isna().any().any():
        raise InputError("At least one selected numerical column has no valid values.")
    transformed = StandardScaler().fit_transform(filled.to_numpy(dtype=float))
    if not np.isfinite(transformed).all():
        raise InputError("Numerical data could not be standardized; inspect the selected columns.")
    return PreparedData(raw=filled, scaled=transformed, fill_counts=missing_counts, features=selected)


def analyze(frame: pd.DataFrame, features: Sequence[str], contamination: float = DEFAULT_CONTAMINATION) -> Analysis:
    """M06-M10: fit both unsupervised detectors and return row-aligned results."""
    if not 0.01 <= float(contamination) <= 0.10:
        raise InputError("Detection sensitivity must be between 1% and 10%.")
    prep = prepare_features(frame, features)
    model_if = IsolationForest(n_estimators=100, contamination=float(contamination), random_state=42, n_jobs=1)
    pred_if = model_if.fit_predict(prep.scaled)
    # Larger scores mean more unusual. Scores use DIFFERENT model-specific scales.
    score_if = -model_if.score_samples(prep.scaled)

    model_lof = LocalOutlierFactor(n_neighbors=min(20, len(frame) - 1), contamination=float(contamination), n_jobs=1)
    pred_lof = model_lof.fit_predict(prep.scaled)
    score_lof = -model_lof.negative_outlier_factor_

    # Preserve all source columns and row order; source row index is 1-based data row.
    records = frame.copy().reset_index(drop=True)
    records.insert(0, "Source Row", np.arange(1, len(frame) + 1))
    records["Isolation Forest Label"] = np.where(pred_if == -1, "Anomaly", "Normal")
    records["Isolation Forest Score"] = score_if
    records["LOF Label"] = np.where(pred_lof == -1, "Anomaly", "Normal")
    records["LOF Score"] = score_lof
    return Analysis(
        records=records,
        features=prep.features,
        fill_counts=prep.fill_counts,
        if_flagged=int(np.sum(pred_if == -1)),
        lof_flagged=int(np.sum(pred_lof == -1)),
        agreement_percent=float(np.mean(pred_if == pred_lof) * 100.0),
        contamination=float(contamination),
        plot_values=prep.raw.reset_index(drop=True).copy(),
    )


def filtered_records(analysis: Analysis, model: str = "Isolation Forest", only_anomalies: bool = False) -> pd.DataFrame:
    """S01: optionally limit visible records to the chosen model's anomalies."""
    if not only_anomalies:
        return analysis.records
    col = "Isolation Forest Label" if model == "Isolation Forest" else "LOF Label"
    return analysis.records.loc[analysis.records[col] == "Anomaly"].copy()


def results_csv(analysis: Analysis) -> bytes:
    """M11: ALWAYS export the complete row-aligned annotated dataset."""
    return analysis.records.to_csv(index=False, float_format="%.8g").encode("utf-8")


def comparison_frame(analysis: Analysis) -> pd.DataFrame:
    """S04: two model rows plus the shared agreement rate."""
    return pd.DataFrame({
        "Model": ["Isolation Forest", "Local Outlier Factor"],
        "Flagged count": [analysis.if_flagged, analysis.lof_flagged],
        "Flagged (%)": [round(analysis.if_flagged / len(analysis.records) * 100, 1), round(analysis.lof_flagged / len(analysis.records) * 100, 1)],
        "Agreement (%)": [round(analysis.agreement_percent, 1)] * 2,
        "Sensitivity (%)": [round(analysis.contamination * 100, 1)] * 2,
    })
