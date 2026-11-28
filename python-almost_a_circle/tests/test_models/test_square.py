#!/usr/bin/python3
"""Unit tests for the Square class."""
import io
import unittest
from unittest.mock import patch
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestSquare(unittest.TestCase):
    """Test cases for the Square class."""

    def setUp(self):
        """Reset the id counter before each test."""
        Base._Base__nb_objects = 0

    def test_is_rectangle(self):
        """Square inherits from Rectangle and Base."""
        s = Square(1)
        self.assertIsInstance(s, Rectangle)
        self.assertIsInstance(s, Base)

    def test_ids(self):
        """Ids are automatic unless given."""
        self.assertEqual(Square(5).id, 1)
        self.assertEqual(Square(2, 2).id, 2)
        self.assertEqual(Square(3, 1, 3, 40).id, 40)

    def test_attributes(self):
        """Width and height both use the size."""
        s = Square(5, 1, 2, 3)
        self.assertEqual((s.size, s.width, s.height), (5, 5, 5))
        self.assertEqual((s.x, s.y, s.id), (1, 2, 3))

    def test_missing_argument(self):
        """The size is required."""
        with self.assertRaises(TypeError):
            Square()

    def check_error(self, exception, message, *args):
        """Check that creating a Square raises the given error."""
        with self.assertRaises(exception) as cm:
            Square(*args)
        self.assertEqual(str(cm.exception), message)

    def test_validation(self):
        """Validation is inherited from Rectangle."""
        self.check_error(TypeError, "width must be an integer", "1")
        self.check_error(ValueError, "width must be > 0", 0)
        self.check_error(ValueError, "width must be > 0", -4)
        self.check_error(TypeError, "x must be an integer", 1, "2")
        self.check_error(ValueError, "x must be >= 0", 1, -1)
        self.check_error(TypeError, "y must be an integer", 1, 2, 2.5)
        self.check_error(ValueError, "y must be >= 0", 1, 2, -1)

    def test_str(self):
        """__str__ returns the documented format."""
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(2, 2)), "[Square] (2) 2/0 - 2")
        self.assertEqual(str(Square(3, 1, 3)), "[Square] (3) 1/3 - 3")

    def test_area(self):
        """area returns the size squared."""
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)

    def test_display(self):
        """display works like Rectangle.display."""
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            Square(2, 2).display()
        self.assertEqual(out.getvalue(), "  ##\n  ##\n")

    def test_size_getter_setter(self):
        """The size setter changes width and height."""
        s = Square(5)
        self.assertEqual(s.size, 5)
        s.size = 10
        self.assertEqual((s.size, s.width, s.height), (10, 10, 10))
        self.assertEqual(str(s), "[Square] (1) 0/0 - 10")

    def test_size_validation(self):
        """The size setter validates like width."""
        s = Square(5)
        with self.assertRaises(TypeError) as cm:
            s.size = "9"
        self.assertEqual(str(cm.exception), "width must be an integer")
        with self.assertRaises(ValueError) as cm:
            s.size = 0
        self.assertEqual(str(cm.exception), "width must be > 0")

    def test_update_args(self):
        """update assigns positional arguments in order."""
        s = Square(5)
        s.update(10)
        self.assertEqual(str(s), "[Square] (10) 0/0 - 5")
        s.update(1, 2)
        self.assertEqual(str(s), "[Square] (1) 0/0 - 2")
        s.update(1, 2, 3)
        self.assertEqual(str(s), "[Square] (1) 3/0 - 2")
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_kwargs(self):
        """update assigns keyword arguments."""
        s = Square(5)
        s.update(x=12)
        self.assertEqual(str(s), "[Square] (1) 12/0 - 5")
        s.update(size=7, y=1)
        self.assertEqual(str(s), "[Square] (1) 12/1 - 7")
        s.update(size=7, id=89, y=1)
        self.assertEqual(str(s), "[Square] (89) 12/1 - 7")

    def test_update_args_skip_kwargs(self):
        """kwargs are skipped when args exist."""
        s = Square(5, 0, 0, 1)
        s.update(3, size=99)
        self.assertEqual(str(s), "[Square] (3) 0/0 - 5")

    def test_update_validation(self):
        """update uses the validation of the setters."""
        s = Square(5)
        with self.assertRaises(TypeError):
            s.update(1, "2")
        with self.assertRaises(ValueError):
            s.update(size=-1)

    def test_to_dictionary(self):
        """to_dictionary returns id, size, x and y."""
        s = Square(10, 2, 1, 7)
        self.assertEqual(s.to_dictionary(),
                         {"id": 7, "size": 10, "x": 2, "y": 1})
        self.assertIsInstance(s.to_dictionary(), dict)

    def test_dictionary_round_trip(self):
        """A dictionary can be used with update."""
        s1 = Square(10, 2, 1)
        s2 = Square(1, 1)
        s2.update(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)


if __name__ == "__main__":
    unittest.main()
