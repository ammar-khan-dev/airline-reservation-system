from datetime import datetime, timedelta

from models.flight import Flight
from services.storage import load_json, save_json


class FlightService:
    FILE = "flights.json"
    STATUSES = ["On Time", "Delayed", "Cancelled"]
    TIME_FORMAT = "%Y-%m-%d %H:%M"

    AIRPORT_CITIES = {
        "LHE": "Lahore", "KHI": "Karachi", "ISB": "Islamabad", "DOH": "Doha",
        "DXB": "Dubai", "LHR": "London", "JFK": "New York", "NRT": "Tokyo",
        "BKK": "Bangkok", "LIS": "Lisbon", "CPT": "Cape Town",
    }

    # Seed routes: (origin, destination, base_price in PKR, hours of flight)
    SEED_ROUTES = [
        ("LHE", "DXB", 45000, 3), ("KHI", "DXB", 42000, 2),
        ("ISB", "DXB", 46000, 3), ("LHE", "DOH", 52000, 4),
        ("KHI", "DOH", 50000, 3), ("ISB", "DOH", 54000, 4),
        ("LHE", "LHR", 190000, 9), ("ISB", "LHR", 185000, 9),
        ("KHI", "LHR", 195000, 9), ("DOH", "JFK", 250000, 13),
        ("DOH", "NRT", 210000, 10), ("LHE", "BKK", 65000, 5),
        ("DOH", "LIS", 160000, 8), ("KHI", "CPT", 175000, 10),
        # Routes used by the Home page destination cards
        ("LHE", "LIS", 185000, 10), ("LHE", "NRT", 210000, 9),
        ("LHE", "CPT", 195000, 12), ("LHE", "JFK", 230000, 14),
    ]
    SEED_TIMES = ["06:30", "09:15", "13:45", "18:20", "22:10"]

    # ---------- reading ----------

    @staticmethod
    def get_all_flights():
        flights = []
        for item in load_json(FlightService.FILE):
            flights.append(Flight.from_dict(item))
        return flights

    @staticmethod
    def get_flight(flight_id):
        for flight in FlightService.get_all_flights():
            if flight.flight_id == flight_id:
                return flight
        return None

    @staticmethod
    def get_departure(flight):
        return flight.departure

    @staticmethod
    def search_flights(origin, destination, date):
        origin = origin.strip().upper()
        destination = destination.strip().upper()
        results = []
        for flight in FlightService.get_all_flights():
            if flight.status == "Cancelled":
                continue   # hide cancelled flights
            if flight.origin != origin or flight.destination != destination:
                continue
            if flight.departure.startswith(date):   # empty date matches all days
                results.append(flight)
        results.sort(key=FlightService.get_departure)
        return results

    # ---------- saving ----------

    @staticmethod
    def save_all(flights):
        data = []
        for flight in flights:
            data.append(flight.to_dict())
        save_json(FlightService.FILE, data)

    @staticmethod
    def save_flight(flight):
        # Replace the saved flight that has the same id
        flights = FlightService.get_all_flights()
        for index in range(len(flights)):
            if flights[index].flight_id == flight.flight_id:
                flights[index] = flight
        FlightService.save_all(flights)

    # ---------- checks ----------

    @staticmethod
    def check_times(departure, arrival):
        try:
            dep = datetime.strptime(departure, FlightService.TIME_FORMAT)
            arr = datetime.strptime(arrival, FlightService.TIME_FORMAT)
        except ValueError:
            raise ValueError("Date and time must look like YYYY-MM-DD HH:MM.")
        if arr <= dep:
            raise ValueError("Arrival must be after departure.")

    @staticmethod
    def check_price(base_price):
        try:
            price = float(base_price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a number.")
        if price <= 0:
            raise ValueError("Price must be more than zero.")
        return price

    @staticmethod
    def check_status(status):
        if status not in FlightService.STATUSES:
            raise ValueError("Status must be On Time, Delayed or Cancelled.")

    # ---------- admin actions ----------

    @staticmethod
    def add_flight(flight_id, origin, destination, origin_city, destination_city,
                   departure, arrival, base_price, status="On Time"):
        flight_id = flight_id.strip().upper()
        if flight_id == "":
            raise ValueError("Please enter a flight id.")
        origin = origin.strip().upper()
        destination = destination.strip().upper()
        if origin == "" or destination == "":
            raise ValueError("Please enter origin and destination codes.")
        if origin == destination:
            raise ValueError("Origin and destination must be different.")
        price = FlightService.check_price(base_price)
        FlightService.check_status(status)
        FlightService.check_times(departure, arrival)

        if origin_city.strip() == "":
            origin_city = FlightService.AIRPORT_CITIES.get(origin, origin)
        if destination_city.strip() == "":
            destination_city = FlightService.AIRPORT_CITIES.get(destination, destination)

        if FlightService.get_flight(flight_id) is not None:
            raise ValueError("This flight id already exists.")

        saved = load_json(FlightService.FILE)
        flight = Flight(flight_id, origin, destination, origin_city,
                        destination_city, departure, arrival, price, status)
        saved.append(flight.to_dict())
        save_json(FlightService.FILE, saved)
        return flight

    @staticmethod
    def update_flight(flight_id, **fields):
        flight = FlightService.get_flight(flight_id)
        if flight is None:
            raise ValueError("Flight not found.")

        allowed = ["origin", "destination", "origin_city", "destination_city",
                   "departure", "arrival", "base_price", "status"]
        for name in fields:
            if name not in allowed:
                raise ValueError("You cannot change '" + name + "'.")

        # Check the new values before changing anything
        if "origin" in fields:
            fields["origin"] = fields["origin"].strip().upper()
        if "destination" in fields:
            fields["destination"] = fields["destination"].strip().upper()
        new_origin = fields.get("origin", flight.origin)
        new_destination = fields.get("destination", flight.destination)
        if new_origin == new_destination:
            raise ValueError("Origin and destination must be different.")
        if "base_price" in fields:
            fields["base_price"] = FlightService.check_price(fields["base_price"])
        if "status" in fields:
            FlightService.check_status(fields["status"])
        FlightService.check_times(fields.get("departure", flight.departure),
                                  fields.get("arrival", flight.arrival))

        for name in fields:
            setattr(flight, name, fields[name])
        FlightService.save_flight(flight)
        return flight

    @staticmethod
    def delete_flight(flight_id):
        flight = FlightService.get_flight(flight_id)
        if flight is None:
            raise ValueError("Flight not found.")
        # Rule: do not delete a flight that has Pending or Confirmed bookings
        for booking in load_json("bookings.json"):
            if booking["flight_id"] == flight_id and booking["status"] in ["Pending", "Confirmed"]:
                raise ValueError("Cannot delete: this flight has active bookings.")
        remaining = []
        for item in FlightService.get_all_flights():
            if item.flight_id != flight_id:
                remaining.append(item)
        FlightService.save_all(remaining)

    @staticmethod
    def set_status(flight_id, status):
        FlightService.check_status(status)
        flight = FlightService.get_flight(flight_id)
        if flight is None:
            raise ValueError("Flight not found.")
        flight.status = status
        FlightService.save_flight(flight)
        return flight

    # ---------- seed data ----------

    @staticmethod
    def make_seed_flight(number, day, route, time_text):
        origin, destination, price, hours = route
        departure = datetime.strptime(day.strftime("%Y-%m-%d") + " " + time_text,
                                      FlightService.TIME_FORMAT)
        arrival = departure + timedelta(hours=hours)
        status = "On Time"
        if number % 10 == 0:
            status = "Delayed"   # a few delayed flights for the demo
        return Flight("SW" + str(number), origin, destination,
                      FlightService.AIRPORT_CITIES[origin],
                      FlightService.AIRPORT_CITIES[destination],
                      departure.strftime(FlightService.TIME_FORMAT),
                      arrival.strftime(FlightService.TIME_FORMAT),
                      price, status)

    @staticmethod
    def seed_flights_if_empty():
        if len(load_json(FlightService.FILE)) > 0:
            return
        flights = []
        number = 101
        tomorrow = datetime.now() + timedelta(days=1)
        route_count = len(FlightService.SEED_ROUTES)
        for day_index in range(30):
            day = tomorrow + timedelta(days=day_index)
            for index in range(route_count):   # every route flies once each day
                route = FlightService.SEED_ROUTES[index]
                time_text = FlightService.SEED_TIMES[(day_index + index) % 5]
                flights.append(FlightService.make_seed_flight(number, day, route, time_text))
                number += 1
        FlightService.save_all(flights)
