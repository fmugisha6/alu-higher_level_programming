#!/usr/bin/python3
"""Defines a function that checks if an object inherits from a class."""


def inherits_from(obj, a_class):
    """Return True if obj's class inherited from a_class, else False.

    An object that is exactly an instance of a_class returns False.
    """
    return issubclass(type(obj), a_class) and type(obj) is not a_class
