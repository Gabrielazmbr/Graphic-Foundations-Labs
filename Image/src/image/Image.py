from dataclasses import dataclass

# Decorator used to condensate code
from typing import Tuple, Union

# Union used to accept multiple types of inputs, including a tuple
import numpy as np

# Numpy used in Image __init__ to create an array of values for our Image
from PIL import Image as PILImage

# PIL Used in -save- function


@dataclass
# This @dataclass decorator is used to condensate code, avoiding the need to create a __repr__ and __init__ methods
# Its a feature of the dataclass decorator that allows for easy creation of classes with default values and type annotations
class rgba:
    # This represents color Red, Green, Blue, and Alpha
    # The defaults are set to 0 for all components, and 255 for alpha,
    # which should do black
    r: int = 0
    g: int = 0
    b: int = 0
    a: int = 255

    def as_tuple(self) -> tuple[int, int, int, int]:
        # tuple from typing
        """get the rgba as a tuple for easy use"""
        return (self.r, self.g, self.b, self.a)

    def __post_init__(self):
        # Raises ValueError if any component is not an int between 0 and 255
        for component in ("r", "g", "b", "a"):
            value = getattr(self, component)
            if not isinstance(value, int) or not (0 <= value <= 255):
                raise ValueError(f"RGBA component {component} must be and int 0-255")


class ImageAccessError(Exception):
    """This exception is thrown when trying to change size of image"""

    # A custom Exception created.
    # It does nothing "pass", but creating an specific type of error used later in the setters.
    # Prevents the image from being resized.
    pass


class Image:
    # This is the main class, where Image is created
    def __init__(
        self, width: int, height: int, fill_colour: Union[rgba, tuple, None] = None
    ) -> None:
        # The Image has width and height
        # The Union feature allows for multiple possible options to be used in a single variable.
        self._width = width
        self._height = height
        if fill_colour is None:
            # Option 1: fill_colour = None -> White
            fill = rgba(255, 255, 255)
        elif isinstance(fill_colour, tuple):
            # Option 2:  fill_colour = tuple (rgb or rgba-> Some colour
            if len(fill_colour) == 3:
                fill = rgba(r=fill_colour[0], g=fill_colour[1], b=fill_colour[2], a=255)
            elif len(fill_colour) == 4:
                fill = rgba(
                    r=fill_colour[0],
                    g=fill_colour[1],
                    b=fill_colour[2],
                    a=fill_colour[3],
                )
            else:
                raise ValueError("Fill colour not the correct size")
        elif isinstance(fill_colour, rgba):
            # Option 3: Passing an instance of rgba
            fill = fill_colour
        else:
            raise ValueError("Wrong type")

        # Storing the image values in a Numpy array. '4' means the four R-G-B-A components
        # Data type is uint8, which is an unsigned integer of 8 bits
        self._rgba_data = np.full(
            (self._height, self._width, 4), fill.as_tuple(), dtype=np.uint8
        )

    def _validate_rgba(
        self, value: Union[rgba, tuple, None]
    ) -> Tuple[int, int, int, int]:
        """
        Check to see if a value is correct and return a tuple of RGBA values.

        Args:
            value: The value to check.

        Returns:
            A tuple of RGBA values.
        """
        match value:
            case None:
                return (255, 255, 255, 255)
            case rgba(r, g, b, a):
                return (r, g, b, a)
            case (r, g, b):
                return (r, g, b, 255)
            case (r, g, b, a):
                return (r, g, b, a)
            case _:  # catch all
                raise TypeError(f"Invalid type for RGBA color: {type(value).__name__}")

    @property
    # Property is a decorator that allows us to define a method as a property of the class
    def width(self) -> int:
        # In this case, the width is stored as an attribute of the class ("_"already tells you that it should not be changed)
        return self._width

    @width.setter
    # Although anyone could change it with a setter... so this prevents that from happening, raising an error
    def width(self, value) -> None:
        raise ImageAccessError("Trying to set read only property Width")

    @property
    # Same for height
    def height(self) -> int:
        return self._height

    @height.setter
    # Same for height
    def height(self, value) -> None:
        raise ImageAccessError("Trying to set read only property Width")

    def save(self, name: str):
        # Uses Pillow to convert the numpy array to a PIL image
        # So we can actually save a .png file for example.
        img = PILImage.fromarray(self._rgba_data)
        img.save(name)

    def _check_bounds(self, x: int, y: int) -> None:
        """
        Check if the given x,y coordinates are within the bounds of the image.

        Args:
            x (int): The x coordinate to check.
            y (int): The y coordinate to check.

        Raises:
            IndexError: If the coordinates are out of range.
        """
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise IndexError(
                f"x,y values out of range {x=} {self.width=} {y=} {self.height=}"
            )

    def get_pixel(self, x: int, y: int) -> Tuple[int, int, int, int]:
        """
        Get the pixel at x,y and return as a tuple.

        Args:
            x: The x coordinate of the pixel.
            y: The y coordinate of the pixel.

        Returns:
            The r,g,b,a of the pixel if the range is valid.
        """
        self._check_bounds(x, y)
        return tuple(self._rgba_data[y, x])

    def set_pixel(self, x: int, y: int, value: Union[tuple, rgba]) -> None:
        """
        Set the pixel at x,y to the given value.

        Args:
            x: The x coordinate of the pixel.
            y: The y coordinate of the pixel.
            value: The value to set the pixel to.
        """
        self._check_bounds(x, y)
        validated_value = self._validate_rgba(value)
        self._rgba_data[y, x] = validated_value

    def line(self, sx: int, sy: int, ex: int, ey: int, color: rgba):
        # Bresenham's line algorithm : plotLine(sx, sy, ex, ey)
        # # This version performs all octant line draws (horizontal, vertical, diagonal, left, right up, down, positive, negative)
        dx = abs(ex - sx)
        signX = 0
        dy = -abs(ey - sy)
        signY = 0
        error = dx + dy

        if not (
            # Making sure the coordinates are within bounds, if not raise ValueError
            0 <= sx < self.width
            and 0 <= sy < self.height
            and 0 <= ex < self.width
            and 0 <= ey < self.height
        ):
            raise ValueError("Line coordinates out of bounds")
        else:
            while True:
                if sx < ex:
                    signX = 1
                else:
                    signX = -1
                if sy < ey:
                    signY = 1
                else:
                    signY = -1

                self.set_pixel(sx, sy, color)
                e2 = 2 * error

                if e2 >= dy:
                    if sx == ex:
                        break
                    error = error + dy
                    sx = sx + signX
                if e2 <= dx:
                    if sy == ey:
                        break
                    error = error + dx
                    sy = sy + signY

    def rectangle(self, tx: int, ty: int, bx: int, by: int, color: rgba):
        if not (
            # Making sure the coordinates are within bounds, if not raise ValueError
            0 <= tx < self.width
            and 0 <= ty < self.height
            and 0 <= tx < self.width
            and 0 <= ty < self.height
        ):
            raise ValueError("Line coordinates out of bounds")
        else:
            self.line(tx, ty, bx, ty, color)
            self.line(bx, ty, bx, by, color)
            self.line(bx, by, tx, by, color)
            self.line(tx, by, tx, ty, color)

            for x in range(min(bx, tx), max(tx, bx) + 1):
                for y in range(min(by, ty), max(by, ty) + 1):
                    self.set_pixel(x, y, color)

    def clear(self, colour):
        self._rgba_data[:] = colour
