"""Random data generation utilities."""
import random
import secrets
import string


def random_number(low, high):
    if low > high:
        raise ValueError("Lower limit must not exceed upper limit.")
    return random.randint(low, high)


def random_list(length, low, high):
    if length < 0:
        raise ValueError("Length cannot be negative.")
    if low > high:
        raise ValueError("Lower limit must not exceed upper limit.")
    return [random.randint(low, high) for _ in range(length)]


def random_password(length):
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    # Ensure the password contains different character categories.
    chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*()-_=+")
    ]
    chars.extend(secrets.choice(alphabet) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def random_otp(length=6):
    if length < 1:
        raise ValueError("OTP length must be at least 1.")
    return "".join(secrets.choice(string.digits) for _ in range(length))
