import re
from database import get_connection


def normalize_email(email):
    return email.strip().lower()


def validate_record(name, email, phone):
    name = name.strip()
    email = normalize_email(email)
    phone = phone.strip()

    if not name or not email or not phone:
        return False, "All fields are required."

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "Invalid email address."

    if not re.fullmatch(r"[0-9]{10}", phone):
        return False, "Phone number must contain 10 digits."

    return True, "Data is valid."


def check_duplicate(email):
    email = normalize_email(email)

    conn = get_connection()
    existing = conn.execute(
        "SELECT id FROM records WHERE email = ?",
        (email,)
    ).fetchone()
    conn.close()

    return existing is not None


def check_similar_record(name, phone):
    conn = get_connection()

    existing = conn.execute(
        "SELECT id FROM records WHERE lower(trim(name)) = lower(trim(?)) AND phone = ?",
        (name.strip(), phone.strip())
    ).fetchone()

    conn.close()

    return existing is not None