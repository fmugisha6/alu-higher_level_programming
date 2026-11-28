#!/usr/bin/python3
"""Module that provides a function to print a square.

The print_square function prints a square made of the character #
and checks that its size is a valid integer.
"""


def print_square(size):
    """Print a square with the character #.

    Args:
        size (int): the length of each side of the square.

    Raises:
        TypeError: if size is not an integer (a float is never valid,
            even a negative one).
        ValueError: if size is less than 0.
    """
    if not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
