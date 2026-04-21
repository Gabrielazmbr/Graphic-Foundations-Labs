import random

import numpy as np
from ncca.ngl import Vec3


class Emitter:
    _GRAVITY = np.array((0.0, -9.81, 0.0), dtype=np.float32)

    def __init__(
        self, position: Vec3, num_particles: int, max_alive: int, max_per_frame: int, life_range: tuple[int, int]
    ):
        self.max_per_frame = max_per_frame
        self.life_range = life_range
        self._position = position
        self._position_np = position.to_numpy()
        self._num_particles = num_particles
        self.position = np.zeros((self._num_particles, 3), dtype=np.float32)  # x,y,z
        self.direction = np.zeros((self._num_particles, 3), dtype=np.float32)  # x,y,z
        self.colour = np.zeros((self._num_particles, 3), dtype=np.float32)  # r,g,b

        self.life = np.zeros((self._num_particles,), dtype=int)  # x,y,z
        self.max_life = np.zeros((self._num_particles,), dtype=int)  # x,y,z
        self.size = np.zeros((self._num_particles,), dtype=np.float32)  # x,y,z
        self.alive = np.full(self.num_particles, False, dtype=np.bool)
        self.max_alive = max_alive
        self._init_particles()

    @property
    def emitter_position(self):
        return self._position

    @emitter_position.setter
    def emitter_position(self, value):
        self._position = value
        self._position_np = self.position.to_numpy()

    def _init_particles(self):
        num_to_create = self.max_alive  # random.randint(10, 50)
        indices = np.arange(num_to_create)
        self._respawn_particles(indices)

    def _respawn_particles(self, indices):
        # init particles vectorized.
        if len(indices) == 0:
            return
        idx = np.asarray(indices, dtype=int)
        count = idx.size
        EMIT_DIR = np.array((0.0, 1.0, 0.0), dtype=np.float32)
        SPREAD = 15.0
        rand_pos = np.random.rand(count, 1)
        # Now create a direction vector.
        rand_normals = np.random.normal(size=(count, 3))
        norms = np.linalg.norm(rand_normals, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        rand_unit = rand_normals / norms
        # Build our dir
        directions = EMIT_DIR * rand_pos + rand_unit * SPREAD
        directions[:, 1] = np.abs(directions[:, 1])

        # positions at start so from pos
        positions = np.tile(self._position_np.reshape(1, 3), (count, 1))
        colours = np.random.rand(count, 3)
        life = np.zeros(count, dtype=int)
        max_life = np.random.randint(self.life_range[0], self.life_range[1], size=count, dtype=int)
        size = np.full(count, 0.01, dtype=np.float32)

        self.position[idx] = positions
        self.direction[idx] = directions
        self.colour[idx] = colours
        self.life[idx] = life
        self.max_life[idx] = max_life
        self.size[idx] = size

    def update(self, dt: float):
        alive_particles = np.where(self.alive == True)[0]

        self.direction[alive_particles] += Emitter._GRAVITY * (dt * 0.5)
        self.position[alive_particles] += self.direction[alive_particles] * dt
        self.life[alive_particles] += 1
        self.size[alive_particles] += 0.1
        # Create new particles if we are not at max_alive
        if np.count_nonzero(self.alive) <= self.max_alive:
            num_to_create = random.randint(0, self.max_per_frame)
            # find indices of dead (false) particles
            dead_indices = np.where(self.alive == False)[0]
            # select num_to_create from this list
            revive_indices = dead_indices[:num_to_create]
            # revive them
            self.alive[revive_indices] = True

        # Now respawn dead particles
        dead_mask = self.life > self.max_life
        if np.any(dead_mask) and np.any(self.alive):
            dead_indices = np.nonzero(dead_mask)[0]
            self._respawn_particles(dead_indices)
            self.alive[dead_mask] = False
        # print(f"Num Alive {np.count_nonzero(self.alive)}")

    @property
    def num_particles(self):
        return self._num_particles
