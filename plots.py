"""Plotly visualizations, kept independent from Streamlit for repeatable tests."""
from __future__ import annotations

import plotly.express as px

from anomaly_core import Analysis, InputError


def make_anomaly_scatter(analysis: Analysis, model: str, x_axis: str, y_axis: str):
    """M09/S03: plot the selected model using selected numeric feature axes."""
    if model not in ('Isolation Forest', 'Local Outlier Factor'):
        raise InputError('Choose Isolation Forest or Local Outlier Factor.')
    if x_axis == y_axis or x_axis not in analysis.features or y_axis not in analysis.features:
        raise InputError('Choose two different features that were used in the analysis.')
    label = 'Isolation Forest Label' if model == 'Isolation Forest' else 'LOF Label'
    # Plot median-filled values, not the raw CSV columns: records with missing
    # selected features must still appear once in the chart after imputation.
    plot_frame = analysis.plot_values[[x_axis, y_axis]].copy()
    plot_frame["Source Row"] = analysis.records["Source Row"].to_numpy()
    plot_frame[label] = analysis.records[label].to_numpy()
    fig = px.scatter(
        plot_frame, x=x_axis, y=y_axis, color=label,
        hover_data=['Source Row'],
        color_discrete_map={'Normal': '#16a6a3', 'Anomaly': '#f59c50'},
        category_orders={label: ['Normal', 'Anomaly']},
        title=f'{model} — flagged vs. normal observations',
        opacity=0.78,
    )
    fig.update_traces(marker=dict(size=9, line=dict(width=0.6, color='#0e2238')))
    fig.update_layout(height=460, legend_title_text='Classification')
    return fig
