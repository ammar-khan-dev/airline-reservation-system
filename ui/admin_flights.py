"""Manage Flights (admin): list, add, edit, change status, delete."""
from datetime import datetime

import pandas as pd
import streamlit as st

from services.flight_service import FlightService
from ui.helpers import (AIRPORTS, STATUSES, DATE_FORMAT, airport_label,
                        page_title, show_flash, flash)

CODES = list(AIRPORTS.keys())


def get_flights():
    try:
        return FlightService.get_all_flights()
    except ValueError as error:
        st.error(str(error))
        return []


def find_flight(flights, flight_id):
    for flight in flights:
        if flight.flight_id == flight_id:
            return flight
    return None


def datetime_input(label, key, default=None):
    # Two widgets (date + time) joined into "YYYY-MM-DD HH:MM"
    base = datetime.strptime(default, DATE_FORMAT) if default else datetime.now()
    col1, col2 = st.columns(2)
    day = col1.date_input(f"{label} date", base.date(), key=f"{key}_d")
    clock = col2.time_input(f"{label} time", base.time().replace(second=0, microsecond=0),
                            key=f"{key}_t")
    return f"{day} {clock.strftime('%H:%M')}"


# ---------- Tab 1: table ----------
def flight_row(flight):
    return {"Flight": flight.flight_id, "From": flight.origin, "To": flight.destination,
            "Departure": flight.departure, "Arrival": flight.arrival,
            "Base price": flight.base_price, "Status": flight.status,
            "Seats left": flight.available_count()}


def show_flight_table():
    flights = get_flights()
    if not flights:
        st.info("No flights yet.")
        return
    st.dataframe(pd.DataFrame([flight_row(f) for f in flights]))


# ---------- Tab 2: add ----------
def add_flight(data):
    if not data["flight_id"]:
        st.error("Please enter a flight ID.")
        return
    if data["origin"] == data["destination"]:
        st.error("Origin and destination must be different.")
        return
    if datetime.strptime(data["arrival"], DATE_FORMAT) <= datetime.strptime(data["departure"], DATE_FORMAT):
        st.error("Arrival must be after departure.")
        return
    try:
        FlightService.add_flight(
            flight_id=data["flight_id"], origin=data["origin"], destination=data["destination"],
            origin_city=AIRPORTS[data["origin"]], destination_city=AIRPORTS[data["destination"]],
            departure=data["departure"], arrival=data["arrival"],
            base_price=data["base_price"], status=data["status"])
    except ValueError as error:
        st.error(str(error))
        return
    flash(f"Flight {data['flight_id']} added.")
    st.rerun()


def show_add_form():
    with st.form("add_flight_form"):
        col1, col2, col3 = st.columns(3)
        flight_id = col1.text_input("Flight ID (example: SW901)").strip().upper()
        origin = col2.selectbox("From", CODES, format_func=airport_label)
        destination = col3.selectbox("To", CODES, index=4, format_func=airport_label)
        departure = datetime_input("Departure", "add_dep")
        arrival = datetime_input("Arrival", "add_arr")
        price = st.number_input("Base price (PKR)", 1000, 1000000, 50000, step=500)
        status = st.selectbox("Status", STATUSES)
        submitted = st.form_submit_button("Add flight", type="primary")
    if submitted:
        add_flight({"flight_id": flight_id, "origin": origin, "destination": destination,
                    "departure": departure, "arrival": arrival,
                    "base_price": int(price), "status": status})


# ---------- Tab 3: edit / status / delete ----------
def save_changes(flight_id, price, departure, arrival, status):
    try:
        FlightService.update_flight(flight_id, base_price=price, departure=departure,
                                    arrival=arrival, status=status)
    except ValueError as error:
        st.error(str(error))
        return
    flash(f"Flight {flight_id} updated.")
    st.rerun()


def show_edit_form(flight):
    fid = flight.flight_id
    with st.form(f"edit_form_{fid}"):
        price = st.number_input("Base price (PKR)", 1000, 1000000, int(flight.base_price), step=500)
        departure = datetime_input("Departure", f"edit_dep_{fid}", flight.departure)
        arrival = datetime_input("Arrival", f"edit_arr_{fid}", flight.arrival)
        status = st.selectbox("Status", STATUSES, index=STATUSES.index(flight.status))
        saved = st.form_submit_button("Save changes", type="primary")
    if saved:
        save_changes(fid, int(price), departure, arrival, status)


def delete_flight(flight_id):
    try:
        FlightService.delete_flight(flight_id)
    except ValueError as error:
        st.error(str(error))
        return
    flash(f"Flight {flight_id} deleted.")
    st.rerun()


def show_delete_box(flight):
    st.markdown("**Delete this flight**")
    sure = st.checkbox("Yes, I want to delete it", key=f"sure_{flight.flight_id}")
    if st.button("Delete flight", disabled=not sure, key=f"del_{flight.flight_id}"):
        delete_flight(flight.flight_id)


def show_edit_tools():
    flights = get_flights()
    if not flights:
        st.info("No flights to edit.")
        return
    chosen_id = st.selectbox("Choose a flight", [f.flight_id for f in flights])
    flight = find_flight(flights, chosen_id)
    show_edit_form(flight)
    show_delete_box(flight)


def render():
    page_title("Manage Flights", "Add, edit, delay, cancel or delete flights.")
    show_flash()
    tab_list, tab_add, tab_edit = st.tabs(["All flights", "Add flight", "Edit / Delete"])
    with tab_list:
        show_flight_table()
    with tab_add:
        show_add_form()
    with tab_edit:
        show_edit_tools()
