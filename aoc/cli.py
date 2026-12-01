import os
import importlib
import requests
from collections.abc import Callable
from datetime import datetime
from functools import cache
from typing import Literal

from jsonargparse import auto_cli

THIS_YEAR = datetime.now().year


def fetch_remote(year: int, day: int) -> str:
    cookie = os.environ.get("AOC_COOKIE")
    if cookie is None:
        raise EnvironmentError("Must specify AOC_COOKIE environment variable")
    response = requests.get(
        f"https://adventofcode.com/{year}/day/{day}/input", cookies={"session": cookie}
    )
    response.raise_for_status()
    return response.content.decode()


@cache
def read_input(year: int, day: int) -> str:
    cache_dir = ".cache"
    cache_file = os.path.join(cache_dir, f"{year}_{day}.txt")
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            input = f.read()
    else:
        input = fetch_remote(year, day)
        os.makedirs(cache_dir, exist_ok=True)
        with open(cache_file, "w") as f:
            f.write(input)
    return input


def fetch(day: int, year = THIS_YEAR, head: int | None = None) -> None:
    """
    Fetch the input for the puzzle of the given day/year of the AOC challenge.

    Args:
        day: Which challenge day to pull the input for
        year: Which AOC challenge year to pull the input for
        head: If specified, will preview the first `head` lines of the input file
    """
    input = read_input(year, day)
    if head is not None:
        print("\n".join(input.splitlines()[:head]))


def run(day: int, puzzle: Literal[1, 2], year: int = THIS_YEAR) -> None:
    """
    Run the solution to a given puzzle for a given day/year of the AOC challenge.

    Args:
        day: Which challenge day to run the solution for
        puzzle: Which puzzle solution to run for that day
        year: Which AOC challenge year to run the solution for
    """

    module = importlib.import_module(f"aoc.y{year}.day{day:02d}")
    input = read_input(year, day)
    func: Callable[[str], str | int] = getattr(module, f"puzzle{puzzle}")
    result = func(input)
    print(result)


def cli(args: list[str] | None = None) -> None:
    auto_cli([run, fetch], args=args, prog="Advent of Code")


if __name__ == "__main__":
    cli()
