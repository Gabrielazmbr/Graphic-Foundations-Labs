# ParticleGUI

![Particle Simulation GUI](MEDIA/example.gif)

A Python interactive particle system viewer built with PySide6 and OpenGL (via the `ncca-ngl` package). It features a NumPy particle emitter integrated with a custom GUI for real-time adjustments of particle properties and a First Person Camera to navigate the 3D scene.

## Features

- **Real-Time Particle Simulation**: Uses NumPy for vectorized, high-performance updates of particle positions, velocities, lifetimes, and colors.
- **Interactive UI**: A PySide6 GUI (loaded via `MainWidget.ui`) to tweak parameters like:
  - Max Alive Particles
  - Particles per Frame
  - Particle Lifetime
  - Emitter Position
- **OpenGL Rendering**: Point-sprite based rendering of particles using modern OpenGL (GLSL shaders, Vertex Array Objects).
- **First-Person Camera**: Move around the scene dynamically:
  - Click and drag the mouse to look around.
  - Arrow keys to move forward, backward, left, and right.
  - `W` to toggle wireframe mode.
  - `S` to switch back to filled polygon mode.
  - `A` to toggle animation on/off.

## Prerequisites

- **Python**: `>=3.13`
- The project leverages [uv](https://github.com/astral-sh/uv) for dependency management and fast environment execution.

Dependencies are defined in `pyproject.toml` and include `ncca-ngl>=0.3.4` (which manages PySide6, PyOpenGL, and NumPy).

## Installation and Usage

The easiest way to run the application is by using `uv`, which is also configured in the main script's shebang to automatically manage and install dependencies into an isolated environment before running.

1. Ensure `uv` is installed on your system.
2. Clone this repository and navigate to the `ParticleGUI` directory.
3. Run the main script:

```bash
cd ParticleGUI
./main.py
