#!/usr/bin/python3
"""Unit tests for the Base class."""
import json
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBase(unittest.TestCase):
    """Test cases for the Base class."""

    def setUp(self):
        """Reset the id counter before each test."""
        Base._Base__nb_objects = 0

    def tearDown(self):
        """Remove the files created by the tests."""
        for name in ("Base.json", "Rectangle.json", "Square.json",
                     "Rectangle.csv", "Square.csv"):
            if os.path.exists(name):
                os.remove(name)

    def test_automatic_ids(self):
        """Ids are incremented automatically."""
        self.assertEqual(Base().id, 1)
        self.assertEqual(Base().id, 2)
        self.assertEqual(Base().id, 3)

    def test_given_id(self):
        """A given id is used and does not move the counter."""
        self.assertEqual(Base(12).id, 12)
        self.assertEqual(Base().id, 1)

    def test_mixed_ids(self):
        """Automatic and given ids can be mixed."""
        self.assertEqual(Base().id, 1)
        self.assertEqual(Base(12).id, 12)
        self.assertEqual(Base().id, 2)

    def test_negative_and_zero_id(self):
        """Any given integer id is kept."""
        self.assertEqual(Base(0).id, 0)
        self.assertEqual(Base(-5).id, -5)

    def test_to_json_string_none(self):
        """None gives an empty list string."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        """An empty list gives an empty list string."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string_list(self):
        """A list of dictionaries gives a JSON string."""
        data = [{"id": 1, "width": 10}, {"id": 2, "width": 5}]
        result = Base.to_json_string(data)
        self.assertIsInstance(result, str)
        self.assertEqual(json.loads(result), data)

    def test_from_json_string_none(self):
        """None gives an empty list."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        """An empty string gives an empty list."""
        self.assertEqual(Base.from_json_string(""), [])

    def test_from_json_string_list(self):
        """A JSON string gives the list it represents."""
        data = [{"id": 89, "width": 10}, {"id": 7, "width": 1}]
        text = Base.to_json_string(data)
        self.assertEqual(Base.from_json_string(text), data)

    def test_save_to_file_none(self):
        """None is saved as an empty list."""
        Rectangle.save_to_file(None)
        with open("Rectangle.json", "r") as file:
            self.assertEqual(file.read(), "[]")

    def test_save_to_file_empty(self):
        """An empty list is saved as an empty list."""
        Square.save_to_file([])
        with open("Square.json", "r") as file:
            self.assertEqual(file.read(), "[]")

    def test_save_to_file_rectangles(self):
        """Rectangles are saved in Rectangle.json."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        with open("Rectangle.json", "r") as file:
            data = json.loads(file.read())
        self.assertEqual(data, [r1.to_dictionary(), r2.to_dictionary()])

    def test_save_to_file_squares(self):
        """Squares are saved in Square.json."""
        s1 = Square(5)
        Square.save_to_file([s1])
        with open("Square.json", "r") as file:
            data = json.loads(file.read())
        self.assertEqual(data, [s1.to_dictionary()])

    def test_save_to_file_overwrites(self):
        """An existing file is overwritten."""
        Rectangle.save_to_file([Rectangle(1, 1), Rectangle(2, 2)])
        Rectangle.save_to_file([Rectangle(3, 3)])
        with open("Rectangle.json", "r") as file:
            self.assertEqual(len(json.loads(file.read())), 1)

    def test_create_rectangle(self):
        """create returns an equivalent but different Rectangle."""
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertIsNot(r1, r2)
        self.assertEqual(str(r1), str(r2))
        self.assertEqual(r1.to_dictionary(), r2.to_dictionary())

    def test_create_square(self):
        """create returns an equivalent but different Square."""
        s1 = Square(3, 1, 2)
        s2 = Square.create(**s1.to_dictionary())
        self.assertIsNot(s1, s2)
        self.assertEqual(str(s1), str(s2))
        self.assertEqual(s1.to_dictionary(), s2.to_dictionary())

    def test_load_from_file_missing(self):
        """A missing file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_rectangles(self):
        """Rectangles are loaded back from their file."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        loaded = Rectangle.load_from_file()
        self.assertEqual(len(loaded), 2)
        self.assertIsInstance(loaded[0], Rectangle)
        self.assertEqual(str(loaded[0]), str(r1))
        self.assertEqual(str(loaded[1]), str(r2))
        self.assertIsNot(loaded[0], r1)

    def test_load_from_file_squares(self):
        """Squares are loaded back from their file."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        loaded = Square.load_from_file()
        self.assertEqual(len(loaded), 2)
        self.assertIsInstance(loaded[0], Square)
        self.assertEqual(str(loaded[0]), str(s1))
        self.assertEqual(str(loaded[1]), str(s2))

    def test_save_to_file_csv_format(self):
        """Rectangles and squares are saved in the documented CSV format."""
        Rectangle.save_to_file_csv([Rectangle(10, 7, 2, 8, 1)])
        with open("Rectangle.csv", "r") as file:
            self.assertEqual(file.read().strip(), "1,10,7,2,8")
        Square.save_to_file_csv([Square(5, 1, 2, 9)])
        with open("Square.csv", "r") as file:
            self.assertEqual(file.read().strip(), "9,5,1,2")

    def test_save_to_file_csv_none_and_empty(self):
        """None and an empty list give an empty file."""
        Rectangle.save_to_file_csv(None)
        with open("Rectangle.csv", "r") as file:
            self.assertEqual(file.read(), "")
        Square.save_to_file_csv([])
        with open("Square.csv", "r") as file:
            self.assertEqual(file.read(), "")

    def test_save_to_file_csv_overwrites(self):
        """An existing CSV file is overwritten."""
        Rectangle.save_to_file_csv([Rectangle(1, 1), Rectangle(2, 2)])
        Rectangle.save_to_file_csv([Rectangle(3, 3)])
        self.assertEqual(len(Rectangle.load_from_file_csv()), 1)

    def test_load_from_file_csv_missing(self):
        """A missing CSV file gives an empty list."""
        self.assertEqual(Rectangle.load_from_file_csv(), [])
        self.assertEqual(Square.load_from_file_csv(), [])

    def test_csv_round_trip_rectangles(self):
        """Rectangles are loaded back from their CSV file."""
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file_csv([r1, r2])
        loaded = Rectangle.load_from_file_csv()
        self.assertEqual([str(r) for r in loaded], [str(r1), str(r2)])
        self.assertIsNot(loaded[0], r1)

    def test_csv_round_trip_squares(self):
        """Squares are loaded back from their CSV file."""
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file_csv([s1, s2])
        loaded = Square.load_from_file_csv()
        self.assertEqual([str(s) for s in loaded], [str(s1), str(s2)])
        self.assertIsInstance(loaded[0], Square)


if __name__ == "__main__":
    unittest.main()
