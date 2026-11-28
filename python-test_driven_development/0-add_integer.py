#!/usr/bin/python3
"""Module that provides a function to add two integers.

The add_integer function accepts integers or floats, casts floats to
integers, and returns the sum of the two values as an integer.
"""


def add_integer(a, b=98):
    """Add two integers and return the result.

    Args:
        a (int or float): the first number.
        b (int or float): the second number, 98 by default.

    Raises:
        TypeError: if a or b is not an integer or a float.
    """
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
