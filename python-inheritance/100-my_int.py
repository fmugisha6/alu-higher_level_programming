#!/usr/bin/python3
"""Defines a class MyInt that inherits from int."""


class MyInt(int):
    """An int whose == and != operators are inverted."""

    def __eq__(self, other):
        """Return True when the values are different (inverted ==)."""
        return super().__ne__(other)

    def __ne__(self, other):
        """Return True when the values are equal (inverted !=)."""
        return super().__eq__(other)
