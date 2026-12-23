from models.booking import Booking
from services.flight_service import FlightService
from services.payment_service import PaymentService
from services.storage import load_json, save_json, next_id, current_time_text


class BookingService:
    FILE = "bookings.json"

    @staticmethod
    def calculate_price(flight_id, seats):
        flight = FlightService.get_flight(flight_id)
        if flight is None:
            raise ValueError("Flight not found.")
        total = 0.0
        for seat in seats:
            total += flight.seat_price(seat)
        return total

    @staticmethod
    def clean_passengers(passengers):
        # Check every passenger and return a clean copy of the list
        if len(passengers) == 0:
            raise ValueError("Please add at least one passenger.")
        cleaned = []
        for p in passengers:
            name = str(p.get("name", "")).strip()
            gender = str(p.get("gender", "")).strip()
            seat = str(p.get("seat", "")).strip().upper()
            if name == "":
                raise ValueError("Every passenger needs a name.")
            if gender == "":
                raise ValueError("Every passenger needs a gender.")
            if seat == "":
                raise ValueError("Every passenger needs a seat.")
            try:
                age = int(p.get("age"))
            except (TypeError, ValueError):
                raise ValueError("Passenger age must be a number.")
            if age < 0 or age > 120:
                raise ValueError("Passenger age must be between 0 and 120.")
            cleaned.append({"name": name, "age": age, "gender": gender, "seat": seat})
        return cleaned

    @staticmethod
    def check_seats(flight, seats):
        # Rule: never allow a seat that does not exist, is repeated or is taken
        if len(set(seats)) != len(seats):
            raise ValueError("You selected the same seat twice.")
        all_seats = flight.get_seats()
        for seat in seats:
            if seat not in all_seats:
                raise ValueError("Seat " + seat + " does not exist.")
            if not flight.is_seat_available(seat):
                raise ValueError("Seat " + seat + " is already taken.")

    @staticmethod
    def create_booking(user_id, flight_id, passengers):
        flight = FlightService.get_flight(flight_id)
        if flight is None:
            raise ValueError("Flight not found.")
        if flight.status == "Cancelled":
            raise ValueError("This flight is cancelled.")

        passengers = BookingService.clean_passengers(passengers)
        seats = []
        for p in passengers:
            seats.append(p["seat"])
        BookingService.check_seats(flight, seats)

        bookings = load_json(BookingService.FILE)
        booking_id = next_id("BK", bookings, "booking_id", 1001)
        total = BookingService.calculate_price(flight_id, seats)

        # Mark the seats as taken, then save the flight
        for seat in seats:
            flight.book_seat(seat, booking_id)
        FlightService.save_flight(flight)

        booking = Booking(booking_id, user_id, flight_id, passengers, total,
                          "Pending", None, current_time_text())
        bookings.append(booking.to_dict())
        save_json(BookingService.FILE, bookings)
        return booking

    @staticmethod
    def get_user_bookings(user_id):
        result = []
        for booking in BookingService.get_all_bookings():
            if booking.user_id == user_id:
                result.append(booking)
        return result

    @staticmethod
    def get_booking(booking_id):
        for booking in BookingService.get_all_bookings():
            if booking.booking_id == booking_id:
                return booking
        return None

    @staticmethod
    def get_all_bookings():
        bookings = []
        for item in load_json(BookingService.FILE):
            bookings.append(Booking.from_dict(item))
        return bookings

    @staticmethod
    def save_booking(booking):
        # Replace the saved booking that has the same id
        bookings = BookingService.get_all_bookings()
        for index in range(len(bookings)):
            if bookings[index].booking_id == booking.booking_id:
                bookings[index] = booking
        data = []
        for item in bookings:
            data.append(item.to_dict())
        save_json(BookingService.FILE, data)

    @staticmethod
    def can_cancel(booking, user_id):
        # The owner can cancel. An admin can cancel too.
        if booking.user_id == user_id:
            return True
        for item in load_json("users.json"):
            if item["user_id"] == user_id and item["role"] == "admin":
                return True
        return False

    @staticmethod
    def release_seats(booking):
        flight = FlightService.get_flight(booking.flight_id)
        if flight is None:
            return
        seats = flight.get_seats()
        for p in booking.passengers:
            # Only free the seat if this booking really owns it
            if seats.get(p["seat"]) == booking.booking_id:
                flight.release_seat(p["seat"])
        FlightService.save_flight(flight)

    @staticmethod
    def cancel_booking(booking_id, user_id):
        booking = BookingService.get_booking(booking_id)
        if booking is None:
            raise ValueError("Booking not found.")
        if not BookingService.can_cancel(booking, user_id):
            raise ValueError("You can only cancel your own bookings.")
        if booking.status == "Cancelled":
            raise ValueError("This booking is already cancelled.")

        # Refund if it was paid
        payment = PaymentService.get_payment(booking_id)
        if payment is not None and payment.status == "Paid":
            PaymentService.refund(booking_id)

        BookingService.release_seats(booking)   # seats become free again
        booking.cancel()
        BookingService.save_booking(booking)
        return booking
