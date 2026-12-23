"""My Bookings page: list, cancel and download tickets."""
import streamlit as st

from services.flight_service import FlightService
from services.booking_service import BookingService
from utils.ticket_generator import generate_ticket_pdf
from ui.helpers import page_title, show_html, show_flash, flash, go_to, open_booking, booking_html


def cancel(booking):
    user = st.session_state["user"]
    try:
        BookingService.cancel_booking(booking.booking_id, user.user_id)
    except ValueError as error:
        st.error(str(error))
        return
    flash(f"Booking {booking.booking_id} cancelled. Any payment has been refunded.")
    st.rerun()


def show_buttons(booking, flight):
    col1, col2, col3 = st.columns(3)
    if booking.status == "Confirmed" and flight is not None:
        col1.download_button("Download ticket (PDF)", data=generate_ticket_pdf(booking, flight),
                             file_name=f"{booking.booking_id}_ticket.pdf",
                             mime="application/pdf", key=f"pdf_{booking.booking_id}")
    if booking.status == "Pending":
        if col2.button("Pay now", type="primary", key=f"pay_{booking.booking_id}"):
            open_booking(booking.flight_id, step=3, booking_id=booking.booking_id)
    if booking.status != "Cancelled":
        if col3.button("Cancel booking", key=f"cancel_{booking.booking_id}"):
            cancel(booking)


def show_booking(booking):
    try:
        flight = FlightService.get_flight(booking.flight_id)
    except ValueError:
        flight = None
    with st.container(border=True):
        show_html(booking_html(booking, flight))
        show_buttons(booking, flight)


def render():
    page_title("My Bookings", "All your trips in one place.")
    show_flash()
    user = st.session_state["user"]
    try:
        bookings = BookingService.get_user_bookings(user.user_id)
    except ValueError as error:
        st.error(str(error))
        return
    if not bookings:
        st.info("You have no bookings yet.")
        if st.button("Search flights", type="primary"):
            go_to("Search Flights")
        return
    for booking in reversed(bookings):  # newest first
        show_booking(booking)
