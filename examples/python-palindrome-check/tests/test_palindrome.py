"""
Tests for the palindrome checker.

These tests verify that is_palindrome correctly identifies palindromes,
including edge cases like empty strings and single characters.
"""
import pytest
from palindrome import is_palindrome


class TestIsPalindrome:
    """Test suite for is_palindrome function."""

    def test_simple_palindrome(self):
        """A simple word palindrome should return True."""
        assert is_palindrome("racecar") is True

    def test_non_palindrome(self):
        """A non-palindrome word should return False."""
        assert is_palindrome("hello") is False

    def test_mixed_case_palindrome(self):
        """Palindromes should be case-insensitive."""
        assert is_palindrome("RaceCar") is True

    def test_phrase_palindrome(self):
        """Phrases with spaces and punctuation should be handled."""
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_single_character(self):
        """A single character is always a palindrome."""
        assert is_palindrome("a") is True

    def test_empty_string(self):
        """An empty string is a palindrome (vacuously true)."""
        assert is_palindrome("") is True

    def test_numeric_palindrome(self):
        """Numeric strings that are palindromes should return True."""
        assert is_palindrome("12321") is True

    def test_numeric_non_palindrome(self):
        """Numeric strings that are not palindromes should return False."""
        assert is_palindrome("12345") is False

    def test_whitespace_only(self):
        """A string with only whitespace is effectively empty — a palindrome."""
        assert is_palindrome("   ") is True

    def test_special_characters_only(self):
        """A string with only special characters is effectively empty."""
        assert is_palindrome("!@#$%") is True
