from aoc.parsers import parse_input


def get_corners(row: int, col: int, row_step: int, col_step: int) -> set:
    """
    Corners of a square whose top-left corner is at (row, col) and whose
    top-right corner is at (row + row_step, col + col_step). Note that setting
    row_step to 0 corresponds to the axis-aligned case.
    """
    assert col_step > 0
    return set([
        (row + row_step, col + col_step),
        (row + col_step, col - row_step),
        (row + row_step + col_step, col + col_step - row_step)
    ])


class Grid:
    def __init__(self, input: str):
        rows = input.splitlines(keepends=False)
        self.num_rows = len(rows)
        self.num_cols = len(rows[0])
        self.trees = set(
            [(j, i) for j, row in enumerate(rows) for i, col in enumerate(row) if col == "#"]
        )

    def margins(self, row: int, col: int) -> tuple[int, int]:
        return self.num_rows - row, self.num_cols - col

    def check_square(self, row: int, col: int, row_step: int, col_step: int) -> bool:
        corners = get_corners(row, col, row_step, col_step)
        return not bool(corners - self.trees)


@parse_input(Grid)
def puzzle1(grid: Grid) -> int:
    count = 0
    for (row, col) in grid.trees:
        margin = min(grid.margins(row, col))
        for i in range(1, margin):
            if grid.check_square(row, col, 0, i):
                count += 1
    return count


@parse_input(Grid)
def puzzle2(grid: Grid) -> int:
    count = 0
    for (row, col) in grid.trees:
        _, xmargin = grid.margins(row, col)
        for col_step in range(1, xmargin):
            # check up to the largest diagonal square this grid could fit
            max_row_step = min(grid.num_rows - row - col_step, col + 1)

            # row_step == 0 checks the axis-aligned case
            for row_step in range(0, max_row_step):
                if grid.check_square(row, col, row_step, col_step):
                    count += 1
    return count


# Faster solutions written by me but obtained through soliciting feedback
# in a conversation with Claude. On my personal mac this brought puzzle1
# down from 17.3 to 0.65ms, and puzzle2 down from 590ms to 27ms
from itertools import combinations, product

class FastGrid:
    def __init__(self, input: str):
        rows = input.splitlines(keepends=False)
        self.num_rows = len(rows)
        self.num_cols = len(rows[0])

        # need two canonical representations:
        # 1. `rows` maps row indices to column indices containing trees, which we
        #    can use to speed up searches particularly for axis-aligned squares. Implementing
        #    column indices as a list so that we can be assured the indices are ordered and reduce
        #    the number of combinations we need to loop over.
        # 2. `trees` is the same set[tuple] representation we had in the first implementation,
        #    which we still need because the list implementation of column indices makes membership
        #    lookups slower
        self.rows: dict[int, list] = {}
        self.trees: set[tuple] = set()
        for i, row in enumerate(rows):
            idx = [(i, j) for j, col in enumerate(row) if col == "#"]
            if idx:
                self.rows[i] = [i[1] for i in idx]
                self.trees.update(idx)

    def count_squares_in_row(self, row: int):
        """Count the squares whose top-left corner originates in this row."""
        cols = self.rows[row]
        count = 0
        for col1, col2 in combinations(cols, 2):
            size = col2 - col1
            if row + size > self.num_rows:
                continue
            if (row + size, col1) in self.trees and (row + size, col2) in self.trees:
                count += 1
        return count


@parse_input(FastGrid)
def puzzle1_fast(grid: FastGrid) -> int:
    return sum(grid.count_squares_in_row(i) for i in grid.rows)


@parse_input(FastGrid)
def puzzle2_fast(grid: FastGrid) -> int:
    count = sum(grid.count_squares_in_row(i) for i in grid.rows)
    for row1, row2 in combinations(grid.rows, 2):
        for col1, col2 in product(grid.rows[row1], grid.rows[row2]):
            if col2 <= col1:
                continue
            row_step, col_step = row2 - row1, col2 - col1

            bottom_right = (row1 + col_step, col1 - row_step)
            if bottom_right not in grid.trees:
                continue

            bottom_left = (row1 + row_step + col_step, col1 + col_step - row_step)
            if bottom_left in grid.trees:
                count += 1
    return count
