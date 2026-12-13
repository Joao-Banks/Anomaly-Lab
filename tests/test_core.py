"""Executable W07 requirements acceptance tests for the core pipeline."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from anomaly_core import (
    InputError, MAX_UPLOAD_BYTES, analyze, comparison_frame,
    filtered_records, prepare_features, read_csv_bytes, results_csv,
    usable_numeric_columns,
)

ROOT = Path(__file__).resolve().parents[1] / 'data'


@pytest.fixture
def reference():
    return read_csv_bytes((ROOT / 'demo_228.csv').read_bytes(), 'demo_228.csv')


def test_m01_accepted_csv_loads(reference):
    assert reference.shape == (228, 4)
    assert list(reference.columns) == ['Feature 1', 'Feature 2', 'Feature 3', 'Segment']


def test_m01_over_5mb_and_wrong_extension_rejected():
    with pytest.raises(InputError, match='5 MB'):
        read_csv_bytes(b'x' * (MAX_UPLOAD_BYTES + 1), 'too_big.csv')
    with pytest.raises(InputError, match='csv'):
        read_csv_bytes(b'a,b\n1,2', 'not_csv.txt')


@pytest.mark.parametrize('name', ['invalid_24_rows.csv', 'invalid_2001_rows.csv', 'invalid_text_only_30.csv'])
def test_m02_invalid_fixtures_rejected(name):
    with pytest.raises(InputError):
        read_csv_bytes((ROOT / name).read_bytes(), name)


def test_m02_boundary_25_and_2000(reference):
    for n in (25, 2000):
        df = pd.concat([reference] * 9, ignore_index=True).iloc[:n]
        read_csv_bytes(df.to_csv(index=False).encode(), 'data.csv')


def test_m03_preview_dimensions(reference):
    assert len(reference.head(10)) == 10
    assert len(reference) == 228
    assert len(reference.columns) == 4


def test_m04_only_numerical_and_2_to_10(reference):
    cols = usable_numeric_columns(reference)
    assert cols == ['Feature 1', 'Feature 2', 'Feature 3']
    with pytest.raises(InputError, match='2 and 10'):
        prepare_features(reference, ['Feature 1'])
    with pytest.raises(InputError, match='numerical'):
        prepare_features(reference, ['Feature 1', 'Segment'])
    assert prepare_features(reference, cols).scaled.shape == (228, 3)


def test_m04_ten_allowed_and_eleven_rejected(reference):
    df = reference.copy()
    for i in range(4, 12):
        df[f'Feature {i}'] = np.arange(len(df)) * (i + 1)
    cols = [f'Feature {i}' for i in range(1, 12)]
    assert prepare_features(df, cols[:10]).scaled.shape == (228, 10)
    with pytest.raises(InputError, match='2 and 10'):
        prepare_features(df, cols)


def test_m05_median_impute_known_missing():
    df = read_csv_bytes((ROOT / 'missing_values_30.csv').read_bytes(), 'missing_values_30.csv')
    prep = prepare_features(df, ['Feature 1', 'Feature 2'])
    assert prep.fill_counts == {'Feature 1': 3, 'Feature 2': 2}
    assert np.isfinite(prep.scaled).all()
    assert prep.raw.iloc[0, 0] == pytest.approx(df['Feature 1'].median())
    assert prep.raw.iloc[3, 1] == pytest.approx(df['Feature 2'].median())


def test_m05_infinity_rejected(reference):
    df = reference.copy(); df.loc[2, 'Feature 1'] = float('inf')
    with pytest.raises(InputError, match='infinity'):
        prepare_features(df, ['Feature 1', 'Feature 2'])


@pytest.fixture
def result(reference):
    return analyze(reference, ['Feature 1', 'Feature 2'])


def test_m06_m07_both_models_run_per_row_and_keep_alignment(result):
    assert len(result.records) == 228
    assert result.records['Source Row'].tolist() == list(range(1, 229))
    for label in ('Isolation Forest Label', 'LOF Label'):
        assert set(result.records[label].unique()) <= {'Normal', 'Anomaly'}
        assert len(result.records[label]) == 228
        assert result.records[label].notna().all()


def test_m08_labels_and_independent_numeric_scores(result):
    for col in ('Isolation Forest Score', 'LOF Score'):
        assert pd.api.types.is_numeric_dtype(result.records[col])
        assert np.isfinite(result.records[col].to_numpy()).all()
    assert result.records.loc[0, 'Feature 1'] is not None
    assert result.records.loc[227, 'Source Row'] == 228


def test_m09_scatter_data_sufficient_and_model_labels(result):
    assert 'Feature 1' in result.records and 'Feature 2' in result.records
    assert 'Isolation Forest Label' in result.records and 'LOF Label' in result.records
    assert len(result.records[['Feature 1', 'Feature 2']]) == 228


def test_m10_agreement_exactly_matches_predictions(result):
    df = result.records
    match = (df['Isolation Forest Label'] == df['LOF Label']).mean() * 100
    assert result.agreement_percent == pytest.approx(match)
    assert result.if_flagged == (df['Isolation Forest Label'] == 'Anomaly').sum()
    assert result.lof_flagged == (df['LOF Label'] == 'Anomaly').sum()
    assert 0 <= result.agreement_percent <= 100


def test_m11_csv_export_complete_even_when_visible_filtered(result):
    b = results_csv(result)
    recovered = pd.read_csv(BytesIO(b))
    assert len(recovered) == 228
    assert recovered['Source Row'].tolist() == list(range(1, 229))
    assert {'Isolation Forest Label', 'Isolation Forest Score', 'LOF Label', 'LOF Score'} <= set(recovered.columns)
    assert list(recovered['Segment']) == list(result.records['Segment'])


def test_s01_filter_is_reversible(result):
    out = filtered_records(result, 'Local Outlier Factor', True)
    assert len(out) == result.lof_flagged
    assert (out['LOF Label'] == 'Anomaly').all()
    assert len(filtered_records(result, 'Local Outlier Factor', False)) == 228


def test_s02_sensitivity_changes_for_both_models(reference):
    a = analyze(reference, ['Feature 1', 'Feature 2'], 0.05)
    b = analyze(reference, ['Feature 1', 'Feature 2'], 0.10)
    assert a.contamination == 0.05 and b.contamination == 0.10
    assert b.if_flagged >= a.if_flagged
    assert b.lof_flagged >= a.lof_flagged
    with pytest.raises(InputError, match='between 1% and 10%'):
        analyze(reference, ['Feature 1', 'Feature 2'], 0.3)


def test_s03_more_axes_can_be_selected(reference):
    r = analyze(reference, ['Feature 1', 'Feature 2', 'Feature 3'])
    assert all(c in r.records.columns for c in r.features)


def test_s04_summary_matches_screen(result):
    s = comparison_frame(result)
    assert len(s) == 2
    assert s['Flagged count'].tolist() == [result.if_flagged, result.lof_flagged]
    assert s['Agreement (%)'].tolist() == [round(result.agreement_percent, 1)] * 2


def test_w04_fr11_flagged_percentages_are_included_in_comparison(result):
    """The Week 04 initial FR-11 additionally asks for flagged-row percentages."""
    summary = comparison_frame(result)
    assert "Flagged (%)" in summary.columns
    assert summary["Flagged (%)"].tolist() == [
        round(result.if_flagged / len(result.records) * 100, 1),
        round(result.lof_flagged / len(result.records) * 100, 1),
    ]


def test_no_user_account_or_external_service_required(reference):
    result = analyze(reference, ['Feature 1', 'Feature 2'])
    assert len(result.records) == 228


def test_m09_plotly_two_models_have_correct_axis_names_and_all_records(result):
    from plots import make_anomaly_scatter
    for model in ('Isolation Forest', 'Local Outlier Factor'):
        fig = make_anomaly_scatter(result, model, 'Feature 1', 'Feature 2')
        assert fig.layout.xaxis.title.text == 'Feature 1'
        assert fig.layout.yaxis.title.text == 'Feature 2'
        assert sum(len(trace.x) for trace in fig.data) == 228
        assert {'Normal', 'Anomaly'} <= {trace.name for trace in fig.data}


def test_s03_plot_axis_choice_changes_coordinates(reference):
    from plots import make_anomaly_scatter
    result = analyze(reference, ['Feature 1', 'Feature 2', 'Feature 3'])
    first = make_anomaly_scatter(result, 'Local Outlier Factor', 'Feature 1', 'Feature 2')
    second = make_anomaly_scatter(result, 'Local Outlier Factor', 'Feature 3', 'Feature 2')
    assert first.layout.xaxis.title.text == 'Feature 1'
    assert second.layout.xaxis.title.text == 'Feature 3'
    assert list(first.data[0].x) != list(second.data[0].x)


def test_input_with_preexisting_analysis_columns_rejected(reference):
    frame = reference.copy()
    frame['LOF Score'] = 0.2
    with pytest.raises(InputError, match='analysis output columns'):
        prepare_features(frame, ['Feature 1', 'Feature 2'])


def test_m02_large_valid_2000_rows_10_features_scales_on_cpu(reference):
    frame = pd.concat([reference] * 9, ignore_index=True).iloc[:2000].copy()
    for i in range(4, 11):
        frame[f'Feature {i}'] = np.arange(len(frame), dtype=float) * (i + 1)
    features = [f'Feature {i}' for i in range(1, 11)]
    result = analyze(frame, features)
    assert len(result.records) == 2000
    assert result.if_flagged > 0 and result.lof_flagged > 0


def test_m05_m09_missing_values_are_plotted_after_median_imputation():
    """Every accepted row still has visible coordinates after the median fill."""
    from plots import make_anomaly_scatter
    frame = read_csv_bytes((ROOT / "missing_values_30.csv").read_bytes(), "missing_values_30.csv")
    result = analyze(frame, ["Feature 1", "Feature 2"])
    assert frame["Feature 1"].isna().sum() == 3
    assert frame["Feature 2"].isna().sum() == 2
    assert result.plot_values.isna().sum().sum() == 0
    assert result.records["Feature 1"].isna().sum() == 3  # preserve original input values
    fig = make_anomaly_scatter(result, "Isolation Forest", "Feature 1", "Feature 2")
    assert sum(len(trace.x) for trace in fig.data) == 30


def test_m05_m09_imputation_is_used_when_switching_plot_axis():
    from plots import make_anomaly_scatter
    frame = read_csv_bytes((ROOT / "missing_values_30.csv").read_bytes(), "missing_values_30.csv")
    result = analyze(frame, ["Feature 1", "Feature 2"])
    for model in ("Isolation Forest", "Local Outlier Factor"):
        fig = make_anomaly_scatter(result, model, "Feature 2", "Feature 1")
        assert sum(len(trace.x) for trace in fig.data) == 30
