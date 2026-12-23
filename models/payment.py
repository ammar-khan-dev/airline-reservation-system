class Payment:

    # CONSTRUCTOR
    def __init__(self, payment_id, booking_id, amount, method, status, paid_at):
        self.payment_id = payment_id
        self.booking_id = booking_id
        self.amount = amount
        self.method = method     # Card, Easypaisa, JazzCash or Cash
        self.status = status     # Paid or Refunded
        self.paid_at = paid_at

    def to_dict(self):
        return {
            "payment_id": self.payment_id,
            "booking_id": self.booking_id,
            "amount": self.amount,
            "method": self.method,
            "status": self.status,
            "paid_at": self.paid_at,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["payment_id"], d["booking_id"], d["amount"],
                   d["method"], d["status"], d["paid_at"])
