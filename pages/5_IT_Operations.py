from pathlib import Path

import pandas as pd
import streamlit as st

from app_model.consoles import OperationsAnalysis
from app_model.session import require_login

st.set_page_config(page_title="IT Operations", layout="wide")
require_login()

st.title("🖥️ IT Operations Console")
st.caption("Monitor service performance and availability.")
st.divider()

# Load data
path = Path(__file__).resolve().parents[1] / "DATA" / "it_operations.csv"

if not path.exists():
    st.warning("Please add it_operations.csv to the DATA folder.")
    st.stop()

df = pd.read_csv(path)

service = st.selectbox("Select a service",["All"] + sorted(df["service"].unique().tolist()))

if service != "All":
    df = df[df["service"] == service]

# Create an object
operations = OperationsAnalysis(df)

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("📋 Total Readings", operations.total_readings())
col2.metric("🔴 Unavailable Readings", operations.down_readings())

average = operations.average_response()
if df["response_ms"].dropna().empty:
    col3.metric("⏱️ Avg Response", "N/A")
else:
    col3.metric("⏱️ Avg Response", f"{average:.1f} ms")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Service Status")
    st.bar_chart(operations.status_counts())

with right:
    st.subheader("Response Time by Service")
    st.bar_chart(operations.response_by_service())

st.subheader("📊 Resource Usage")

usage = df.groupby("service")[["cpu_percent", "memory_percent"]].mean()

st.bar_chart(usage)

# Explore readings
st.divider()
st.subheader("📋 Explore Service Readings")

status = st.selectbox("Filter by status",["All", "Healthy", "Degraded", "Down"])

if status != "All":
    df = df[df["status"] == status]

st.caption(f"Showing {len(df)} readings")
st.dataframe(df, hide_index=True)