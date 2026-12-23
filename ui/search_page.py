"""Search Flights page: search form and result cards."""
from datetime import date, datetime

import streamlit as st

from services.flight_service import FlightService
from ui.helpers import (AIRPORTS, airport_label, show_html, page_title, format_price,
                        flight_duration, status_badge, open_booking)

CODES = list(AIRPORTS.keys())


def prefill_date(saved):
    try:
        day = datetime.strptime(saved.get("date", ""), "%Y-%m-%d").date()
    except ValueError:
        return date.today()
    return max(day, date.today())


def search_form(saved):
    # Widgets start with the values saved from the Home page
    with st.form("search_form"):
        col1, col2, col3 = st.columns(3)
        origin = col1.selectbox("From", CODES, format_func=airport_label,
                                index=CODES.index(saved.get("origin", "LHE")))
        destination = col2.selectbox("To", CODES, format_func=airport_label,
                                     index=CODES.index(saved.get("destination", "DXB")))
        day = col3.date_input("Date", prefill_date(saved), min_value=date.today())
        submitted = st.form_submit_button("Search", type="primary")
    return submitted, {"origin": origin, "destination": destination, "date": str(day)}


def start_booking(flight):
    if st.session_state["user"] is None:
        st.session_state["login_notice"] = "Please log in to book a flight."
        st.session_state["page"] = "Login"
        st.rerun()
    open_booking(flight.flight_id)


def show_flight_card(flight):
    dep_date, dep_time = flight.departure.split(" ")
    arr_time = flight.arrival.split(" ")[1]
    duration = flight_duration(flight.departure, flight.arrival)
    show_html(f"""
    <div class="flight-card">
      <div>
        <div class="card-tag">{flight.flight_id}</div>
        <div class="fc-route">{flight.origin_city} ({flight.origin}) → {flight.destination_city} ({flight.destination})</div>
        <div class="card-text">{dep_date}</div>
      </div>
      <div>
        <span class="fc-time">{dep_time}</span> → <span class="fc-time">{arr_time}</span>
        <div class="card-text">{duration}</div>
      </div>
      <div>
        {status_badge(flight.status)}
        <div class="card-price">From {format_price(flight.base_price)}</div>
        <div class="card-text">{flight.available_count()} seats left</div>
      </div>
    </div>
    """)
    sold_out = flight.status == "Cancelled" or flight.available_count() == 0
    if st.button("Book", key=f"book_{flight.flight_id}", type="primary", disabled=sold_out):
        start_booking(flight)


def show_results(query):
    if query["origin"] == query["destination"]:
        st.warning("Please choose two different airports.")
        return
    try:
        flights = FlightService.search_flights(query["origin"], query["destination"], query["date"])
    except ValueError as error:
        st.error(str(error))
        return
    if not flights:
        st.info("No flights found for this route and date. Try another date.")
        return
    st.write(f"**{len(flights)}** flight(s) found")
    for flight in flights:
        show_flight_card(flight)


def render():
    page_title("Search Flights", "Find your next journey on our demo timetable.")
    saved = st.session_state.get("search_prefill") or {}
    submitted, query = search_form(saved)
    if submitted:
        st.session_state["search_prefill"] = query
    if submitted or saved:
        show_results(query)
