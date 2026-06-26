"""Data conversion utility functions."""

from typing import Any, Dict, List, Optional

__all__ = [
    "celsius_to_fahrenheit",
    "fahrenheit_to_celsius",
    "km_to_miles",
    "miles_to_km",
    "kg_to_pounds",
    "pounds_to_kg",
    "int_to_roman",
    "roman_to_int",
    "flatten_dict",
    "safe_int",
    "safe_float",
]


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles / 0.621371


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return pounds / 2.20462


def int_to_roman(num: int) -> str:
    """Convert an integer (1-3999) to a Roman numeral string."""
    if num < 1 or num > 3999:
        raise ValueError("Number must be between 1 and 3999")
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    result = ""
    for i in range(len(val)):
        while num >= val[i]:
            result += syms[i]
            num -= val[i]
    return result


def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer."""
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    result = 0
    prev = 0
    for char in reversed(s.upper()):
        if char not in roman_values:
            raise ValueError(f"Invalid Roman numeral character: {char}")
        curr = roman_values[char]
        if curr < prev:
            result -= curr
        else:
            result += curr
        prev = curr
    return result


def flatten_dict(
    d: Dict[str, Any],
    parent_key: str = "",
    sep: str = ".",
    max_depth: int = 100,
) -> Dict[str, Any]:
    """Flatten a nested dictionary.

    Raises ValueError if nesting exceeds max_depth to prevent stack overflow.
    """
    if max_depth <= 0:
        raise ValueError("Maximum nesting depth exceeded")
    items: List[tuple] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(
                flatten_dict(v, new_key, sep, max_depth - 1).items()
            )
        else:
            items.append((new_key, v))
    return dict(items)


def safe_int(value: Any, default: Optional[int] = None) -> Optional[int]:
    """Safely convert a value to int, returning default on failure."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def safe_float(value: Any, default: Optional[float] = None) -> Optional[float]:
    """Safely convert a value to float, returning default on failure."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return default
