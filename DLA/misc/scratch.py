#!/usr/bin/env -S uv run --script


def color_ramp(start_color: tuple, end_color: tuple, steps: int):
    # Assume both colors are (R, G, B, A)
    for i in range(steps + 1):
        f = i / steps
        rgb = tuple(
            int(start + (end - start) * f)
            for start, end in zip(start_color[:3], end_color[:3])
        )
        alpha = start_color[3]  # or end_color[3], or any fixed value you want
        yield rgb + (alpha,)


# Example usage:
for color in color_ramp((0, 0, 0, 128), (255, 255, 255, 128), 5):
    print(color)
