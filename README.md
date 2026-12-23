# Conway's Game of Life

A Python implementation of [Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), rendered live with `matplotlib`.

The grid starts populated with randomly weighted live/dead cells, then evolves generation by generation according to the standard rules:

- A live cell with fewer than 2 live neighbours dies (underpopulation)
- A live cell with 2 or 3 live neighbours survives
- A live cell with more than 3 live neighbours dies (overpopulation)
- A dead cell with exactly 3 live neighbours becomes alive (reproduction)

Cells beyond the edge of the grid count as dead. The simulation runs until no live cells remain or you close the window.

## Usage

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv run game-of-life
```

This opens a 50x50 grid and advances one generation every 2 seconds. To change that:

```bash
uv run game-of-life --size 80 --density 0.5 --interval 0.1 --seed 42
```

Without uv, run `pip install .` and then `game-of-life`.

## Development

```bash
uv run pytest
uv run ruff check
uv run ruff format
```

- `src/game_of_life/life.py`: simulation rules, with no display code
- `src/game_of_life/display.py`: matplotlib window
- `src/game_of_life/cli.py`: command-line options
