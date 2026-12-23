import hashlib

from models.user import User, Passenger, Admin
from services.storage import load_json, save_json, next_id, current_time_text
from utils.validators import is_valid_email, is_valid_password, is_valid_phone


class AuthService:
    FILE = "users.json"

    @staticmethod
    def hash_password(plain):
        return hashlib.sha256(plain.encode("utf-8")).hexdigest()

    @staticmethod
    def register(name, email, password, phone=""):
        name = name.strip()
        email = email.strip().lower()
        if name == "":
            raise ValueError("Please enter your name.")
        if not is_valid_email(email):
            raise ValueError("Please enter a valid email address.")
        if not is_valid_password(password):
            raise ValueError("Password must be at least 6 characters.")
        if phone != "" and not is_valid_phone(phone):
            raise ValueError("Please enter a valid phone number.")

        users = load_json(AuthService.FILE)
        for item in users:
            if item["email"].lower() == email:
                raise ValueError("This email is already registered.")

        user_id = next_id("U", users, "user_id", 1001)
        passenger = Passenger(user_id, name, email,
                              AuthService.hash_password(password),
                              phone, "passenger", current_time_text())
        users.append(passenger.to_dict())
        save_json(AuthService.FILE, users)
        return passenger

    @staticmethod
    def login(email, password):
        email = email.strip().lower()
        for item in load_json(AuthService.FILE):
            if item["email"].lower() == email:
                user = User.from_dict(item)
                if user.check_password(password):
                    return user
        raise ValueError("Wrong email or password.")

    @staticmethod
    def ensure_default_admin():
        users = load_json(AuthService.FILE)
        for item in users:
            if item["email"] == "admin@skyward.com":
                return
        user_id = next_id("U", users, "user_id", 1001)
        admin = Admin(user_id, "Skyward Admin", "admin@skyward.com",
                      AuthService.hash_password("admin123"),
                      "", "admin", current_time_text())
        users.append(admin.to_dict())
        save_json(AuthService.FILE, users)
