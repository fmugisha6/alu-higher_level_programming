#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Defines the unit tests for the function max_integer."""

    def test_ordered_list(self):
        """Test a list sorted in ascending order."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        """Test a list that is not sorted."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """Test a list where the max value is the first element."""
        self.assertEqual(max_integer([9, 2, 3, 4]), 9)

    def test_max_in_middle(self):
        """Test a list where the max value is in the middle."""
        self.assertEqual(max_integer([1, 2, 10, 3, 4]), 10)

    def test_max_at_end(self):
        """Test a list where the max value is the last element."""
        self.assertEqual(max_integer([4, 3, 2, 99]), 99)

    def test_one_element(self):
        """Test a list with a single element."""
        self.assertEqual(max_integer([7]), 7)

    def test_empty_list(self):
        """Test an empty list."""
        self.assertIsNone(max_integer([]))

    def test_no_argument(self):
        """Test the default argument, an empty list."""
        self.assertIsNone(max_integer())

    def test_negative_numbers(self):
        """Test a list with only negative numbers."""
        self.assertEqual(max_integer([-5, -2, -9, -1]), -1)

    def test_positive_and_negative(self):
        """Test a list that mixes positive and negative numbers."""
        self.assertEqual(max_integer([-10, 5, -3, 0]), 5)

    def test_duplicates(self):
        """Test a list where the max value appears more than once."""
        self.assertEqual(max_integer([3, 8, 8, 1]), 8)

    def test_all_equal(self):
        """Test a list where all the elements are equal."""
        self.assertEqual(max_integer([2, 2, 2]), 2)

    def test_zero(self):
        """Test a list that contains only zeros."""
        self.assertEqual(max_integer([0, 0, 0]), 0)

    def test_floats(self):
        """Test a list of floats."""
        self.assertEqual(max_integer([1.5, 3.7, 2.2]), 3.7)

    def test_int_and_float(self):
        """Test a list that mixes integers and floats."""
        self.assertEqual(max_integer([1, 2.5, 2]), 2.5)

    def test_large_numbers(self):
        """Test a list with very large numbers."""
        self.assertEqual(max_integer([10 ** 20, 5, 10 ** 19]), 10 ** 20)

    def test_tuple(self):
        """Test a tuple, which supports len and indexing."""
        self.assertEqual(max_integer((1, 5, 3)), 5)

    def test_string(self):
        """Test a string, whose characters can be compared."""
        self.assertEqual(max_integer("abc"), "c")

    def test_list_of_strings(self):
        """Test a list of strings."""
        self.assertEqual(max_integer(["a", "c", "b"]), "c")

    def test_empty_string(self):
        """Test an empty string."""
        self.assertIsNone(max_integer(""))

    def test_list_not_modified(self):
        """Test that the function does not modify its argument."""
        numbers = [3, 1, 2]
        max_integer(numbers)
        self.assertEqual(numbers, [3, 1, 2])

    def test_mixed_types(self):
        """Test a list of values that cannot be compared."""
        with self.assertRaises(TypeError):
            max_integer([1, "a", 3])

    def test_none(self):
        """Test None instead of a list."""
        with self.assertRaises(TypeError):
            max_integer(None)

    def test_integer_argument(self):
        """Test an integer instead of a list."""
        with self.assertRaises(TypeError):
            max_integer(5)

    def test_list_with_none(self):
        """Test a list that contains None next to a number."""
        with self.assertRaises(TypeError):
            max_integer([1, None, 3])

    def test_nested_list(self):
        """Test a list that contains a list next to a number."""
        with self.assertRaises(TypeError):
            max_integer([1, [2], 3])

    def test_too_many_arguments(self):
        """Test a call with more arguments than the function accepts."""
        with self.assertRaises(TypeError):
            max_integer([1, 2], [3, 4])


if __name__ == "__main__":
    unittest.main()
