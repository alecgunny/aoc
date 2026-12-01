Solutions to Advent of Code puzzles, organized by year (`aoc/y2024`, `aoc/y2026`, ...).

# My personal rules
- No AI usage for solutions. Strictly using Claude for CLI helpers and other infra stuff that help make starting each day more frictionless.
- Stick to stdlib as much as possible in solutions. Visibility helpers like `tqdm` are fair game for keeping track of how long solutions will take or if they're stuck somehow.
- Puzzles that can be obviously framed as matrix problems are fair to use `numpy` on, since practicing how to efficiently array-ify a problem is a fun and useful exercise in and of itself.

# Setup
Install [uv](https://docs.astral.sh/uv/) and [direnv](https://direnv.net/), then from the repo root run

```console
direnv allow
```

This installs the project into `.venv` and puts it on your `PATH` whenever you're in this directory, so `aoc`, `python` and `pytest` work without `uv run`.
Without direnv, run `uv sync` and prefix the commands below with `uv run`.

Puzzle inputs are downloaded using your Advent of Code session cookie.
While logged in to [adventofcode.com](https://adventofcode.com), open your browser's developer tools, find the `session` cookie under the site's stored cookies, and put its value in a `.env` file in the repo root:

```console
AOC_COOKIE=<session cookie>
```

direnv loads this automatically, and `.env` is git-ignored.
The cookie expires after about a month, so expect to refresh it each December.
Inputs are cached in `.cache/` after the first download.

# Usage
Solve a puzzle with `aoc run <day> <puzzle>`. The year defaults to the current year.

```console
aoc run 1 1               # day 1, puzzle 1 of this year
aoc run 1 2 --year 2024   # day 1, puzzle 2 of 2024
```

Preview the first lines of a day's input with `aoc fetch`:

```console
aoc fetch 1 --head 5
```

Run `aoc --help` or `aoc run --help` for all options.

# Adding a solution
Create `aoc/y<year>/day<NN>.py` (or a `day<NN>/` package), with the day zero-padded to two digits, defining `puzzle1` and `puzzle2`.
Each takes the raw input string and returns the answer.
The `parse_input` decorator and helpers in `aoc/parsers.py` convert the raw input to a more useful type:

```python
from aoc.parsers import parse_input, splitlines


@parse_input(splitlines(int))
def puzzle1(numbers: list[int]) -> int:
    ...
```

# Testing
Known answers live in `tests/test_answers.py`, keyed by year, then day.
Each puzzle runs as its own test case, named like `2026-day01-puzzle2`, so `-k` selects a subset:

```console
pytest                  # everything (slow)
pytest -k 2026          # one year
pytest -k 2026-day01    # one day
```
