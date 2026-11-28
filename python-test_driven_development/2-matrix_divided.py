#!/usr/bin/python3
"""Module that provides a function to divide the elements of a matrix.

The matrix_divided function returns a new matrix where every element of
the original matrix has been divided by a number and rounded.
"""


def matrix_divided(matrix, div):
    """Divide all elements of a matrix by a number.

    Args:
        matrix (list): a list of lists of integers or floats.
        div (int or float): the number to divide every element by.

    Returns:
        A new matrix with each element divided by div, rounded to 2
        decimal places.

    Raises:
        TypeError: if matrix is not a list of lists of numbers, if the
            rows have different sizes, or if div is not a number.
        ZeroDivisionError: if div is 0.
    """
    msg = "matrix must be a matrix (list of lists) of integers/floats"
    if not isinstance(matrix, list):
        raise TypeError(msg)
    for row in matrix:
        if not isinstance(row, list):
            raise TypeError(msg)
        for element in row:
            if not isinstance(element, (int, float)):
                raise TypeError(msg)
    if any(len(row) != len(matrix[0]) for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")
    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    return [[round(element / div, 2) for element in row] for row in matrix]
