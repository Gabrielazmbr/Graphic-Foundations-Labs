#  Diffusion-Limited Aggregation (DLA) Simulation

![DLA Simulation](MEDIA/GIFS/sim_01.gif)

A Python-based implementation of a **Diffusion-Limited Aggregation (DLA)** system that generates organic growth patterns using random walkers.

This project explores procedural simulation techniques commonly used in **VFX, technical art, and generative systems**.

---

## Overview

DLA simulates particles undergoing a random walk until they stick to an existing structure. Over time, this produces complex branching patterns similar to:

- Snowflakes  
- Crystal growth
- Lightning 
- Coral structures

---

## Features

![DLA Simulation](MEDIA/GIFS/sim_02.gif)

- Random-walk particle simulation  
- Configurable resolution (width/height)  
- Frame-by-frame image output (PNG sequence)  
- Multiple seeding strategies:
  - Edge-based growth  
  - Full-border growth  
  - Circular seed (radial growth)  
- Safe boundary handling (no crashes on out-of-bounds access)  
- Compatible with image sequences for animation (e.g. FFmpeg, Houdini)

---

## How It Works

![DLA Simulation](MEDIA/GIFS/sim_03.gif)

1. **Initialization**
   - A seed structure is created (edges or circle)
   - Two buffers are used:
     - `sim_data`: simualtes state  
     - `output_image` : renders result  

2. **Particle Simulation**
   - A particle spawns (typically at the boundary)
   - It performs a random walk (8 directions)
   - If it touches an occupied pixel it sticks

3. **Growth**
   - The structure expands as more particles attach
   - Images are saved periodically to build an animation

---

## Usage

Run the script:

```bash
./DLA.py
```
Or with arguments:
```bash
./DLA.py -o ./output -n Sim -w 400 -ht 400
```

## Output

The program generates a sequence of PNG images:
```bash
output/example/Sim.0000.png
output/example/Sim.0001.png
output/example/Sim.0002.png
...
```

## Seeding Strategies
1. **Edge Seeding**: Growth starts from one side of the frame.

2. **Full Border Seeding**: All edges are initialized → growth moves inward from all directions.

3. **Circular Seeding**: A circle is placed at the center → produces radial, snowflake-like patterns.

## Key Concepts
- Random Walk: Particles move randomly in discrete steps

- Aggregation: Particles stick when touching existing structure

- Bounds Safety: All pixel access is validated to avoid crashes

- Separation of Concerns: Simulation data vs render output


