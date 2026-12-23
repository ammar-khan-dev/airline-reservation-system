import hashlib
from abc import ABC, abstractmethod


# ABSTRACTION: User is an abstract class. We cannot create a User directly.
class User(ABC):

    # CONSTRUCTOR: sets up the data of every user
    def __init__(self, user_id, name, email, password_hash, phone, role, created_at):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.role = role
        self.created_at = created_at
        # ENCAPSULATION: the password hash is private (hidden from outside code)
        self.__password_hash = password_hash

    def check_password(self, plain):
        # Hash the typed password and compare it with the stored hash
        hashed = hashlib.sha256(plain.encode("utf-8")).hexdigest()
        return hashed == self.__password_hash

    # ABSTRACTION: every child class must write its own version
    @abstractmethod
    def dashboard_options(self):
        pass

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "password_hash": self.__password_hash,
            "phone": self.phone,
            "role": self.role,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, d):
        # If called as User.from_dict, pick the right child class from the role
        if cls is User:
            if d["role"] == "admin":
                cls = Admin
            else:
                cls = Passenger
        return cls(d["user_id"], d["name"], d["email"], d["password_hash"],
                   d.get("phone", ""), d["role"], d["created_at"])


# INHERITANCE: Passenger is a child of User
class Passenger(User):

    # POLYMORPHISM: same method name as Admin, but different result
    def dashboard_options(self):
        return ["Home", "Search Flights", "My Bookings", "Logout"]


# INHERITANCE: Admin is also a child of User
class Admin(User):

    # POLYMORPHISM: same method name as Passenger, but different result
    def dashboard_options(self):
        return ["Home", "Admin Dashboard", "Manage Flights", "Reports", "Logout"]
