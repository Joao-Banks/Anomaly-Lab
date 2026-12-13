"""Dependency-free *simulated* Streamlit flow checks.

These do NOT replace opening the actual Streamlit app in the user's browser.
They verify app.py can orchestrate real analysis, plotting and CSV export.
"""
from __future__ import annotations

import runpy
import sys
import types
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]


class Stopped(Exception):
    """Raised to emulate st.stop without a Streamlit server."""


class FakeUpload:
    name = "demo_228.csv"

    def getvalue(self):
        return (ROOT / "data" / self.name).read_bytes()


class FakeStreamlit(types.ModuleType):
    def __init__(self, uploaded=True):
        super().__init__("streamlit")
        self.sidebar = self
        self.session_state = {}
        self.uploaded = FakeUpload() if uploaded else None
        self.metrics = []
        self.figures = []
        self.downloads = {}
        self.errors = []
        self.tables = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def set_page_config(self, **kwargs):
        return None

    def markdown(self, *args, **kwargs):
        return None

    def title(self, *args, **kwargs):
        return None

    def caption(self, *args, **kwargs):
        return None

    def write(self, *args, **kwargs):
        return None

    def header(self, *args, **kwargs):
        return None

    def info(self, *args, **kwargs):
        return None

    def success(self, *args, **kwargs):
        return None

    def error(self, msg, **kwargs):
        self.errors.append(str(msg))

    def warning(self, *args, **kwargs):
        return None

    def divider(self):
        return None

    def stop(self):
        raise Stopped()

    def file_uploader(self, *args, **kwargs):
        return self.uploaded

    def expander(self, *args, **kwargs):
        return self

    def spinner(self, *args, **kwargs):
        return self

    def dataframe(self, data, **kwargs):
        self.tables.append(data)

    def multiselect(self, *args, **kwargs):
        return kwargs["default"]

    def slider(self, *args, **kwargs):
        return kwargs["value"]

    def button(self, *args, **kwargs):
        assert not kwargs.get("disabled")
        return True

    def columns(self, count):
        return [self] * count

    def metric(self, label, value):
        self.metrics.append((label, value))

    def radio(self, label, options, **kwargs):
        return options[0]

    def selectbox(self, label, options, **kwargs):
        return options[kwargs.get("index", 0)]

    def plotly_chart(self, fig, **kwargs):
        self.figures.append(fig)

    def checkbox(self, *args, **kwargs):
        return False

    def download_button(self, label, data, file_name, **kwargs):
        self.downloads[file_name] = data


def run_fake_app(fake, monkeypatch):
    monkeypatch.setitem(sys.modules, "streamlit", fake)
    monkeypatch.syspath_prepend(str(ROOT))
    runpy.run_path(str(ROOT / "app.py"), run_name="__main__")


def test_simulated_ui_full_upload_analysis_plot_download(monkeypatch):
    fake = FakeStreamlit(uploaded=True)
    run_fake_app(fake, monkeypatch)
    assert len(fake.metrics) == 3
    assert "12 (5.3%)" in fake.metrics[0][1]
    assert "12 (5.3%)" in fake.metrics[1][1]
    assert fake.metrics[2][1] == "99.1%"
    assert len(fake.figures) == 1
    assert sum(len(trace.x) for trace in fake.figures[0].data) == 228
    annotated = pd.read_csv(__import__("io").BytesIO(fake.downloads["anomaly_analysis_results.csv"]))
    assert len(annotated) == 228
    summary = pd.read_csv(__import__("io").BytesIO(fake.downloads["anomaly_model_comparison.csv"]))
    assert len(summary) == 2
    assert fake.errors == []


def test_simulated_ui_prompts_to_upload_before_analysis(monkeypatch):
    fake = FakeStreamlit(uploaded=False)
    with pytest.raises(Stopped):
        run_fake_app(fake, monkeypatch)
    assert not fake.metrics


def test_simulated_ui_rejects_invalid_upload_without_crashing(monkeypatch):
    fake = FakeStreamlit(uploaded=True)
    fake.uploaded.name = "invalid_24_rows.csv"
    with pytest.raises(Stopped):
        run_fake_app(fake, monkeypatch)
    assert any("Dataset rejected" in error for error in fake.errors)
