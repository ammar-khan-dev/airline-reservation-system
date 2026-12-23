from models.payment import Payment
from services.storage import load_json, save_json, next_id, current_time_text
from utils.validators import is_valid_card


class PaymentService:
    FILE = "payments.json"
    METHODS = ["Card", "Easypaisa", "JazzCash", "Cash"]

    @staticmethod
    def find_booking_item(bookings, booking_id):
        # Returns the booking dictionary from the list (or None)
        for item in bookings:
            if item["booking_id"] == booking_id:
                return item
        return None

    @staticmethod
    def pay(booking_id, method, card_number=""):
        # Simulated payment: no real money, the card number is never saved
        if method not in PaymentService.METHODS:
            raise ValueError("Please choose a valid payment method.")

        bookings = load_json("bookings.json")
        booking_item = PaymentService.find_booking_item(bookings, booking_id)
        if booking_item is None:
            raise ValueError("Booking not found.")
        if booking_item["status"] != "Pending":
            raise ValueError("This booking cannot be paid (status: " + booking_item["status"] + ").")
        if method == "Card" and not is_valid_card(card_number):
            raise ValueError("Card number must be 16 digits.")

        payments = load_json(PaymentService.FILE)
        payment_id = next_id("PAY", payments, "payment_id", 1001)
        payment = Payment(payment_id, booking_id, booking_item["total_price"],
                          method, "Paid", current_time_text())
        payments.append(payment.to_dict())
        save_json(PaymentService.FILE, payments)

        # The booking is now confirmed
        booking_item["status"] = "Confirmed"
        booking_item["payment_id"] = payment_id
        save_json("bookings.json", bookings)
        return payment

    @staticmethod
    def refund(booking_id):
        payments = load_json(PaymentService.FILE)
        for item in payments:
            if item["booking_id"] == booking_id and item["status"] == "Paid":
                item["status"] = "Refunded"
                save_json(PaymentService.FILE, payments)
                return Payment.from_dict(item)
        raise ValueError("No paid payment found for this booking.")

    @staticmethod
    def get_payment(booking_id):
        found = None
        for item in load_json(PaymentService.FILE):
            if item["booking_id"] == booking_id:
                found = Payment.from_dict(item)
        return found
