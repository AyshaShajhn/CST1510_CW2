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
df.insert(0, "Record_ID", range(1, len(df) + 1))

event = st.selectbox(
    "Select an event type",
    ["All"] + sorted(df["Event_Type"].unique().tolist())
)

if event != "All":
    df = df[df["Event_Type"] == event]

# Create an object
cyber = CyberAnalysis(df)

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("📋 Total Security Logs", cyber.total_logs())
col2.metric("🔴 Active Incidents", cyber.active_incidents())

average = cyber.average_response()
col3.metric(
    "⏱️ Avg Response",
    f"{average:.1f} ms" if pd.notna(average) else "N/A"
)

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

# Assess a log
st.divider()
st.subheader("🔍 Assess a Security Log")

record_id = st.selectbox("Select record ID", df["Record_ID"])

if st.button("Assess Incident", disabled=df.empty):
    row = df[df["Record_ID"] == record_id].iloc[0]

    if row["Status"] == "Active Incident" or row["Severity"] == "Critical":
        st.error("Escalate now: isolate the device and review related logs.")
    elif row["Status"] == "Suspicious" or row["Severity"] == "High":
        st.warning("Investigate: check other activity from this source IP.")
    else:
        st.success("Normal: continue routine monitoring.")