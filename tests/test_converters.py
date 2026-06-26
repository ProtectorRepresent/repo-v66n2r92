"""Tests for converter utility functions."""

import pytest

from src.utils.converters import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    flatten_dict,
    int_to_roman,
    kg_to_pounds,
    km_to_miles,
    miles_to_km,
    pounds_to_kg,
    roman_to_int,
    safe_float,
    safe_int,
)


class TestCelsiusToFahrenheit:
    def test_freezing_point(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling_point(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_body_temp(self):
        assert abs(celsius_to_fahrenheit(37) - 98.6) < 0.1


class TestFahrenheitToCelsius:
    def test_freezing_point(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling_point(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_negative(self):
        assert fahrenheit_to_celsius(-40) == -40

    def test_body_temp(self):
        assert abs(fahrenheit_to_celsius(98.6) - 37) < 0.1


class TestKmToMiles:
    def test_one_km(self):
        assert abs(km_to_miles(1) - 0.621371) < 0.001

    def test_zero(self):
        assert km_to_miles(0) == 0

    def test_marathon(self):
        assert abs(km_to_miles(42.195) - 26.219) < 0.01


class TestMilesToKm:
    def test_one_mile(self):
        assert abs(miles_to_km(1) - 1.60934) < 0.001

    def test_zero(self):
        assert miles_to_km(0) == 0

    def test_marathon(self):
        assert abs(miles_to_km(26.2) - 42.165) < 0.1


class TestKgToPounds:
    def test_one_kg(self):
        assert abs(kg_to_pounds(1) - 2.20462) < 0.001

    def test_zero(self):
        assert kg_to_pounds(0) == 0

    def test_hundred_kg(self):
        assert abs(kg_to_pounds(100) - 220.462) < 0.01


class TestPoundsToKg:
    def test_one_pound(self):
        assert abs(pounds_to_kg(1) - 0.4536) < 0.001

    def test_zero(self):
        assert pounds_to_kg(0) == 0

    def test_hundred_pounds(self):
        assert abs(pounds_to_kg(100) - 45.36) < 0.1


class TestIntToRoman:
    def test_one(self):
        assert int_to_roman(1) == "I"

    def test_four(self):
        assert int_to_roman(4) == "IV"

    def test_nine(self):
        assert int_to_roman(9) == "IX"

    def test_forty(self):
        assert int_to_roman(40) == "XL"

    def test_1994(self):
        assert int_to_roman(1994) == "MCMXCIV"

    def test_3999(self):
        assert int_to_roman(3999) == "MMMCMXCIX"

    def test_invalid_zero(self):
        with pytest.raises(ValueError):
            int_to_roman(0)

    def test_invalid_too_large(self):
        with pytest.raises(ValueError):
            int_to_roman(4000)


class TestRomanToInt:
    def test_i(self):
        assert roman_to_int("I") == 1

    def test_iv(self):
        assert roman_to_int("IV") == 4

    def test_ix(self):
        assert roman_to_int("IX") == 9

    def test_mcmxciv(self):
        assert roman_to_int("MCMXCIV") == 1994

    def test_lowercase(self):
        assert roman_to_int("xiv") == 14

    def test_invalid_char(self):
        with pytest.raises(ValueError):
            roman_to_int("ABC")


class TestFlattenDict:
    def test_simple(self):
        assert flatten_dict({"a": 1, "b": 2}) == {"a": 1, "b": 2}

    def test_nested(self):
        result = flatten_dict({"a": {"b": 1, "c": 2}})
        assert result == {"a.b": 1, "a.c": 2}

    def test_deeply_nested(self):
        result = flatten_dict({"a": {"b": {"c": 1}}})
        assert result == {"a.b.c": 1}

    def test_custom_separator(self):
        result = flatten_dict({"a": {"b": 1}}, sep="/")
        assert result == {"a/b": 1}

    def test_empty(self):
        assert flatten_dict({}) == {}

    def test_mixed(self):
        result = flatten_dict({"a": 1, "b": {"c": 2, "d": {"e": 3}}})
        assert result == {"a": 1, "b.c": 2, "b.d.e": 3}


class TestSafeInt:
    def test_valid_int_string(self):
        assert safe_int("42") == 42

    def test_valid_int(self):
        assert safe_int(42) == 42

    def test_invalid_string(self):
        assert safe_int("abc") is None

    def test_default_value(self):
        assert safe_int("abc", 0) == 0

    def test_none_input(self):
        assert safe_int(None) is None

    def test_float_string(self):
        assert safe_int("3.14") is None


class TestSafeFloat:
    def test_valid_float_string(self):
        assert safe_float("3.14") == 3.14

    def test_valid_int_string(self):
        assert safe_float("42") == 42.0

    def test_invalid_string(self):
        assert safe_float("abc") is None

    def test_default_value(self):
        assert safe_float("abc", 0.0) == 0.0

    def test_none_input(self):
        assert safe_float(None) is None

    def test_valid_float(self):
        assert safe_float(3.14) == 3.14
