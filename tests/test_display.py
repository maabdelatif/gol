import matplotlib
import numpy as np
import pytest

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from game_of_life import GameOfLife
from game_of_life.cli import main
from game_of_life.display import Display


@pytest.fixture(autouse=True)
def headless(monkeypatch):
    monkeypatch.setattr(plt, "pause", lambda interval: None)
    monkeypatch.setattr(plt, "show", lambda **kwargs: None)
    yield
    plt.close("all")


def test_run_draws_until_extinct():
    display = Display(GameOfLife([[1, 1]]))
    display.run(interval=1)
    assert not np.any(display.image.get_array())
    assert display.axis.get_title() == "Extinct after 1 generations"


def test_run_stops_when_window_is_closed(monkeypatch):
    game = GameOfLife(np.ones((2, 2)))  # a still life, so it never goes extinct
    display = Display(game)

    def close_after_three(interval):
        if game.generation == 3:
            plt.close(display.figure)

    monkeypatch.setattr(plt, "pause", close_after_three)
    display.run(interval=1)
    assert game.generation == 3


def test_cli_runs():
    main(["--size", "5", "--density", "0"])


@pytest.mark.parametrize("args", [["--size", "0"], ["--density", "2"], ["--interval", "0"]])
def test_cli_rejects_invalid_arguments(args):
    with pytest.raises(SystemExit) as error:
        main(args)
    assert error.value.code == 2
