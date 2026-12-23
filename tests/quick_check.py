import os
import sys
import tempfile

# Make the project folder importable
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from services import storage
storage.DATA_FOLDER = tempfile.mkdtemp()   # use a temporary data folder, real data is safe

from services.auth_service import AuthService
from services.flight_service import FlightService
from services.booking_service import BookingService
from services.payment_service import PaymentService
from services.report_service import ReportService
from utils.ticket_generator import generate_ticket_pdf

state = {}
passengers = [
    {"name": "Ali Khan", "age": 30, "gender": "Male", "seat": "1A"},   # Business
    {"name": "Sara Khan", "age": 28, "gender": "Female", "seat": "3C"},  # Economy
]


def step_seed():
    AuthService.ensure_default_admin()
    FlightService.seed_flights_if_empty()
    flights = FlightService.get_all_flights()
    state["flight"] = flights[0]
    return len(flights) >= 30


def step_register():
    user = AuthService.register("Test User", "test@example.com", "secret1", "03001234567")
    state["user"] = user
    return user.role == "passenger" and user.dashboard_options()[0] == "Home"


def step_login():
    user = AuthService.login("test@example.com", "secret1")
    try:
        AuthService.login("test@example.com", "wrong-password")
        return False          # wrong password must fail
    except ValueError:
        pass
    admin = AuthService.login("admin@skyward.com", "admin123")
    return user.user_id == state["user"].user_id and admin.role == "admin"


def step_search():
    flight = state["flight"]
    found = FlightService.search_flights(flight.origin, flight.destination, flight.departure[:10])
    ids = [f.flight_id for f in found]
    return flight.flight_id in ids


def step_book():
    flight = state["flight"]
    booking = BookingService.create_booking(state["user"].user_id, flight.flight_id, passengers)
    state["booking"] = booking
    expected = flight.base_price * 2.5 + flight.base_price
    saved_flight = FlightService.get_flight(flight.flight_id)
    return (booking.status == "Pending"
            and abs(booking.total_price - expected) < 0.01
            and not saved_flight.is_seat_available("1A")
            and not saved_flight.is_seat_available("3C"))


def step_taken_seat():
    try:
        BookingService.create_booking(state["user"].user_id, state["flight"].flight_id, passengers)
        return False          # a taken seat must be refused
    except ValueError:
        return True


def step_pay():
    booking = state["booking"]
    payment = PaymentService.pay(booking.booking_id, "Card", "4111111111111111")
    saved = BookingService.get_booking(booking.booking_id)
    return payment.status == "Paid" and saved.status == "Confirmed"


def step_reports():
    stats = ReportService.dashboard_stats()
    return (abs(stats["total_revenue"] - state["booking"].total_price) < 0.01
            and stats["total_bookings"] == 1
            and stats["total_passengers"] == 2)


def step_pdf():
    booking = BookingService.get_booking(state["booking"].booking_id)
    flight = FlightService.get_flight(state["flight"].flight_id)
    data = generate_ticket_pdf(booking, flight)
    return data[:4] == b"%PDF"


def step_delete_blocked():
    try:
        FlightService.delete_flight(state["flight"].flight_id)
        return False          # flight with a Confirmed booking must not be deleted
    except ValueError:
        return True


def step_cancel():
    booking = state["booking"]
    cancelled = BookingService.cancel_booking(booking.booking_id, state["user"].user_id)
    flight = FlightService.get_flight(state["flight"].flight_id)
    payment = PaymentService.get_payment(booking.booking_id)
    return (cancelled.status == "Cancelled"
            and flight.is_seat_available("1A")
            and flight.is_seat_available("3C")
            and payment.status == "Refunded")


def step_delete_allowed():
    FlightService.delete_flight(state["flight"].flight_id)
    return FlightService.get_flight(state["flight"].flight_id) is None


steps = [
    ("Seed admin and flights", step_seed),
    ("Register user", step_register),
    ("Login (right and wrong password)", step_login),
    ("Search flight", step_search),
    ("Book seats (Business + Economy price)", step_book),
    ("Taken seat is refused", step_taken_seat),
    ("Pay booking", step_pay),
    ("Dashboard stats", step_reports),
    ("Generate ticket PDF", step_pdf),
    ("Delete flight with active booking is blocked", step_delete_blocked),
    ("Cancel booking (seats freed, payment refunded)", step_cancel),
    ("Delete flight after cancel works", step_delete_allowed),
]

for name, function in steps:
    try:
        result = function()
        print(("OK   - " if result else "FAIL - ") + name)
    except Exception as error:
        print("FAIL - " + name + " -> " + str(error))
