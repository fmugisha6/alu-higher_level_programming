#!/usr/bin/python3
"""Module that provides a function to indent text.

The text_indentation function prints a text and adds two new lines
after each of the characters '.', '?' and ':'.
"""


def text_indentation(text):
    """Print a text with 2 new lines after each '.', '?' and ':'.

    No space is printed at the beginning or at the end of a line.

    Args:
        text (str): the text to print.

    Raises:
        TypeError: if text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    text = text.strip(" ")
    i = 0
    while i < len(text):
        print(text[i], end="")
        if text[i] in ".?:":
            print("\n", end="")
            print()
            i += 1
            while i < len(text) and text[i] == " ":
                i += 1
            continue
        i += 1
