from _pytest.monkeypatch import V
import pytest

# The library that runs the test
# Note that test_ in test__Image.py tells python to run this file as a test.
from image import Image, ImageAccessError, rgba
import random

# Imports our classes of our package .


@pytest.fixture
# fixture is a reusable function that returns a value that can be used in tests.
# This means 'red' is a fixture that will return a rgba object with red color when called in this test.
# This is used for testing Option 3 of our Union (passing an instance instead of a tuple)
def red() -> rgba:
    return rgba(255, 0, 0)


def test_rgba_defaults():
    # Test that when passed no arguments, we default to black with full alpha
    """Test that we default to black with full alpha"""
    c = rgba()
    assert (c.r, c.g, c.b, c.a) == (0, 0, 0, 255)


def test_rgba_custom():
    # Test that when passed valid arguments, we create a rgba object with the correct values
    """test init from other values"""
    c = rgba(255, 0, 128, 56)
    assert (c.r, c.g, c.b, c.a) == (255, 0, 128, 56)


def test_as_tuple(red):
    # Remember our fixture red() returns a rgba object with red color
    # The object is used to test the as_tuple method , it should return the values of the rgba object
    assert red.as_tuple() == (255, 0, 0, 255)


@pytest.mark.parametrize(
    "arg,value",
    [("r", -1), ("g", 256), ("b", 1000), ("a", -1000), ("r", 25.0), ("b", "one")],
)
# pytest.mark.parametrize creates a dict "arg,value" with the values of the tuples that we want to test
# It lets us run the test multiple times to test different values, all should raise ValueError
def test_invalid_values(arg, value):
    with pytest.raises(ValueError):
        kwargs = {arg: value}
        rgba(**kwargs)


@pytest.fixture
# Same logic as 'red' object. Returns an Image object with width 10 and height 10
# reusable for testing purposes
def small_image():
    return Image(10, 10)


@pytest.fixture
# Fixture to create an Image object with width 10 and height 10 and red color
def red_image() -> Image:
    return Image(10, 10, rgba(255, 0, 0))


@pytest.fixture
# Fixture to create an Image object with width 10 and height 10 and green color
def green_image() -> Image:
    return Image(10, 10, rgba(0, 255, 0))


@pytest.fixture
# Fixture to create an Image object with width 10 and height 10 and blue color
def blue_image() -> Image:
    return Image(10, 10, rgba(0, 0, 255))


def test_get_pixel(red_image, green_image, blue_image):
    # We call our fixtures and use get_pixel to read them
    for y in range(red_image.width):
        for x in range(red_image.height):
            r, g, b, a = red_image.get_pixel(x, y)
            assert r == 255
            assert g == 0
            assert b == 0
            assert a == 255

    for y in range(green_image.width):
        for x in range(green_image.height):
            r, g, b, a = green_image.get_pixel(x, y)
            assert r == 0
            assert g == 255
            assert b == 0
            assert a == 255

    for y in range(blue_image.width):
        for x in range(blue_image.height):
            r, g, b, a = blue_image.get_pixel(x, y)
            assert r == 0
            assert g == 0
            assert b == 255
            assert a == 255

    with pytest.raises(IndexError):
        # raise Index error if rgba in fixture values are not valid
        red_image.get_pixel(200, 300)


def test_default_image_ctor():
    # Tests default image constructor (__init__)
    # Creates an Image with dimension values and tests these get stored correctly
    img = Image(20, 10)
    assert img.width == 20
    assert img.height == 10


def test_size_change_exception(small_image):
    # Tests that the width and height attributes are read-only
    # uses small_image fixture as the Image object with width 10 and height 10, this cannot be changed
    # When attempting to change (small_image.width/height = 100), an ImageAccessError should be raised
    with pytest.raises(ImageAccessError):
        small_image.width = 100
    with pytest.raises(ImageAccessError):
        small_image.height = 100


def test_save():
    # Creates an Image with width and height and stores rgba values in different ways
    # Uses save function to actually save the images in a file
    # It should return 4 png files
    img = Image(1024, 1024)
    img.save("test.png")
    img = Image(1024, 1024, (255, 0, 0, 255))
    img.save("red.png")
    img = Image(1024, 1024, rgba(0, 255, 0, 255))
    img.save("green.png")
    img = Image(1024, 1024, rgba(0, 0, 255, 255))
    img.save("blue.png")


