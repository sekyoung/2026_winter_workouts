"""P12: Type hints and generics.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p12_typing_testing
Unfinished functions show up as skipped tests.
"""
from collections.abc import Callable, Iterable, Sequence
from typing import Generic, TypedDict, TypeVar

GIVEN = ["FlightPoint"]
STUB_STRIP_HINTS = True  # in exercises.py the hints are removed: adding them is the exercise
T = TypeVar("T")


def mean(xs):
    """Arithmetic mean; raise ValueError on an empty sequence."""
    raise NotImplementedError


def first(items):
    """First item, or None if empty. Generic: first(["a"]) is a str | None to the type checker."""
    raise NotImplementedError


def apply_all(fs, x):
    """[f(x) for f in fs]."""
    raise NotImplementedError


class Stack(Generic[T]):
    """A typed LIFO stack: push(item: T) -> None, pop() -> T (IndexError if empty), peek() -> T,
    __len__ -> int. Stack[int]() tells the checker it holds ints.
    """

    def __init__(self):
        raise NotImplementedError

    def push(self, item):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError


class FlightPoint(TypedDict):
    """GIVEN. One logged sample: a dict with exactly these typed keys."""

    t: float
    alpha: float
    q: float


def load_points(rows):
    """Convert CSV-style rows of strings ({'t': '0.1', 'alpha': '0.05', 'q': '0'}) into FlightPoints of floats."""
    raise NotImplementedError
