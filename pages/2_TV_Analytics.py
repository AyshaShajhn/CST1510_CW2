"""
pages/2_TV_Analytics.py - Week 11: numbers and charts about the data.
"""
#which category has the highest average?

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.show import ShowFilter, ShowAnalysis

st.set_page_config(page_title="TV Analytics", layout="wide")
require_login()

st.title("📊 TV Analytics")
st.caption("Explore ratings, genres and premiere trends")
st.divider()
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Dashboard filters
show_type = st.sidebar.selectbox("Show type",["All"] + sorted(df["type"].dropna().unique()))
min_rating = st.sidebar.slider("Minimum rating", 0.0, 10.0, 0.0, 0.5)
types = [] if show_type == "All" else [show_type]

# Apply filters using your class
show_filter = ShowFilter(df)
df = show_filter.apply("", [], types, [], min_rating)

if df.empty:
    st.warning("No shows match these filters.")
    st.stop()

# Create an analysis object
analysis = ShowAnalysis(df)

# Statistics
c1, c2, c3 = st.columns(3)

c1.metric("📺 Total Shows", len(df))
c2.metric("⭐ Average Rating", f"{df['rating'].mean():.1f}/10")
c3.metric("🏆 Highest Rating", df["rating"].max())

# Dashboard tabs
ratings, genres, trends = st.tabs(["⭐ Ratings", "🎭 Genres", "📅 Trends"])

with ratings:
    st.subheader("Average Rating by Show Type")
    st.bar_chart(analysis.average_by_type())

    st.subheader("Top Rated Shows")
    top_shows = df.nlargest(10, "rating")
    st.dataframe(top_shows[["name", "rating", "genres"]],hide_index=True)

with genres:
    st.subheader("Top 10 Genres")
    st.bar_chart(analysis.popular_genres())

with trends:
    st.subheader("Shows by Premiere Year")
    st.line_chart(analysis.shows_by_year())
