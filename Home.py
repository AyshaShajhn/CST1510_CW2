"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run Home.py
"""

import streamlit as st
from pathlib import Path

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out, require_login
from app_model.users import get_user, login_user, register_user
from app_model.records import get_all_records, load_csv

st.set_page_config(page_title="📺 WatchNext", layout="wide")
init_session()

conn = connect_database()
create_user_table(conn)

st.title("📺 WatchNext")
st.subheader("Welcome to WatchNext!")
st.write("Discover your next favourite series✨")
st.divider()


if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    try:
        df = get_all_records(conn)
    except Exception as error:
        if "no such table: records" not in str(error):
            raise

        csv_path = Path(__file__).parent / "DATA" / "raw.csv"

        if not csv_path.exists():
            st.error("TV show dataset not found.")
            st.stop()

        load_csv(conn, csv_path)
        df = get_all_records(conn)
    df = get_all_records(conn)

# Display statistics
    if not df.empty:
        st.subheader("🎬 WatchNext Dashboard")

        genres = df["genres"].dropna().str.split(", ").explode()
        genres = genres[genres != ""]
        total_genres = len(set(genres))

        col1, col2, col3 = st.columns(3)

        col1.metric("📺 Total Shows", len(df))
        col2.metric("⭐ Average Rating", f"{df['rating'].mean():.1f}/10")
        col3.metric("🎭 Genres", total_genres)
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")

    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()