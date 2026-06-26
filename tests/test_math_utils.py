"""Tests for math utility functions."""

import pytest

from src.utils.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative(self):
        assert fibonacci(-1) == []


class TestIsPrime:
    def test_prime(self):
        assert is_prime(7) is True

    def test_not_prime(self):
        assert is_prime(4) is False

    def test_one(self):
        assert is_prime(1) is False

    def test_two(self):
        assert is_prime(2) is True

    def test_zero(self):
        assert is_prime(0) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_even_not_prime(self):
        assert is_prime(100) is False

    def test_odd_composite(self):
        assert is_prime(9) is False


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_one_zero(self):
        assert lcm(5, 0) == 0

    def test_both_zero(self):
        assert lcm(0, 0) == 0


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([42]) == 42.0

    def test_empty(self):
        assert mean([]) is None

    def test_floats(self):
        assert abs(mean([1.5, 2.5, 3.5]) - 2.5) < 0.001


class TestMedian:
    def test_odd_count(self):
        assert median([1, 2, 3, 4, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([42]) == 42

    def test_empty(self):
        assert median([]) is None

    def test_unsorted(self):
        assert median([5, 1, 3]) == 3


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10
