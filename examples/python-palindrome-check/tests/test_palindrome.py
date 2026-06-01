"""
Tests for the palindrome checker.

These tests verify that is_palindrome correctly identifies palindromes,
including edge cases like empty strings and single characters.
"""
import unittest
from palindrome import is_palindrome


class TestIsPalindrome(unittest.TestCase):
    """Test suite for is_palindrome function."""

    def test_simple_palindrome(self):
        """A simple word palindrome should return True."""
        self.assertTrue(is_palindrome("racecar"))

    def test_non_palindrome(self):
        """A non-palindrome word should return False."""
        self.assertFalse(is_palindrome("hello"))

    def test_mixed_case_palindrome(self):
        """Palindromes should be case-insensitive."""
        self.assertTrue(is_palindrome("RaceCar"))

    def test_phrase_palindrome(self):
        """Phrases with spaces and punctuation should be handled."""
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_single_character(self):
        """A single character is always a palindrome."""
        self.assertTrue(is_palindrome("a"))

    def test_empty_string(self):
        """An empty string is a palindrome (vacuously true)."""
        self.assertTrue(is_palindrome(""))

    def test_numeric_palindrome(self):
        """Numeric strings that are palindromes should return True."""
        self.assertTrue(is_palindrome("12321"))

    def test_numeric_non_palindrome(self):
        """Numeric strings that are not palindromes should return False."""
        self.assertFalse(is_palindrome("12345"))

    def test_whitespace_only(self):
        """A string with only whitespace is effectively empty — a palindrome."""
        self.assertTrue(is_palindrome("   "))

    def test_special_characters_only(self):
        """A string with only special characters is effectively empty."""
        self.assertTrue(is_palindrome("!@#$%"))

