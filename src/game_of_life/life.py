"""Simulation logic for Conway's Game of Life, independent of any display."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

type Grid = NDArray[np.bool_]


class GameOfLife:
    """A finite 2D board. Everything beyond the edges counts as dead."""

    def __init__(self, cells: ArrayLike) -> None:
        grid = np.array(cells, dtype=np.bool_)
        if grid.ndim != 2:
            raise ValueError(f"cells must be two-dimensional, got {grid.ndim} dimension(s)")
        self.grid: Grid = grid
        self.generation = 0

    @classmethod
    def random(cls, size: int, density: float = 0.3, seed: int | None = None) -> GameOfLife:
        """Create a size x size board where each cell is alive with probability `density`."""
        if size < 1:
            raise ValueError("size must be at least 1")
        if not 0 <= density <= 1:
            raise ValueError("density must be between 0 and 1")
        rng = np.random.default_rng(seed)
        return cls(rng.random((size, size)) < density)

    @property
    def is_extinct(self) -> bool:
        return not self.grid.any()

    def neighbour_counts(self) -> NDArray[np.uint8]:
        """Return the number of live neighbours (0-8) of every cell."""
        rows, cols = self.grid.shape
        padded = np.pad(self.grid, 1).astype(np.uint8)
        counts = np.zeros((rows, cols), dtype=np.uint8)
        for dx in range(3):
            for dy in range(3):
                if (dx, dy) != (1, 1):
                    counts += padded[dx : dx + rows, dy : dy + cols]
        return counts

    def step(self) -> None:
        """Advance the board by one generation."""
        counts = self.neighbour_counts()
        self.grid = (counts == 3) | (self.grid & (counts == 2))
        self.generation += 1
