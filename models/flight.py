class Flight:
    ROW_COUNT = 10
    COLUMNS = ["A", "B", "C", "D", "E", "F"]
    BUSINESS_ROWS = 2          # rows 1 and 2 are Business
    BUSINESS_MULTIPLIER = 2.5  # Business seats cost 2.5 times more

    # CONSTRUCTOR
    def __init__(self, flight_id, origin, destination, origin_city, destination_city,
                 departure, arrival, base_price, status, seats=None):
        self.flight_id = flight_id
        self.origin = origin
        self.destination = destination
        self.origin_city = origin_city
        self.destination_city = destination_city
        self.departure = departure
        self.arrival = arrival
        self.base_price = base_price
        self.status = status
        # If no seats are given, make 60 empty seats
        if seats is None or len(seats) == 0:
            seats = self.make_empty_seats()
        # ENCAPSULATION: seats are private, used only through the methods below
        self.__seats = seats

    def make_empty_seats(self):
        seats = {}
        for row in range(1, self.ROW_COUNT + 1):
            for column in self.COLUMNS:
                seats[str(row) + column] = None   # None means the seat is free
        return seats

    def get_seats(self):
        # Return a copy so outside code cannot change the private seats
        return dict(self.__seats)

    def is_seat_available(self, seat):
        return seat in self.__seats and self.__seats[seat] is None

    def book_seat(self, seat, booking_id):
        if seat not in self.__seats:
            raise ValueError("Seat " + str(seat) + " does not exist.")
        if self.__seats[seat] is not None:
            raise ValueError("Seat " + str(seat) + " is already taken.")
        self.__seats[seat] = booking_id

    def release_seat(self, seat):
        if seat in self.__seats:
            self.__seats[seat] = None

    def available_count(self):
        count = 0
        for owner in self.__seats.values():
            if owner is None:
                count += 1
        return count

    def seat_price(self, seat):
        if seat not in self.__seats:
            raise ValueError("Seat " + str(seat) + " does not exist.")
        row = int(seat[:-1])   # "3C" -> 3
        if row <= self.BUSINESS_ROWS:
            return float(self.base_price) * self.BUSINESS_MULTIPLIER
        return float(self.base_price)

    def to_dict(self):
        return {
            "flight_id": self.flight_id,
            "origin": self.origin,
            "destination": self.destination,
            "origin_city": self.origin_city,
            "destination_city": self.destination_city,
            "departure": self.departure,
            "arrival": self.arrival,
            "base_price": self.base_price,
            "status": self.status,
            "seats": dict(self.__seats),
        }

    @classmethod
    def from_dict(cls, d):
        return cls(d["flight_id"], d["origin"], d["destination"],
                   d["origin_city"], d["destination_city"],
                   d["departure"], d["arrival"], d["base_price"],
                   d["status"], d.get("seats"))
