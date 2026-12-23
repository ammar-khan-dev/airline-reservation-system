"""Book Flight page: 4 steps (seats, passengers, payment, e-ticket)."""
import streamlit as st

from services.flight_service import FlightService
from services.booking_service import BookingService
from services.payment_service import PaymentService
from utils.ticket_generator import generate_ticket_pdf
from ui.helpers import show_html, page_title, format_price, go_to, booking_html, route_text

MAX_SEATS = 6
STEP_NAMES = ["1. Seats", "2. Passengers", "3. Payment", "4. E-ticket"]
SEAT_COLUMN = {"A": 1, "B": 2, "C": 3, "D": 5, "E": 6, "F": 7}  # column 4 = aisle
PAYMENT_METHODS = ["Card", "Easypaisa", "JazzCash", "Cash"]


def reset_booking():
    st.session_state["selected_flight_id"] = None
    st.session_state["selected_seats"] = []
    st.session_state["booking_step"] = 1
    st.session_state["last_booking_id"] = None


def set_step(number):
    st.session_state["booking_step"] = number
    st.rerun()


def show_steps(current):
    parts = []
    for number, name in enumerate(STEP_NAMES, start=1):
        css = "active" if number == current else ("done" if number < current else "")
        parts.append(f'<div class="step {css}">{name}</div>')
    show_html(f'<div class="steps">{"".join(parts)}</div>')


def load_flight():
    flight_id = st.session_state["selected_flight_id"]
    if flight_id is None:
        st.info("No flight selected yet.")
        if st.button("Search flights"):
            go_to("Search Flights")
        return None
    try:
        flight = FlightService.get_flight(flight_id)
    except ValueError as error:
        st.error(str(error))
        return None
    if flight is None:
        st.error("This flight could not be found.")
    return flight


def load_booking():
    booking_id = st.session_state["last_booking_id"]
    try:
        booking = BookingService.get_booking(booking_id) if booking_id else None
    except ValueError as error:
        st.error(str(error))
        return None
    if booking is None:
        st.error("Booking not found. Please start again.")
    return booking


# ---------- Step 1: seats ----------
def toggle_seat(seat):
    seats = st.session_state["selected_seats"]
    if seat in seats:
        seats.remove(seat)
    elif len(seats) < MAX_SEATS:
        seats.append(seat)


def draw_seat_button(column, seat, taken, selected):
    if taken:
        column.button("✖", key=f"seat_{seat}", disabled=True)
    else:
        kind = "primary" if selected else "secondary"
        column.button(seat, key=f"seat_{seat}", type=kind,
                      on_click=toggle_seat, args=(seat,))


def draw_seat_map(flight):
    seats = flight.get_seats()  # dict like {"1A": None, "1B": "BK1001"}
    selected = st.session_state["selected_seats"]
    show_html('<div class="seat-legend">Light = available | Maroon = selected | ✖ = taken</div>')
    for row in range(1, 11):
        if row == 1:
            st.caption("Business class (price x 2.5)")
        if row == 3:
            st.caption("Economy class")
        columns = st.columns([0.7, 1, 1, 1, 0.6, 1, 1, 1])
        columns[0].markdown(f"**{row}**")
        for letter, position in SEAT_COLUMN.items():
            seat = f"{row}{letter}"
            taken = seats.get(seat) is not None
            draw_seat_button(columns[position], seat, taken, seat in selected)


def show_selected_price(flight, seats):
    try:
        total = BookingService.calculate_price(flight.flight_id, seats)
    except ValueError as error:
        st.error(str(error))
        return
    st.success(f"Seats: {', '.join(seats)}  |  Total: {format_price(total)}")


def step_seats(flight):
    show_html(f'<div class="card-text">Flight <b>{flight.flight_id}</b>: {route_text(flight)} '
              f'| {flight.departure}</div>')
    draw_seat_map(flight)
    seats = st.session_state["selected_seats"]
    if seats:
        show_selected_price(flight, seats)
    else:
        st.info(f"Click a seat to select it (up to {MAX_SEATS}).")
    left, right = st.columns(2)
    if left.button("← Back to results"):
        go_to("Search Flights")
    if right.button("Continue to passengers", type="primary", disabled=not seats):
        set_step(2)


# ---------- Step 2: passenger details ----------
def passenger_fields(seat):
    st.markdown(f"**Seat {seat}**")
    col1, col2, col3 = st.columns([3, 1, 2])
    name = col1.text_input("Full name", key=f"pname_{seat}")
    age = col2.number_input("Age", 0, 120, 25, key=f"page_{seat}")
    gender = col3.selectbox("Gender", ["Male", "Female", "Other"], key=f"pgender_{seat}")
    return {"name": name.strip(), "age": int(age), "gender": gender, "seat": seat}


def create_booking(flight, passengers):
    user = st.session_state["user"]
    try:
        booking = BookingService.create_booking(user.user_id, flight.flight_id, passengers)
    except ValueError as error:
        st.error(str(error))
        return
    st.session_state["last_booking_id"] = booking.booking_id
    set_step(3)


def step_passengers(flight):
    seats = st.session_state["selected_seats"]
    if not seats:
        set_step(1)
    with st.form("passenger_form"):
        passengers = [passenger_fields(seat) for seat in seats]
        submitted = st.form_submit_button("Continue to payment", type="primary")
    if st.button("← Back to seats"):
        set_step(1)
    if submitted:
        create_booking(flight, passengers)


# ---------- Step 3: payment ----------
def pay_booking(booking, method, card_number):
    try:
        PaymentService.pay(booking.booking_id, method, card_number)
    except ValueError as error:
        st.error(str(error))
        return
    set_step(4)


def cancel_current(booking):
    user = st.session_state["user"]
    try:
        BookingService.cancel_booking(booking.booking_id, user.user_id)
    except ValueError as error:
        st.error(str(error))
        return
    reset_booking()
    go_to("Search Flights")


def step_payment(flight):
    booking = load_booking()
    if booking is None:
        return
    show_html(booking_html(booking, flight))
    st.caption("Simulated payment: no real money moves and no real card is needed.")
    method = st.selectbox("Payment method", PAYMENT_METHODS)
    card_number = ""
    if method == "Card":
        card_number = st.text_input("Card number (16 digits, demo only)", max_chars=16)
    left, right = st.columns(2)
    if left.button("Cancel booking"):
        cancel_current(booking)
    if right.button(f"Pay {format_price(booking.total_price)}", type="primary"):
        pay_booking(booking, method, card_number)


# ---------- Step 4: e-ticket ----------
def step_ticket(flight):
    booking = load_booking()
    if booking is None:
        return
    st.success("Payment successful. Your booking is confirmed!")
    show_html(booking_html(booking, flight))
    try:
        pdf_bytes = generate_ticket_pdf(booking, flight)
    except ValueError as error:
        st.error(str(error))
        return
    st.download_button("Download e-ticket (PDF)", data=pdf_bytes,
                       file_name=f"{booking.booking_id}_ticket.pdf", mime="application/pdf")
    left, right = st.columns(2)
    if left.button("View my bookings"):
        reset_booking()
        go_to("My Bookings")
    if right.button("Book another flight"):
        reset_booking()
        go_to("Search Flights")


def render():
    page_title("Book Your Flight", "Four simple steps to your e-ticket.")
    flight = load_flight()
    if flight is None:
        return
    step = st.session_state["booking_step"]
    show_steps(step)
    if step == 1:
        step_seats(flight)
    elif step == 2:
        step_passengers(flight)
    elif step == 3:
        step_payment(flight)
    else:
        step_ticket(flight)
