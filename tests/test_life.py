import numpy as np
import pytest

from game_of_life import GameOfLife


def test_all_eight_neighbours_are_counted():
    game = GameOfLife(np.ones((3, 3)))
    assert game.neighbour_counts().tolist() == [[3, 5, 3], [5, 8, 5], [3, 5, 3]]


@pytest.mark.parametrize("alive", [True, False])
@pytest.mark.parametrize("neighbours", range(9))
def test_rules(alive, neighbours):
    cells = np.zeros(9, dtype=bool)
    cells[[0, 1, 2, 3, 5, 6, 7, 8][:neighbours]] = True
    cells[4] = alive
    game = GameOfLife(cells.reshape(3, 3))
    game.step()
    assert game.grid[1, 1] == (neighbours == 3 or (alive and neighbours == 2))


def test_block_is_stable():
    block = np.pad(np.ones((2, 2), dtype=bool), 1)
    game = GameOfLife(block)
    game.step()
    assert np.array_equal(game.grid, block)


def test_blinker_oscillates():
    blinker = np.zeros((5, 5), dtype=bool)
    blinker[2, 1:4] = True
    game = GameOfLife(blinker)
    game.step()
    assert np.array_equal(game.grid, blinker.T)
    game.step()
    assert np.array_equal(game.grid, blinker)
    assert game.generation == 2


def test_glider_moves_diagonally():
    glider = np.zeros((8, 8), dtype=bool)
    glider[:3, :3] = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]
    game = GameOfLife(glider)
    for _ in range(4):
        game.step()
    assert np.array_equal(game.grid, np.roll(glider, (1, 1), axis=(0, 1)))


def test_edges_do_not_wrap():
    cells = np.zeros((5, 5), dtype=bool)
    cells[0, 1:4] = True
    game = GameOfLife(cells)
    game.step()
    assert not game.grid[4].any()


def test_extinction():
    game = GameOfLife([[1]])
    assert not game.is_extinct
    game.step()
    assert game.is_extinct


def test_random_is_reproducible_and_respects_density():
    first, second = (GameOfLife.random(20, seed=1) for _ in range(2))
    assert first.grid.shape == (20, 20)
    assert np.array_equal(first.grid, second.grid)
    assert GameOfLife.random(5, density=0).is_extinct
    assert GameOfLife.random(5, density=1).grid.all()


@pytest.mark.parametrize("kwargs", [{"size": 0}, {"size": 5, "density": 1.5}])
def test_random_rejects_invalid_arguments(kwargs):
    with pytest.raises(ValueError):
        GameOfLife.random(**kwargs)


def test_rejects_non_2d_cells():
    with pytest.raises(ValueError):
        GameOfLife([1, 0, 1])
