"""Matplotlib display for the simulation."""

import matplotlib.pyplot as plt

from game_of_life.life import GameOfLife


class Display:
    """Draws a game in a window."""

    def __init__(self, game: GameOfLife) -> None:
        self.game = game
        rows, cols = game.grid.shape
        self.figure, self.axis = plt.subplots(layout="tight")
        self.image = self.axis.imshow(
            game.grid, cmap="binary", vmin=0, vmax=1, extent=(0, cols, 0, rows)
        )
        self.axis.hlines(range(rows + 1), 0, cols, color="black", linewidth=1)
        self.axis.vlines(range(cols + 1), 0, rows, color="black", linewidth=1)
        self.axis.axis("off")
        self.draw()

    @property
    def is_open(self) -> bool:
        return plt.fignum_exists(self.figure.number)

    def draw(self) -> None:
        self.image.set_data(self.game.grid)
        self.axis.set_title(f"Generation {self.game.generation}")

    def run(self, interval: float) -> None:
        """Animate until the window is closed or no live cells remain."""
        plt.pause(interval)
        while self.is_open and not self.game.is_extinct:
            self.game.step()
            self.draw()
            plt.pause(interval)
        if self.is_open:
            self.axis.set_title(f"Extinct after {self.game.generation} generations")
            plt.show(block=True)
