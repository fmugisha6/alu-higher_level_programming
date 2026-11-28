#!/usr/bin/python3
"""Module that provides a function to print a person's name.

The say_my_name function prints a sentence made from a first name and
a last name, and checks that both of them are strings.
"""


def say_my_name(first_name, last_name=""):
    """Print the sentence My name is <first name> <last name>.

    Args:
        first_name (str): the first name.
        last_name (str): the last name, an empty string by default.

    Raises:
        TypeError: if first_name or last_name is not a string.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
