#!/usr/bin/python3
"""Module that provides a function to multiply two matrices with NumPy.

The lazy_matrix_mul function lets the NumPy module do the work and
returns the product of the two matrices as a NumPy array.
"""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
    """Multiply two matrices using NumPy and return the product.

    Args:
        m_a (list): the first matrix, a list of lists of numbers.
        m_b (list): the second matrix, a list of lists of numbers.

    Returns:
        A NumPy array that holds the product of m_a and m_b.

    Raises:
        ValueError: if a matrix is empty or if they can't be multiplied.
        TypeError: if a matrix does not contain only numbers.
    """
    return np.matmul(m_a, m_b)
