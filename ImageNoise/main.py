#!/usr/bin/env -S uv run --script
import random
from pathlib import Path
from typing import Tuple

from image import Image, rgba


def rand_rgb() -> Tuple[int, int, int]:
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return rgba(r, g, b)


def random_position(width: int, height: int) -> Tuple[int, int]:
    x = random.randint(0, width)
    y = random.randint(0, height)
    return (x, y)


def main():
    output_path = Path("media") / "example"
    output_path.mkdir(parents=True, exist_ok=True)
    for frame in range(100):
        img = Image(512, 512)
        # random.seed(134)
        for y in range(img.width):
            for x in range(img.width):
                colour = rand_rgb()
                img.set_pixel(x, y, colour)
        file = output_path / f"test{frame:04}.png"
        img.save(file)


if __name__ == "__main__":
    main()
