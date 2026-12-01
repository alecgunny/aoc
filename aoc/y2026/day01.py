import math
from collections import Counter

from aoc.parsers import splitlines, parse_input

parser = splitlines(int)


def sort_ids(ids: list[int]) -> list[int]:
    return [i[0] for i in Counter(ids).most_common()]


@parse_input(parser)
def puzzle1(ids: list[int]) -> int:
    sorted_ids = sort_ids(ids)
    return math.prod(sorted_ids[:3])


@parse_input(parser)
def puzzle2(ids: list[int]) -> int:
    sorted_ids = sort_ids(ids)
    return math.prod(sorted_ids[-3:])
