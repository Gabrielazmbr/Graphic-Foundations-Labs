# Noise Image Generator

![Noise Simulation](media/imageNoise.gif)

This is a Python script that generates a sequence of random noise images.

## What it does
- Creates a 512x512 image per frame
- Fills each pixel with a random RGB color
- Saves 100 frames as PNG files in `media/example/`

## Notes
- Uses a custom Image class for pixel manipulation
- Each run produces different random noise (unless a seed is enabled)