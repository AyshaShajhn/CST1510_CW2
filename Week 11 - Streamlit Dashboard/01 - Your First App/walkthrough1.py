"""streamlit run Topic1_challenge.py"""
import streamlit as st

st.header("Dua Counter App")
name = st.text_input("Your name")


if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Click me"):
    st.session_state.count += 1

st.write(f"hello {name}, you have made dua {st.session_state.count} times, keep making dua and stay positive!")

