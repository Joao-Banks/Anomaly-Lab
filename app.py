"""CSE 499 Senior Project — Anomaly Detection and Analysis System.

Run from this folder:  python -m streamlit run app.py
All analysis is local; no account, server or cloud service required.
"""
from __future__ import annotations

import hashlib

import streamlit as st

from plots import make_anomaly_scatter
from anomaly_core import (
    DEFAULT_CONTAMINATION, InputError, analyze, comparison_frame,
    filtered_records, read_csv_bytes, results_csv, usable_numeric_columns,
)

st.set_page_config(page_title="Anomaly Lab | CSE 499", page_icon="🔎", layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1250px; padding-top: 2rem;}
h1, h2, h3 {letter-spacing:-.025em;}
[data-testid="stMetricValue"] {font-size:2rem;}
</style>
""", unsafe_allow_html=True)

st.title("🔎 Anomaly Lab")
st.caption("CSE 499 Senior Project • Unsupervised anomaly detection • Isolation Forest + Local Outlier Factor")
st.write("Upload a small CSV dataset, choose numerical features, and compare which observations two models consider unusual. The data stays on your local computer.")

with st.sidebar:
    st.header("1 · Dataset")
    uploaded = st.file_uploader("Upload a CSV", type=["csv"], help="UTF-8, comma-delimited, header row, maximum 5 MB")
    st.caption("Supported: 25–2,000 rows; at least two numerical columns; no GPU required.")

if uploaded is None:
    st.info("**Start here:** Upload `data/demo_228.csv` from the included project folder. Then select features and choose Run Analysis.")
    st.markdown("**What you can demonstrate:** validation, preview, median filling, both detectors, model agreement, interactive scatter plot, and CSV export.")
    st.stop()

content = uploaded.getvalue()
try:
    frame = read_csv_bytes(content, uploaded.name)
except InputError as exc:
    st.error(f"**Dataset rejected:** {exc}")
    st.stop()

st.success(f"Loaded **{uploaded.name}** — {len(frame):,} rows × {len(frame.columns):,} columns")
with st.expander("Dataset preview (first 10 rows)", expanded=True):
    st.dataframe(frame.head(10), width="stretch", hide_index=True)

numeric = usable_numeric_columns(frame)
with st.sidebar:
    st.divider()
    st.header("2 · Analysis settings")
    selected = st.multiselect(
        "Numerical features (2–10)", options=numeric,
        default=numeric[:2], help="Text columns are excluded. Missing numerical values are filled with the column median.",
    )
    sensitivity = st.slider("Expected anomalies (%)", min_value=1, max_value=10, value=int(DEFAULT_CONTAMINATION * 100), step=1)
    st.caption("Sensitivity is passed to BOTH models. Default: 5%.")
    invalid = not 2 <= len(selected) <= 10
    run = st.button("▶ Run Analysis", type="primary", disabled=invalid, width="stretch")
    if invalid:
        st.warning("Select between 2 and 10 numerical features to enable analysis.")

# Signature prevents showing stale predictions after changing file/columns/sensitivity.
signature = (hashlib.sha256(content).hexdigest(), tuple(selected), sensitivity)
if run:
    try:
        with st.spinner("Running both models on your CPU..."):
            current = analyze(frame, selected, contamination=sensitivity / 100.0)
        st.session_state["analysis"] = current
        st.session_state["analysis_signature"] = signature
    except InputError as exc:
        st.error(f"**Cannot analyze this selection:** {exc}")
        st.stop()

result = st.session_state.get("analysis") if st.session_state.get("analysis_signature") == signature else None
if result is None:
    st.info("Choose your numerical features and click **Run Analysis**. If you changed a setting, rerun to refresh the results.")
    st.stop()

st.divider()
st.header("3 · Model comparison")
a, b, c = st.columns(3)
total_records = len(result.records)
a.metric("Isolation Forest · flagged", f"{result.if_flagged:,} ({result.if_flagged / total_records * 100:.1f}%)")
b.metric("Local Outlier Factor · flagged", f"{result.lof_flagged:,} ({result.lof_flagged / total_records * 100:.1f}%)")
c.metric("Prediction agreement", f"{result.agreement_percent:.1f}%")
st.caption("**Agreement is not accuracy.** Both models are unsupervised; without trusted ground-truth labels we cannot claim a correct-detection percentage.")

with st.expander("Data preparation & model settings", expanded=False):
    st.write("Missing values filled using each column's median:")
    st.dataframe([{"Feature": name, "Values filled": count} for name, count in result.fill_counts.items()], hide_index=True, width="stretch")
    st.write(f"Features used: {', '.join(result.features)}. Both models use the same standardized numerical records and **{sensitivity}%** sensitivity. Isolation Forest uses 100 trees (seed 42); LOF uses 20 neighbors (or rows − 1).")

st.header("4 · Anomaly visualization")
plot_model = st.radio("Show results for", ["Isolation Forest", "Local Outlier Factor"], horizontal=True)
with st.expander("Plot axis choices · stretch feature", expanded=True):
    x_axis = st.selectbox("X axis", result.features, index=0)
    y_axis = st.selectbox("Y axis", result.features, index=1 if len(result.features) > 1 else 0)
if x_axis == y_axis:
    st.warning("Choose two different features for a two-dimensional scatter plot.")
else:
    fig = make_anomaly_scatter(result, plot_model, x_axis, y_axis)
    st.plotly_chart(fig, width="stretch")
st.caption("The scatter plot shows the two selected axes only. Models use **all** selected numerical features. Scores are model-specific and their raw scales must not be compared directly.")

st.header("5 · Row-level results")
only_flagged = st.checkbox("Show flagged rows only (stretch feature)", value=False)
visible = filtered_records(result, plot_model, only_flagged)
st.write(f"Displaying **{len(visible):,}** of **{len(result.records):,}** analyzed rows.")
st.dataframe(visible, width="stretch", hide_index=True)

st.header("6 · Export")
left, right = st.columns(2)
with left:
    st.download_button(
        "⬇ Download complete annotated dataset (.csv)",
        data=results_csv(result), file_name="anomaly_analysis_results.csv", mime="text/csv",
        width="stretch",
    )
with right:
    st.download_button(
        "⬇ Download model comparison (.csv) · stretch",
        data=comparison_frame(result).to_csv(index=False).encode("utf-8"),
        file_name="anomaly_model_comparison.csv", mime="text/csv",
        width="stretch",
    )
st.caption("Downloads are generated in memory. No analysis is automatically uploaded to a remote service or saved to a database.")
