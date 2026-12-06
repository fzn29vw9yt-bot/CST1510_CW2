import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="CST1510 Data App", layout="wide")
init_session()

conn = connect_database()
create_user_table(conn)

st.title("CST1510 Data App")

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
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
          if not username.strip() or not password:
             st.error("Please enter both username and password.")
        else:
            try:
                ok, message = login_user(conn, username.strip(), password)

                if ok:
                  user = get_user(conn, username.strip())
                  log_in(user[1], user[3])
                  st.rerun()
                else:
                 st.error(message)

            except Exception:
             st.error("An unexpected error occurred during login.")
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
      if not new_name.strip():
        st.error("Username cannot be empty.")
    elif len(new_password) < 8:
        st.error("Password must contain at least 8 characters.")
    elif new_password != confirm:
        st.error("The two passwords do not match.")
    else:
        try:
            ok, message = register_user(conn, new_name.strip(), new_password)

            if ok:
                st.success(message)
            else:
                st.error(message)

        except Exception:
            st.error("An unexpected error occurred during registration.")

conn.close()