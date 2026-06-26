"""Tests for string utility functions."""

from src.utils.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_vowels,
    is_palindrome,
    remove_duplicates,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestTruncate:
    def test_short_text(self):
        assert truncate("hi", 10) == "hi"

    def test_long_text(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, "~") == "hello w~"


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("bcdfg") == 0

    def test_empty(self):
        assert count_vowels("") == 0

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2


class TestIsPalindrome:
    def test_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_spaces(self):
        assert is_palindrome("was it a car or a cat I saw") is True

    def test_mixed_case(self):
        assert is_palindrome("Madam") is True

    def test_empty(self):
        assert is_palindrome("") is True


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("get_user_name") == "getUserName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("getUserName") == "get_user_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_lowercase(self):
        assert camel_to_snake("myVar") == "my_var"


class TestRemoveDuplicates:
    def test_basic(self):
        assert remove_duplicates("hello") == "helo"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_all_same(self):
        assert remove_duplicates("aaaa") == "a"

    def test_empty(self):
        assert remove_duplicates("") == ""

    def test_preserves_order(self):
        assert remove_duplicates("abcabc") == "abc"
