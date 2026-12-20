"""P12: Type hints and generics (reference solutions).

Hints do nothing at run time; a checker (pyright/basedpyright in your editor, or mypy) reads them
and catches mistakes before you run anything. The tests here check both behaviour and that
your annotations are there.
"""
from collections.abc import Callable, Iterable, Sequence
from typing import Generic, TypedDict, TypeVar

GIVEN = ["FlightPoint"]
STUB_STRIP_HINTS = True  # in exercises.py the hints are removed: adding them is the exercise

T = TypeVar("T")


def mean(xs: Sequence[float]) -> float:
    """Arithmetic mean; raise ValueError on an empty sequence."""
    if not xs:
        raise ValueError("mean of empty sequence")
    return sum(xs) / len(xs)


def first(items: Sequence[T]) -> T | None:
    """First item, or None if empty. Generic: first(["a"]) is a str | None to the type checker."""
    return items[0] if items else None


def apply_all(fs: Iterable[Callable[[float], float]], x: float) -> list[float]:
    """[f(x) for f in fs]."""
    return [f(x) for f in fs]


class Stack(Generic[T]):
    """A typed LIFO stack: push(item: T) -> None, pop() -> T (IndexError if empty), peek() -> T,
    __len__ -> int. Stack[int]() tells the checker it holds ints.
    """

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)


class FlightPoint(TypedDict):
    """GIVEN. One logged sample: a dict with exactly these typed keys."""

    t: float
    alpha: float
    q: float


def load_points(rows: Iterable[dict[str, str]]) -> list[FlightPoint]:
    """Convert CSV-style rows of strings ({'t': '0.1', 'alpha': '0.05', 'q': '0'}) into FlightPoints of floats."""
    return [FlightPoint(t=float(r["t"]), alpha=float(r["alpha"]), q=float(r["q"])) for r in rows]
