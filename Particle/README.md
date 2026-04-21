
# Particle Simulation

![Particle Simulation inside Houdini](media/particle_example.gif)

A simple Python-based particle system simulation that exports animation frames to Houdini geometry formats. 

## Overview

This project simulates a basic particle emitter that generates particles with random velocities, colors, and lifespans. As the simulation advances, gravity is applied, and particles are updated and respawned upon dying. The project provides two ways to output the simulation:

1. **Standard Python:** Outputs standard ASCII `.geo` files using custom string formatting.
2. **Houdini Python (`hython`):** Uses the Houdini Object Model (`hou`) to construct and export optimized `.bgeo` files natively.

## Project Structure

- **`main.py`**: The standard Python entry point. Initializes the emitter and runs the simulation loop, manually writing ASCII `.geo` files for each frame.
- **`houdini_version.py`**: An alternative Houdini-specific script meant to be run with `hython`. It leverages the `hou` library to generate native `Geometry` objects, point attributes, and outputs `.bgeo` files.
- **`Emitter.py`**: Contains the `Emitter` class handling particle generation, updating physics (gravity, life, size), and the custom `.geo` file export logic.
- **`Particle.py`**: A dataclass defining the properties of individual particles (position, direction, colour, life, max life, size).
- **`Vec3.py`**: A custom 3D vector math class used for positions and velocities.
- **`Random.py`**: Helper methods for generating random vectors and values.

## Requirements

The project uses `uv` for standard dependency management and requires **Python 3.13+**. 

Dependencies:
- `ncca-ngl` (>=0.2.5)
- `numpy` (>=2.3.4)

*Note: Running `houdini_version.py` requires a valid Houdini installation and must be executed using Houdini's Python environment (`hython`).*

## Usage

### Standard Python Execution
You can run the standard ASCII `.geo` simulation using `uv`:

```bash
uv run main.py
