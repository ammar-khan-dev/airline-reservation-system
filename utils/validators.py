import re


def is_valid_email(s):
    pattern = r"^[\w\.\-+]+@[\w\-]+(\.[\w\-]+)+$"
    return re.match(pattern, s.strip()) is not None


def is_valid_password(s):
    return len(s) >= 6


def is_valid_phone(s):
    # Allow spaces, dashes and a leading +. Need 10 to 15 digits.
    cleaned = s.replace(" ", "").replace("-", "")
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    return cleaned.isdigit() and 10 <= len(cleaned) <= 15


def is_valid_card(s):
    cleaned = s.replace(" ", "")
    return cleaned.isdigit() and len(cleaned) == 16
