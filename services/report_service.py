import pandas as pd

from services.storage import load_json


class ReportService:
    BOOKING_COLUMNS = ["booking_id", "user_id", "flight_id", "passengers",
                       "total_price", "status", "payment_id", "booked_at"]

    @staticmethod
    def dashboard_stats():
        flights = load_json("flights.json")
        bookings = load_json("bookings.json")
        payments = load_json("payments.json")

        # Bookings and passengers count only bookings that are not cancelled
        active = [b for b in bookings if b["status"] != "Cancelled"]
        passenger_count = 0
        for booking in active:
            passenger_count += len(booking["passengers"])

        # Revenue counts only Paid payments (refunded money is not revenue)
        revenue = 0
        for payment in payments:
            if payment["status"] == "Paid":
                revenue += payment["amount"]

        return {
            "total_flights": len(flights),
            "total_passengers": passenger_count,
            "total_bookings": len(active),
            "total_revenue": revenue,
        }

    @staticmethod
    def bookings_dataframe():
        rows = []
        for b in load_json("bookings.json"):
            rows.append([b["booking_id"], b["user_id"], b["flight_id"],
                         len(b["passengers"]), b["total_price"], b["status"],
                         b.get("payment_id"), b["booked_at"]])
        return pd.DataFrame(rows, columns=ReportService.BOOKING_COLUMNS)

    @staticmethod
    def paid_rows():
        # One row for each Paid payment: flight_id, date, revenue
        flight_of_booking = {}
        for b in load_json("bookings.json"):
            flight_of_booking[b["booking_id"]] = b["flight_id"]
        rows = []
        for p in load_json("payments.json"):
            if p["status"] == "Paid":
                rows.append([flight_of_booking.get(p["booking_id"], "Unknown"),
                             p["paid_at"][:10], p["amount"]])
        return pd.DataFrame(rows, columns=["flight_id", "date", "revenue"])

    @staticmethod
    def revenue_by_flight():
        df = ReportService.paid_rows()
        if df.empty:
            return pd.DataFrame(columns=["flight_id", "revenue"])
        result = df.groupby("flight_id", as_index=False)["revenue"].sum()
        return result.sort_values("revenue", ascending=False)

    @staticmethod
    def revenue_by_day():
        df = ReportService.paid_rows()
        if df.empty:
            return pd.DataFrame(columns=["date", "revenue"])
        result = df.groupby("date", as_index=False)["revenue"].sum()
        return result.sort_values("date")

    @staticmethod
    def bookings_by_status():
        counts = {"Pending": 0, "Confirmed": 0, "Cancelled": 0}
        for b in load_json("bookings.json"):
            counts[b["status"]] += 1
        rows = []
        for status in counts:
            rows.append([status, counts[status]])
        return pd.DataFrame(rows, columns=["status", "count"])
