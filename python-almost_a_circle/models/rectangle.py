#!/usr/bin/python3
"""Module that defines the Rectangle class."""
from models.base import Base


def _check_integer(name, value):
    """Raise a TypeError if the value of an attribute is not an integer."""
    if type(value) is not int:
        raise TypeError("{} must be an integer".format(name))


def _check_positive(name, value):
    """Raise an error if the value is not an integer greater than 0."""
    _check_integer(name, value)
    if value <= 0:
        raise ValueError("{} must be > 0".format(name))


def _check_not_negative(name, value):
    """Raise an error if the value is not an integer greater or equal 0."""
    _check_integer(name, value)
    if value < 0:
        raise ValueError("{} must be >= 0".format(name))


class Rectangle(Base):
    """Rectangle class that inherits from Base."""

    def __init__(self, width, height, x=0, y=0, id=None):
        """Initialize a Rectangle with a size, a position and an id."""
        super().__init__(id)
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    @property
    def width(self):
        """Get the width of the rectangle."""
        return self.__width

    @width.setter
    def width(self, value):
        """Set the width after validating it."""
        _check_positive("width", value)
        self.__width = value

    @property
    def height(self):
        """Get the height of the rectangle."""
        return self.__height

    @height.setter
    def height(self, value):
        """Set the height after validating it."""
        _check_positive("height", value)
        self.__height = value

    @property
    def x(self):
        """Get the horizontal offset of the rectangle."""
        return self.__x

    @x.setter
    def x(self, value):
        """Set the horizontal offset after validating it."""
        _check_not_negative("x", value)
        self.__x = value

    @property
    def y(self):
        """Get the vertical offset of the rectangle."""
        return self.__y

    @y.setter
    def y(self, value):
        """Set the vertical offset after validating it."""
        _check_not_negative("y", value)
        self.__y = value

    def area(self):
        """Return the area of the rectangle."""
        return self.width * self.height

    def display(self):
        """Print the rectangle with the character # using its x and y."""
        print("\n" * self.y, end="")
        for _ in range(self.height):
            print(" " * self.x + "#" * self.width)

    def __str__(self):
        """Return the string representation of the rectangle."""
        return "[Rectangle] ({}) {}/{} - {}/{}".format(
            self.id, self.x, self.y, self.width, self.height)

    def update(self, *args, **kwargs):
        """Assign attributes from positional arguments or keyword arguments."""
        names = ["id", "width", "height", "x", "y"]
        if args:
            for name, value in zip(names, args):
                setattr(self, name, value)
        else:
            for name, value in kwargs.items():
                if name in names:
                    setattr(self, name, value)

    def to_dictionary(self):
        """Return the dictionary representation of the rectangle."""
        return {"id": self.id, "width": self.width, "height": self.height,
                "x": self.x, "y": self.y}
