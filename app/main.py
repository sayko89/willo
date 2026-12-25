"""Streamlit demo: load time series -> anomaly / forecast -> chart.

Run from the project root:  streamlit run app/main.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data import LABEL_COL, load_sample, load_timeseries, points_per_day  # noqa: E402
from src.model import (backtest_mae, classification_scores,  # noqa: E402
                       detect_anomalies, detect_anomalies_multi, forecast)

ALL_COLS = "All columns (max score)"

st.set_page_config(page_title="Water AI Demo", layout="wide")
st.title("Water AI Hackathon — Demo")

# ---- 1. Data ----
with st.sidebar:
    st.header("1. Data")
    source = st.radio("Source", ["Sample (synthetic)", "Upload file"])
    upload = None
    if source == "Upload file":
        upload = st.file_uploader("CSV or XLSX", type=["csv", "xlsx", "xls"])

try:
    if upload is not None:
        df = load_timeseries(upload, name=upload.name)
    else:
        df = load_sample()
except ValueError as e:
    st.error(str(e))
    st.stop()

if upload is None and source == "Upload file":
    st.info("No file uploaded; showing sample data.")

value_cols = [c for c in df.columns if c != LABEL_COL]
if not value_cols:
    st.error("No numeric column found.")
    st.stop()

ppd = points_per_day(df.index)

with st.sidebar:
    st.header("2. Model")
    mode = st.radio("Task", ["Anomaly detection", "Forecast"])
    options = ([ALL_COLS] if mode == "Anomaly detection" and len(value_cols) > 1 else []) + value_cols
    col = st.selectbox("Column", options)
    season = st.number_input("Season length (points; default = 1 day)", 1,
                             max(1, len(df) // 2), min(ppd, max(1, len(df) // 2)))
    if mode == "Anomaly detection":
        threshold = st.slider("Threshold (robust z)", 1.0, 10.0, 4.0, 0.5)
        smooth = st.slider("Score smoothing (points)", 1, 24, 4)
    else:
        horizon = st.slider("Horizon (points)", 1, max(2, 7 * ppd), min(ppd, 7 * ppd))

c1, c2, c3 = st.columns(3)
c1.metric("Rows", f"{len(df):,}")
c2.metric("Start", str(df.index.min().date()))
c3.metric("End", str(df.index.max().date()))

# ---- 2. Model + 3. Chart ----
fig = go.Figure()
if mode == "Anomaly detection":
    if col == ALL_COLS:
        res = detect_anomalies_multi(df[value_cols], season=int(season),
                                     threshold=threshold, smooth=smooth)
        flagged = res[res["is_anomaly"]]
        fig.add_scatter(x=res.index, y=res["score"], name="max score", mode="lines")
        fig.add_hline(y=threshold, line_dash="dot", annotation_text="threshold")
        fig.add_scatter(x=flagged.index, y=flagged["score"], name="anomaly", mode="markers",
                        marker=dict(size=7, symbol="x"), text=flagged["driver"],
                        hovertemplate="%{x}<br>score %{y:.1f}<br>column: %{text}")
    else:
        res = detect_anomalies(df[col].dropna(), season=int(season),
                               threshold=threshold, smooth=smooth)
        flagged = res[res["is_anomaly"]]
        fig.add_scatter(x=res.index, y=res["value"], name=col, mode="lines")
        fig.add_scatter(x=res.index, y=res["expected"], name="expected", mode="lines",
                        line=dict(dash="dash"))
        fig.add_scatter(x=flagged.index, y=flagged["value"], name="anomaly", mode="markers",
                        marker=dict(size=7, symbol="x"))
    st.write(f"Flagged points: **{len(flagged)}**")
    if LABEL_COL in df.columns:
        scores = classification_scores(df.loc[res.index, LABEL_COL], res["is_anomaly"])
        m1, m2, m3 = st.columns(3)
        m1.metric("Precision", f"{scores['precision']:.2f}")
        m2.metric("Recall", f"{scores['recall']:.2f}")
        m3.metric("F1", f"{scores['f1']:.2f}")
else:
    series = df[col].dropna()
    if len(series) < 2 * season:
        st.error("The series must be at least twice the selected season length.")
        st.stop()
    fc = forecast(series, horizon=horizon, season=int(season))
    fig.add_scatter(x=series.index, y=series, name=col, mode="lines")
    fig.add_scatter(x=fc.index, y=fc, name="forecast", mode="lines", line=dict(dash="dash"))
    if len(series) > horizon + 2 * season:
        bt = backtest_mae(series, horizon=horizon, season=int(season))
        m1, m2 = st.columns(2)
        m1.metric("Backtest MAE (seasonal)", f"{bt['mae_seasonal']:.3f}")
        m2.metric("Backtest MAE (last value)", f"{bt['mae_last_value']:.3f}")

fig.update_layout(height=480, margin=dict(l=10, r=10, t=30, b=10), hovermode="x unified")
st.plotly_chart(fig, width="stretch")

with st.expander("Raw data"):
    st.dataframe(df.tail(200))
