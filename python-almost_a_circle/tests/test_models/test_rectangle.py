#!/usr/bin/python3
"""Unit tests for the Rectangle class."""
import io
import unittest
from unittest.mock import patch
from models.base import Base
from models.rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Test cases for the Rectangle class."""

    def setUp(self):
        """Reset the id counter before each test."""
        Base._Base__nb_objects = 0

    def test_is_base(self):
        """Rectangle inherits from Base."""
        self.assertIsInstance(Rectangle(1, 1), Base)

    def test_ids(self):
        """Ids are automatic unless given."""
        self.assertEqual(Rectangle(10, 2).id, 1)
        self.assertEqual(Rectangle(2, 10).id, 2)
        self.assertEqual(Rectangle(10, 2, 0, 0, 12).id, 12)

    def test_attributes(self):
        """The constructor assigns every attribute."""
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (1, 2, 3, 4, 5))

    def test_default_position(self):
        """x and y default to 0."""
        r = Rectangle(1, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_missing_arguments(self):
        """Width and height are required."""
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def check_error(self, exception, message, *args):
        """Check that creating a Rectangle raises the given error."""
        with self.assertRaises(exception) as cm:
            Rectangle(*args)
        self.assertEqual(str(cm.exception), message)

    def test_type_errors(self):
        """Non integer values raise TypeError."""
        self.check_error(TypeError, "width must be an integer", "1", 2)
        self.check_error(TypeError, "height must be an integer", 10, "2")
        self.check_error(TypeError, "x must be an integer", 1, 2, {})
        self.check_error(TypeError, "y must be an integer", 1, 2, 3, None)
        self.check_error(TypeError, "width must be an integer", 1.5, 2)
        self.check_error(TypeError, "height must be an integer", 1, [1])
        self.check_error(TypeError, "width must be an integer", (1,), 2)
        self.check_error(TypeError, "x must be an integer", 1, 2, True)

    def test_value_errors(self):
        """Out of range values raise ValueError."""
        self.check_error(ValueError, "width must be > 0", 0, 2)
        self.check_error(ValueError, "width must be > 0", -1, 2)
        self.check_error(ValueError, "height must be > 0", 1, 0)
        self.check_error(ValueError, "height must be > 0", 1, -3)
        self.check_error(ValueError, "x must be >= 0", 1, 2, -1)
        self.check_error(ValueError, "y must be >= 0", 1, 2, 3, -1)

    def test_zero_position_is_valid(self):
        """x and y can be 0."""
        r = Rectangle(1, 1, 0, 0)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_setters(self):
        """Setters change the attributes."""
        r = Rectangle(1, 1)
        r.width = 5
        r.height = 6
        r.x = 7
        r.y = 8
        self.assertEqual((r.width, r.height, r.x, r.y), (5, 6, 7, 8))

    def test_setters_validation(self):
        """Setters validate the values."""
        r = Rectangle(10, 2)
        with self.assertRaises(ValueError) as cm:
            r.width = -10
        self.assertEqual(str(cm.exception), "width must be > 0")
        with self.assertRaises(TypeError) as cm:
            r.x = {}
        self.assertEqual(str(cm.exception), "x must be an integer")
        with self.assertRaises(ValueError) as cm:
            r.y = -1
        self.assertEqual(str(cm.exception), "y must be >= 0")
        with self.assertRaises(TypeError) as cm:
            r.height = "3"
        self.assertEqual(str(cm.exception), "height must be an integer")

    def test_area(self):
        """area returns width times height."""
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def get_display(self, rectangle):
        """Return what display prints for a rectangle."""
        with patch("sys.stdout", new_callable=io.StringIO) as out:
            rectangle.display()
        return out.getvalue()

    def test_display(self):
        """display prints the rectangle with #."""
        self.assertEqual(self.get_display(Rectangle(4, 2)), "####\n####\n")
        self.assertEqual(self.get_display(Rectangle(2, 2)), "##\n##\n")

    def test_display_with_position(self):
        """display takes x and y into account."""
        self.assertEqual(self.get_display(Rectangle(2, 3, 2, 2)),
                         "\n\n  ##\n  ##\n  ##\n")
        self.assertEqual(self.get_display(Rectangle(3, 2, 1, 0)),
                         " ###\n ###\n")

    def test_str(self):
        """__str__ returns the documented format."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)), "[Rectangle] (1) 1/0 - 5/5")

    def test_update_args(self):
        """update assigns positional arguments in order."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_kwargs(self):
        """update assigns keyword arguments."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")
        r.update(x=1, height=2, y=3, width=4)
        self.assertEqual(str(r), "[Rectangle] (89) 1/3 - 4/2")

    def test_update_args_skip_kwargs(self):
        """kwargs are skipped when args exist."""
        r = Rectangle(10, 10, 10, 10, 1)
        r.update(5, width=99)
        self.assertEqual(str(r), "[Rectangle] (5) 10/10 - 10/10")

    def test_update_empty_and_unknown(self):
        """update without values or with unknown keys changes nothing."""
        r = Rectangle(1, 2, 3, 4, 5)
        r.update()
        r.update(color="red")
        self.assertEqual(str(r), "[Rectangle] (5) 3/4 - 1/2")

    def test_update_validation(self):
        """update uses the validation of the setters."""
        r = Rectangle(1, 1)
        with self.assertRaises(TypeError):
            r.update(1, "2")
        with self.assertRaises(ValueError):
            r.update(width=-5)

    def test_to_dictionary(self):
        """to_dictionary returns every attribute."""
        r = Rectangle(10, 2, 1, 9, 7)
        self.assertEqual(r.to_dictionary(),
                         {"id": 7, "width": 10, "height": 2, "x": 1, "y": 9})
        self.assertIsInstance(r.to_dictionary(), dict)

    def test_dictionary_round_trip(self):
        """A dictionary can be used with update."""
        r1 = Rectangle(10, 2, 1, 9)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)


if __name__ == "__main__":
    unittest.main()
