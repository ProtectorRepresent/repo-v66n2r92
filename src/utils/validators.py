"""Validation utility functions."""

import re
from typing import Any

__all__ = [
    "is_valid_email",
    "is_valid_url",
    "is_valid_ipv4",
    "is_valid_phone",
    "is_strong_password",
    "is_valid_hex_color",
    "is_non_empty_string",
    "is_positive_integer",
]


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    pattern = r"^https?://[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?)*\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format)."""
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^\+?1?\d{10}$"
    return bool(re.match(pattern, cleaned))


def is_strong_password(password: str) -> bool:
    """Check if password meets strength requirements."""
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Validate a hex color code."""
    pattern = r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
    return bool(re.match(pattern, color))


def is_non_empty_string(value: Any) -> bool:
    """Check if value is a non-empty string."""
    return isinstance(value, str) and len(value.strip()) > 0


def is_positive_integer(value: Any) -> bool:
    """Check if value is a positive integer."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0