def test_set_pixel():
    # test all cases in our set_pixel function
    # What it does is set the pixel at a given position to a given color
    # Then its read with get_pixel for verification
    img = Image(3, 2)
    img.set_pixel(0, 0, rgba(255, 0, 0))
    img.set_pixel(1, 0, (0, 255, 0))
    img.set_pixel(2, 0, (0, 0, 255, 255))
    r, g, b, a = img.get_pixel(0, 0)
    assert (r, g, b, a) == (255, 0, 0, 255)
    r, g, b, a = img.get_pixel(1, 0)
    assert (r, g, b, a) == (0, 255, 0, 255)
    r, g, b, a = img.get_pixel(2, 0)
    assert (r, g, b, a) == (0, 0, 255, 255)

    img.set_pixel(0, 1, rgba(255, 0, 0, 128))
    img.set_pixel(1, 1, (0, 255, 0, 55))
    img.set_pixel(2, 1, (0, 0, 255, 205))
    r, g, b, a = img.get_pixel(0, 1)
    assert (r, g, b, a) == (255, 0, 0, 128)
    r, g, b, a = img.get_pixel(1, 1)
    assert (r, g, b, a) == (0, 255, 0, 55)
    r, g, b, a = img.get_pixel(2, 1)
    assert (r, g, b, a) == (0, 0, 255, 205)
    img.save("rgbatest.png")


def test_line_horizontal():
    # Tests by doing a horizontal line in an Image
    # Uses get_pixel for verification
    # Exports an Image to see the result
    img = Image(5, 5)
    blue = rgba(0, 0, 255, 255)
    img.line(0, 2, 4, 2, blue)
    for x in range(5):
        assert tuple(map(int, img.get_pixel(x, 2))) == blue.as_tuple()
    img.save("line_H_test.png")


def test_line_vertical():
    # Tests by doing a vertical line in an Image
    # Uses get_pixel for verification
    # Exports an Image to see the result
    img = Image(5, 5)
    red = rgba(255, 0, 0, 255)
    img.line(2, 0, 2, 4, red)
    for y in range(5):
        assert tuple(map(int, img.get_pixel(2, y))) == red.as_tuple()
    img.save("line_V_test.png")


def test_multiple_lines():
    # Tests by doing multiple lines in an Image
    # Exports an Image to see the result
    img = Image(500, 500)
    for _ in range(1000):
        rand_color = rgba(
            random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
        )
        img.line(
            random.randint(0, 499),
            random.randint(0, 499),
            random.randint(0, 499),
            random.randint(0, 499),
            rand_color,
        )
    img.save("rand_lines_test.png")


def test_line_out_of_bounds():
    # Tests our Value Error for values out of Image range
    img = Image(5, 5)
    with pytest.raises(ValueError):
        img.line(-1, 0, 5, 0, rgba(255, 0, 0, 255))
        img.line(0, -1, 0, 5, rgba(0, 255, 0, 255))
        img.line(5, 0, -1, 0, rgba(0, 0, 255, 255))
        img.line(0, 5, 0, -1, rgba(255, 255, 0, 255))


def test_rectangle():
    img = Image(100, 100)
    green = rgba(0, 255, 0, 255)
    img.rectangle(20, 80, 70, 30, green)
    for i in range(100, 100):
        assert tuple(map(int, img.get_pixel(i, i))) == green.as_tuple()
    img.save("Rectangle_test.png")


def test_multiple_rectangles():
    img = Image(500, 500)
    for _ in range(1000):
        rand_color = rgba(
            random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
        )
        img.rectangle(
            random.randint(0, 499),
            random.randint(0, 499),
            random.randint(0, 499),
            random.randint(0, 499),
            rand_color,
        )
    img.save("rand_rectangles_test.png")


def test_rectangle_out_of_bounds():
    img = Image(100, 100)
    with pytest.raises(ValueError):
        img.rectangle(-100, 0, 50, 0, rgba(255, 0, 0, 255))
        img.rectangle(0, -150, 0, 40, rgba(0, 255, 0, 255))
        img.rectangle(500, 0, 50, 0, rgba(0, 0, 255, 255))
        img.rectangle(0, 100, 0, 80, rgba(255, 255, 0, 255))
