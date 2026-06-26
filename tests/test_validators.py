"""Tests for validation utility functions."""

import pytest

from src.utils.validators import (
    is_non_empty_string,
    is_positive_integer,
    is_strong_password,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_empty(self):
        assert is_valid_email("") is False

    def test_invalid_spaces(self):
        assert is_valid_email("user @example.com") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/resource") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_invalid_empty(self):
        assert is_valid_url("") is False


class TestIsValidIpv4:
    def test_valid_ip(self):
        assert is_valid_ipv4("192.168.1.1") is True

    def test_valid_localhost(self):
        assert is_valid_ipv4("127.0.0.1") is True

    def test_valid_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert is_valid_ipv4("192.168.1.1.1") is False

    def test_invalid_out_of_range(self):
        assert is_valid_ipv4("256.0.0.1") is False

    def test_invalid_negative(self):
        assert is_valid_ipv4("-1.0.0.1") is False

    def test_invalid_leading_zeros(self):
        assert is_valid_ipv4("01.0.0.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ipv4("abc.0.0.1") is False


class TestIsValidPhone:
    def test_valid_10_digit(self):
        assert is_valid_phone("5551234567") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+15551234567") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_too_long(self):
        assert is_valid_phone("123456789012345") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1pass!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1PASS!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!!") is False

    def test_no_special(self):
        assert is_strong_password("WeakPass1x") is False


class TestIsValidHexColor:
    def test_valid_6_digit(self):
        assert is_valid_hex_color("#FF5733") is True

    def test_valid_3_digit(self):
        assert is_valid_hex_color("#F00") is True

    def test_valid_lowercase(self):
        assert is_valid_hex_color("#abc123") is True

    def test_invalid_no_hash(self):
        assert is_valid_hex_color("FF5733") is False

    def test_invalid_wrong_length(self):
        assert is_valid_hex_color("#FF57") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#GGGGGG") is False


class TestIsNonEmptyString:
    def test_valid_string(self):
        assert is_non_empty_string("hello") is True

    def test_empty_string(self):
        assert is_non_empty_string("") is False

    def test_whitespace_only(self):
        assert is_non_empty_string("   ") is False

    def test_non_string(self):
        assert is_non_empty_string(123) is False

    def test_none(self):
        assert is_non_empty_string(None) is False


class TestIsPositiveInteger:
    def test_positive(self):
        assert is_positive_integer(5) is True

    def test_zero(self):
        assert is_positive_integer(0) is False

    def test_negative(self):
        assert is_positive_integer(-1) is False

    def test_float(self):
        assert is_positive_integer(1.5) is False

    def test_bool(self):
        assert is_positive_integer(True) is False

    def test_string(self):
        assert is_positive_integer("5") is False
