import streamlit as st
import bcrypt

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "users" not in st.session_state:
    st.session_state.users = {}

if not st.session_state.logged_in:
    with st.form("register_form"):
        st.title("Register")
        new_username = st.text_input("Username")
        new_password = st.text_input("Password", type="password")
        register_submitted = st.form_submit_button("Register")

    if register_submitted:
        if new_username in st.session_state.users:
            st.warning("Username already exists.")
        elif not new_username or not new_password:
            st.warning("Please enter both username and password.")
        else:
            hashed_password = bcrypt.hashpw(new_password.encode("utf-8"), bcrypt.gensalt())
            st.session_state.users[new_username] = hashed_password
            st.success(f"User {new_username} registered successfully.")

    with st.form("login_form"):
        st.title("Log in")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        hashed_password = st.session_state.users.get(username)
        if hashed_password and bcrypt.checkpw(password.encode("utf-8"), hashed_password):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.warning("Incorrect username or password.")
else:
    st.success("You are logged in.")
    st.write("This is the protected message.")
    st.stop()