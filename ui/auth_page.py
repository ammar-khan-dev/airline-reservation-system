"""Login and Register pages."""
import streamlit as st

from services.auth_service import AuthService
from ui.helpers import page_title, go_to


def finish_login(user):
    st.session_state["user"] = user
    if user.role == "admin":
        go_to("Admin Dashboard")
    go_to("Search Flights")


def do_login(email, password):
    try:
        user = AuthService.login(email.strip(), password)
    except ValueError as error:
        st.error(str(error))
        return
    finish_login(user)


def do_register(name, email, phone, password, confirm):
    if password != confirm:
        st.error("Passwords do not match.")
        return
    try:
        user = AuthService.register(name.strip(), email.strip(), password, phone.strip())
    except ValueError as error:
        st.error(str(error))
        return
    finish_login(user)


def show_login():
    page_title("Welcome back", "Log in to book flights and manage your trips.")
    notice = st.session_state.pop("login_notice", None)
    if notice:
        st.info(notice)
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in", type="primary")
    st.caption("Demo admin: admin@skyward.com / admin123")
    if submitted:
        do_login(email, password)


def show_register():
    page_title("Create your account", "It takes less than a minute.")
    with st.form("register_form"):
        name = st.text_input("Full name")
        email = st.text_input("Email")
        phone = st.text_input("Phone (optional)")
        password = st.text_input("Password (min 6 characters)", type="password")
        confirm = st.text_input("Confirm password", type="password")
        submitted = st.form_submit_button("Register", type="primary")
    if submitted:
        do_register(name, email, phone, password, confirm)


def render(mode="Login"):
    _, middle, _ = st.columns([1, 2, 1])
    with middle:
        if mode == "Register":
            show_register()
        else:
            show_login()
