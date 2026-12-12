import streamlit as st
import pandas as pd
#1
left, right = st.columns(2)
left.metric("Flagged Students", 2)
right.metric("Passed Students", 13)

#1b
st.set_page_config(page_title="Student Dashboard")

chart_data = pd.DataFrame(
    {"Score": [10, 45, 80]}, index=["CST1510", "CST1440", "CST1520"]
)
st.bar_chart(chart_data)

#1c
st.button("Click me", key="click_up")
st.button("Click me", key="click_down")

#2
import time
@st.cache_data
def slow_load(n):
    time.sleep(1)
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)
st.dataframe(df)

#topic
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Performance Dashboard")

@st.cache_data
def load_data():
    return pd.DataFrame({
        "name": ["Amy", "Ben", "Christina", "Diana", "Esha"],
        "module": ["CST1510"] * 5,
        "score": [85, 72, 90, 65, 78],
        "grade": ["A", "B", "A", "C", "B"],})

df = load_data()
with st.sidebar:
    st.title("Filters")
    score_minimum = st.slider("Minimum student score", 0, 100, 50)

students = df[df["score"] >= score_minimum]
flagged_count = len(students[students["grade"].isin(["C", "D", "F"])])

st.title("Student Performance")

left, right = st.columns(2)
left.metric("Students shown", len(students))
right.metric("Flagged students", flagged_count)

if flagged_count == 0:
    st.success("All shown students are passing.")
else:
    st.warning("Check on the flagged students.")

st.dataframe(students)