class Booking:

    # CONSTRUCTOR
    def __init__(self, booking_id, user_id, flight_id, passengers, total_price,
                 status, payment_id, booked_at):
        self.booking_id = booking_id
        self.user_id = user_id
        self.flight_id = flight_id
        self.passengers = passengers   # list of dicts: name, age, gender, seat
        self.total_price = total_price
        self.status = status           # Pending, Confirmed or Cancelled
        self.payment_id = payment_id
        self.booked_at = booked_at

    def cancel(self):
        self.status = "Cancelled"

    def to_dict(self):
        return {
            "booking_id": self.booking_id,
            "user_id": self.user_id,
            "flight_id": self.flight_id,
            "passengers": list(self.passengers),
            "total_price": self.total_price,
            "status": self.status,
            "payment_id": self.payment_id,
            "booked_at": self.booked_at,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["booking_id"], d["user_id"], d["flight_id"],
                   d["passengers"], d["total_price"], d["status"],
                   d.get("payment_id"), d["booked_at"])
