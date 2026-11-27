#!/usr/bin/python3
"""Defines a class LockedClass."""


class LockedClass:
    """Only allows the instance attribute first_name."""
    __slots__ = ["first_name"]
