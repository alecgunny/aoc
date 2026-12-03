from contextlib import redirect_stdout
from io import StringIO

import pytest

from aoc.cli import run

answers = {
    2024: {
        1: [2344935, 27647262],
        2: [213, 285],
        3: [166905464, 72948684],
        4: [2569, 1998],
        5: [4609, 5723],
        6: [5312, 1748],
    },
    2026: {
        1: [43206436, 69086280],
        2: [3645, 5887],
        3: [281, 944]
    },
}

cases = [
    pytest.param(year, day, puzzle, answer, id=f"{year}-day{day:02d}-puzzle{puzzle}")
    for year, days in answers.items()
    for day, puzzles in days.items()
    for puzzle, answer in enumerate(puzzles, start=1)
]


@pytest.mark.parametrize("year,day,puzzle,answer", cases)
def test_answer_correct(year: int, day: int, puzzle: int, answer: int):
    f = StringIO()
    with redirect_stdout(f):
        run(day, puzzle, year)
    assert f.getvalue().strip() == str(answer)
