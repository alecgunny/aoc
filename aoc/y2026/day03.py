from aoc.parsers import parse_input


def get_corners(row: int, col: int, row_step: int, col_step: int) -> bool:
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
    for (row, col) in list(grid.trees):
        margin = min(grid.margins(row, col))
        for i in range(1, margin):
            if grid.check_square(row, col, 0, i):
                count += 1
    return count


@parse_input(Grid)
def puzzle2(grid: Grid) -> int:
    count = 0
    for (row, col) in list(grid.trees):
        _, xmargin = grid.margins(row, col)
        for col_step in range(1, xmargin):
            # check up to the largest diagonal square this grid could fit
            max_row_step = min(grid.num_rows - row - col_step, col + 1)

            # row_step == 0 checks the axis-aligned case
            for row_step in range(0, max_row_step):
                if grid.check_square(row, col, row_step, col_step):
                    count += 1
    return count
