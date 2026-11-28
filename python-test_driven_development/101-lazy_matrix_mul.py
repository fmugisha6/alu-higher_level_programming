#!/usr/bin/python3
"""Module that multiplies 2 matrices using NumPy"""
import numpy as np


def lazy_matrix_mul(m_a, m_b):
    """Multiplies two matrices using numpy.matmul

    Args:
        m_a: first matrix (list of lists)
        m_b: second matrix (list of lists)

    Returns:
        The product of m_a and m_b as a NumPy array.
        NumPy's own exceptions (ValueError, TypeError) are not caught.
    """
    return np.matmul(m_a, m_b)
