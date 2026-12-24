from pathlib import Path

import pandas as pd
import streamlit as st

from app_model.consoles import CyberAnalysis
from app_model.session import require_login

st.set_page_config(page_title="Cyber Console", layout="wide")
require_login()

st.title("🛡️ Cyber Threat Monitor")
st.caption("Monitor security events and assess potential threats.")
st.divider()

# Load data
path = Path(__file__).resolve().parents[1] / "DATA" / "cyber_security_3590.csv"

if not path.exists():
    st.warning("Please add cyber_security_3590.csv to the DATA folder.")
    st.stop()

df = pd.read_csv(path)
event = st.selectbox("Select an event type", ["All"] + sorted(df["Event_Type"].unique().tolist()))

if event != "All":
    df = df[df["Event_Type"] == event]

# Create an object
cyber = CyberAnalysis(df)

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("📋 Total Security Logs", cyber.total_logs())
col2.metric("🔴 Active Incidents", cyber.active_incidents())

average = cyber.average_response()
if df["Response_Time_ms"].dropna().empty:
    col3.metric("⏱️ Avg Response", "N/A")
else:
    col3.metric("⏱️ Avg Response", f"{average:.1f} ms")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Threat Severity")
    st.bar_chart(cyber.severity_counts())

with right:
    st.subheader("Event Types")
    st.bar_chart(cyber.event_counts())

# Explore logs
st.divider()
st.subheader("📋 Explore Security Logs")

severity = st.selectbox(
    "Select severity",
    ["All", "Low", "Medium", "High", "Critical"]
)

if severity != "All":
    df = df[df["Severity"] == severity]

st.caption(f"Showing {len(df)} logs")
st.dataframe(df, hide_index=True)
