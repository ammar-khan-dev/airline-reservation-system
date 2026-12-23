"""Skyward Airways - Streamlit entry point (navigation and routing)."""
import streamlit as st

from services.auth_service import AuthService
from services.flight_service import FlightService
from ui import (home, auth_page, search_page, booking_page, my_bookings,
                admin_dashboard, admin_flights, reports_page)
from ui.helpers import DISCLAIMER, init_state, go_to
from ui.styles import inject_css

st.set_page_config(page_title="Skyward Airways", page_icon="✈️", layout="wide")

GUEST_PAGES = ["Home", "Login", "Register", "Search Flights"]
ADMIN_PAGES = ["Admin Dashboard", "Manage Flights", "Reports"]
LOGIN_PAGES = ["My Bookings", "Book Flight"]


def setup_once():
    # Create the default admin and demo flights one time per session
    if "setup_done" in st.session_state:
        return
    try:
        AuthService.ensure_default_admin()
        FlightService.seed_flights_if_empty()
    except ValueError as error:
        st.error(str(error))
    st.session_state["setup_done"] = True


def nav_options():
    user = st.session_state["user"]
    if user is None:
        return GUEST_PAGES
    return user.dashboard_options()  # Polymorphism: Passenger and Admin differ


def handle_nav(option):
    if option == "Logout":
        st.session_state["user"] = None
        booking_page.reset_booking()
        go_to("Home")
    go_to(option)


def show_sidebar():
    user = st.session_state["user"]
    st.sidebar.markdown('<div class="side-brand">✈ Skyward Airways</div>',
                        unsafe_allow_html=True)
    if user is not None:
        st.sidebar.caption(f"Signed in as {user.name} ({user.role})")
    for option in nav_options():
        label = f"▸ {option}" if option == st.session_state["page"] else option
        if st.sidebar.button(label, key=f"nav_{option}"):
            handle_nav(option)
    st.sidebar.caption(DISCLAIMER)


def check_access(page):
    user = st.session_state["user"]
    if page in ADMIN_PAGES and (user is None or user.role != "admin"):
        st.error("This page is for administrators only.")
        return False
    if page in LOGIN_PAGES and user is None:
        st.warning("Please log in to continue.")
        return False
    return True


def route(page):
    if not check_access(page):
        return
    if page == "Home":
        home.render()
    elif page == "Login":
        auth_page.render("Login")
    elif page == "Register":
        auth_page.render("Register")
    elif page == "Search Flights":
        search_page.render()
    elif page == "Book Flight":
        booking_page.render()
    elif page == "My Bookings":
        my_bookings.render()
    elif page == "Admin Dashboard":
        admin_dashboard.render()
    elif page == "Manage Flights":
        admin_flights.render()
    elif page == "Reports":
        reports_page.render()


def main():
    init_state()
    setup_once()
    inject_css()
    show_sidebar()
    route(st.session_state["page"])


main()
