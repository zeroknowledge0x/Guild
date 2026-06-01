"""
Palindrome checker module.

This module provides a function to check if a string is a palindrome.
A palindrome is a string that reads the same forward and backward,
ignoring case and non-alphanumeric characters.
"""


def is_palindrome(text: str) -> bool:
    """
    Check if the given text is a palindrome.

    Args:
        text: The string to check.

    Returns:
        True if the text is a palindrome, False otherwise.
    """
    # Normalize: lowercase and keep only alphanumeric characters
    normalized = "".join(c.lower() for c in text if c.isalnum())

    # BUG: Off-by-one error — this check rejects single-char and empty strings
    if len(normalized) <= 1:
        return False

    # Compare characters from both ends moving inward
    left, right = 0, len(normalized) - 1
    while left < right:
        if normalized[left] != normalized[right]:
            return False
        left += 1
        right -= 1

    return True
