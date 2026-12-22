"""
pages/1_Show_Explorer.py - Week 11: look at the data, search it and sort it.
"""

from pathlib import Path
import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.show import ShowFilter
from app_model.records import count_records, get_all_records
from app_model.session import require_login
from fetch_data import clean_summary

st.set_page_config(page_title="Show Explorer", layout="wide")
require_login()

st.title("🔍 Show Explorer")
st.caption("Explore TV shows by genre, language and rating")
st.divider()
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

if "summary" not in df.columns:
    path = Path(__file__).resolve().parents[1] / "DATA" / "raw.csv"
    descriptions = pd.read_csv(path)
    df = df.merge(descriptions[["id", "summary"]], on="id", how="left")

def reset_filters():
    for key in list(st.session_state.keys()):
        if key.startswith(("explorer_genre_", "explorer_type_", "explorer_language_")):
            st.session_state[key] = False

    st.session_state["explorer_search"] = ""
    st.session_state["explorer_rating"] = 0.0


st.button("🔄 Reset Filters", on_click=reset_filters)

# search
search = st.text_input("🔍 Search for a TV show", key="explorer_search")
# Checkbox function
def checkboxes(options, prefix):
    selected = []

    for option in options:
        if st.checkbox(option, key="explorer_" + prefix + option):
            selected.append(option)

    return selected

# Get genres, types and languages
genres = df["genres"].dropna().str.split(", ").explode()
genres = genres[genres != ""]

types = df["type"].dropna().unique()
languages = df["language"].dropna().unique()

# Show checkboxes
with st.expander("🎭 Genres"):
    selected_genres = checkboxes(sorted(set(genres)), "genre_")

with st.expander("🎬 Show Type"):
    selected_types = checkboxes(sorted(types), "type_")

with st.expander("🌍 Language"):
    selected_languages = checkboxes(sorted(languages), "language_")

# Rating filter
min_rating = st.slider("⭐ Minimum rating", 0.0, 10.0, 0.0, 0.5, key="explorer_rating")

# Apply the selected filters
show_filter = ShowFilter(df)

df = show_filter.apply(search, selected_genres ,selected_types ,selected_languages ,min_rating)

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)

st.divider()
st.subheader("🍿 The Plot")

if not df.empty:
    df["summary"] = df["summary"].fillna("No description available.")
    name = st.selectbox("Choose a show", df["name"].unique())
    show = df[df["name"] == name].iloc[0]

    st.subheader(name)
    st.caption(f"⭐ {show['rating']}/10 · {show['genres']}")
    st.write(clean_summary(show["summary"]))

conn.close()
