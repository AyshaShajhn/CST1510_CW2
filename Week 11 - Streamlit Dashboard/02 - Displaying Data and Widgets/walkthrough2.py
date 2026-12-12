import streamlit as st
import pandas as pd

#1
df = pd.DataFrame({
    "name" : ["Amy", "Ben", "Christina", "Diana", "Esha"],
    "module" : ["CST1510", "CST1510", "CST1510", "CST1510", "CST1510"],
    "score" : [85, 72, 90, 65, 78],
    "grade" : ["A", "B", "A", "C", "B"]
})

st.title("Student Performance")

st.dataframe(df)

#2
flagged_count = len(df[df["grade"].isin(["C", "D", "F"])])

st.metric("Flagged Students", flagged_count, delta=0)

if flagged_count == 0:
    st.success(f"All students are passing. Flagged count: {flagged_count}")
else:
    st.warning(f"Check on the flagged students. Flagged count: {flagged_count}")

#3
threshold = st.slider("Minimum score", 0, 100, 50)
above_threshold = df[df["score"] >= threshold]

st.write(f"Students with scores above {threshold}: {len(above_threshold)}")
st.dataframe(above_threshold)

#4
name = st.text_input("Student name:")

student  = df[df["name"].str.lower() == name.lower()]
st.dataframe(student)

#5
df2 = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

st.title("Sales") 

cities = sorted(df2["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df2[df2["city"].isin(chosen) & (df2["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])
    total_sales = filtered.groupby("city")["sales"].sum()
    st.bar_chart(total_sales)

#6
box = st.selectbox("Choose a city", cities)
slider = st.slider("Choose a minimum sales value", 0, 30, 10)
matched = df2[(df2["city"] == box) & (df2["sales"] >= slider)]

st.metric("Rows shown", len(matched))
st.dataframe(matched)