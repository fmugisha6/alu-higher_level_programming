#!/usr/bin/python3
"""Module that provides a function to multiply two matrices.

The matrix_mul function validates two matrices given as lists of lists
and returns their product, computed without any external module.
"""


def matrix_mul(m_a, m_b):
    """Multiply two matrices and return the product.

    Args:
        m_a (list): the first matrix, a list of lists of numbers.
        m_b (list): the second matrix, a list of lists of numbers.

    Returns:
        A new matrix with len(m_a) rows and len(m_b[0]) columns.

    Raises:
        TypeError: if m_a or m_b is not a list of lists of integers or
            floats, or if one of them is not a rectangle.
        ValueError: if m_a or m_b is empty, or if they can't be multiplied.
    """
    if not isinstance(m_a, list):
        raise TypeError("m_a must be a list")
    if not isinstance(m_b, list):
        raise TypeError("m_b must be a list")
    if not all(isinstance(row, list) for row in m_a):
        raise TypeError("m_a must be a list of lists")
    if not all(isinstance(row, list) for row in m_b):
        raise TypeError("m_b must be a list of lists")
    if len(m_a) == 0 or all(len(row) == 0 for row in m_a):
        raise ValueError("m_a can't be empty")
    if len(m_b) == 0 or all(len(row) == 0 for row in m_b):
        raise ValueError("m_b can't be empty")
    if not all(isinstance(x, (int, float)) for row in m_a for x in row):
        raise TypeError("m_a should contain only integers or floats")
    if not all(isinstance(x, (int, float)) for row in m_b for x in row):
        raise TypeError("m_b should contain only integers or floats")
    if any(len(row) != len(m_a[0]) for row in m_a):
        raise TypeError("each row of m_a must be of the same size")
    if any(len(row) != len(m_b[0]) for row in m_b):
        raise TypeError("each row of m_b must be of the same size")
    if len(m_a[0]) != len(m_b):
        raise ValueError("m_a and m_b can't be multiplied")
    return [[sum(m_a[i][k] * m_b[k][j] for k in range(len(m_b)))
             for j in range(len(m_b[0]))] for i in range(len(m_a))]
