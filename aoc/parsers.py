"""
Common input parser functions. One-off parsers can live with individual solutions.
"""

from typing import TypeVar
from collections.abc import Callable
from functools import wraps

T = TypeVar("T", bound=type)


def parse_input(
    preprocessor: Callable[[str], T]
) -> Callable[[Callable[[T], str | int]], Callable[[str], str | int]]:
    """
    Puzzle solution decorator that you can use with any of the parsers
    below to map the raw input text to a desired input type.
    """

    def wrapper(func: Callable[[T], str | int]) -> Callable[[str], str | int]:
        @wraps(func)
        def wrapped(input: str) -> None:
            result = preprocessor(input)
            if isinstance(result, tuple):
                return func(*result)
            return func(result)
        return wrapped
    return wrapper


def splitlines(t: Callable[[str], T]) -> Callable[[str], list[T]]:
    """
    Make an input parser function that splits the input on newlines
    and maps each newline to the indicated type `t`.
    """

    def func(input: str) -> list[T]:
        return list(map(t, input.splitlines()))
    return func
