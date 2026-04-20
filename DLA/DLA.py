#!/usr/bin/env -S uv run --script
#
import argparse
import random
from pathlib import Path

from image import Image, rgba


class DLA:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.sim_data = Image(self.width, self.height, (255, 255, 255, 255))
        self.output_image = Image(self.width, self.height, (128, 128, 128, 255))

    def save_image(self, fname: str) -> None:
        self.output_image.save(fname)

    def random_seed(self) -> None:
        """
        place a random seed inside the boundary with a=0
        """
        x = random.randint(1, self.width - 1)
        y = random.randint(1, self.height - 1)

        self.sim_data.set_pixel(x, y, (255, 255, 255, 0))
        self.output_image.set_pixel(x, y, (255, 0, 0, 255))

    def set_seed(self, x: int, y: int) -> None:
        self.sim_data.set_pixel(x, y, (255, 255, 255, 0))
        self.output_image.set_pixel(x, y, (255, 255, 255, 255))  # seeds color

    def _random_start(self) -> tuple[int, int]:
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            x = random.randint(0, self.width - 1)
            y = 0
        elif side == "bottom":
            x = random.randint(0, self.width - 1)
            y = self.height - 1
        if side == "left":
            x = 0
            y = random.randint(0, self.width - 1)
        if side == "right":
            x = self.width - 1
            y = random.randint(0, self.width - 1)

        x = random.randint(1, self.width - 1)
        y = random.randint(1, self.height - 1)
        return x, y

    def seed_circle(self, cx: int, cy: int, radius: int):
        for x in range(cx - radius, cx + radius + 1):
            for y in range(cy - radius, cy + radius + 1):
                # check bounds
                if x < 0 or x >= self.width or y < 0 or y >= self.height:
                    continue
                # circle equation
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius**2:
                    self.set_seed(x, y)

    def walk(self) -> bool:
        walking = True
        found = False
        x, y = self._random_start()
        # 1 loop until we either hit an edge or find a seed
        while walking:
            dx = random.choice([-1, 0, 1])
            dy = random.choice([-1, 0, 1])

            x += dx
            y += dy

            center_x = self.width // 2
            center_y = self.height // 2

            if x < center_x:
                dx += 0.2
            elif x > center_x:
                dx -= 0.2
            if y < center_y:
                dy += 0.2
            elif y > center_y:
                dy -= 0.2
            # check bounds and quit if edge is hit
            if x < 0 or x >= self.width or y < 0 or y >= self.height:
                print("hit edge")
                walking = False
                found = False
                break
            else:  # check for seed
                # 2 to move we just got -1 0 1
                for x_offset in [-1, 0, 1]:
                    for y_offset in [-1, 0, 1]:
                        # 3 get pixel at x,y does it have alpha 0 if so place and return else continue
                        nx = x + x_offset
                        ny = y + y_offset

                        if nx < 0 or nx >= self.width or ny < 0 or ny >= self.height:
                            continue

                        pixel_colour = self.sim_data.get_pixel(nx, ny)
                        if pixel_colour[3] == 0:
                            print("Found Seed")
                            self.sim_data.set_pixel(x, y, (255, 0, 0, 0))
                            self.output_image.set_pixel(x, y, (255, 255, 255, 255))
                            found = True
                            walking = False
                            break
        return found


def main(output_dir: str, file_name: str, width: int, height: int):
    sim = DLA(args.width, args.height)
    # One border
    """
    for x in range(width):
        sim.set_seed(x, height - 1)
    """
    # All Borders
    """
    for x in range(width):     # Top  Bottom
        sim.set_seed(x, 0)
        sim.set_seed(x, height - 1)
    for y in range(height):    # Left  Right
        sim.set_seed(0, y)
        sim.set_seed(width - 1, y)
    """

    # Circle Border
    cx = width // 2
    cy = height // 2
    sim.seed_circle(cx, cy, 20)  # 20–50

    output_path = Path(output_dir) / "example"
    output_path.mkdir(parents=True, exist_ok=True)
    frame_number = 0
    found_count = 0
    for _ in range(10000):
        if sim.walk():
            print("Found a seed")
            found_count += 1
            if found_count % 20 == 0:
                file = output_path / f"{file_name}.{frame_number:04}.png"
                sim.save_image(file)
                frame_number += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple DLA Simulation")
    parser.add_argument(
        "-o", "--output", type=str, default="./", help="output dir defaults to current"
    )
    parser.add_argument(
        "-n", "--name", type=str, default="Sim", help="output name for file"
    )
    parser.add_argument("-ht", "--height", type=int, default=400, help="height of sim")
    parser.add_argument("-w", "--width", type=int, default=400, help="height of sim")

    args = parser.parse_args()
    Path(args.output).mkdir(parents=True, exist_ok=True)
    main(args.output, args.name, args.width, args.height)
