"""Command-line entry point."""

import argparse
import contextlib
from collections.abc import Sequence

from game_of_life.display import Display
from game_of_life.life import GameOfLife


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="game-of-life", description="Conway's Game of Life")
    parser.add_argument("--size", type=int, default=50, help="grid side length (default: 50)")
    parser.add_argument(
        "--density", type=float, default=0.3, help="initial share of live cells (default: 0.3)"
    )
    parser.add_argument(
        "--interval", type=float, default=2.0, help="seconds between generations (default: 2)"
    )
    parser.add_argument("--seed", type=int, help="random seed, for reproducible runs")
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.interval <= 0:
        parser.error("interval must be greater than 0")
    try:
        game = GameOfLife.random(args.size, args.density, args.seed)
    except ValueError as error:
        parser.error(str(error))
    with contextlib.suppress(KeyboardInterrupt):
        Display(game).run(args.interval)
