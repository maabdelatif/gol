# Conway's Game of Life

A Python implementation of [Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), rendered live with `matplotlib`.

The grid starts populated with randomly weighted live/dead cells, then evolves generation by generation according to the standard rules:

- A live cell with fewer than 2 live neighbours dies (underpopulation)
- A live cell with 2 or 3 live neighbours survives
- A live cell with more than 3 live neighbours dies (overpopulation)
- A dead cell with exactly 3 live neighbours becomes alive (reproduction)

The simulation runs until no live cells remain, at which point it waits for a keypress before exiting.

## Requirements

- Python 3
- `matplotlib`
- `numpy`

Install dependencies with:

```bash
pip install matplotlib numpy
```

## Usage

Run the simulation:

```bash
./GameOfLife.py
```

or

```bash
python3 GameOfLife.py
```

This opens a 50x50 grid in a `matplotlib` window and steps through generations automatically, pausing 2 seconds between updates.

## Running Tests

```bash
python3 -m unittest discover Tests
```
