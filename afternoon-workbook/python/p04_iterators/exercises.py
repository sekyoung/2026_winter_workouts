"""P04: Iterators, generators and itertools.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p04_iterators
Unfinished functions show up as skipped tests.
"""
import itertools

GIVEN = []


class Countdown:
    """Iterator class: Countdown(3) yields 3, 2, 1. Implement __iter__ and __next__ by hand."""

    def __init__(self, start):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

    def __next__(self):
        raise NotImplementedError


def countdown(start):
    """Generator function doing the same as Countdown, with yield (compare how much shorter it is)."""
    raise NotImplementedError


def euler_trajectory(f, x0, dt):
    """Infinite generator of (t, x) for x' = f(x) by explicit Euler, starting at (0, x0).

    Use it with itertools.islice to take as many steps as you need.
    """
    raise NotImplementedError


def take_until(gen, pred):
    """List of items from gen up to and including the first one where pred(item) is True."""
    raise NotImplementedError


def windows(seq, n):
    """Sliding windows of length n as tuples: windows([1,2,3,4], 2) -> (1,2), (2,3), (3,4). Return a generator.

    Hint: itertools.islice and collections.deque(maxlen=n), or itertools.tee. (Python 3.12 has itertools.batched, not this.)
    """
    raise NotImplementedError


def parse_log(lines):
    """Generator pipeline: from lines like 'k=3 loss=0.25', skip blanks and lines starting with '#',
    and yield (k, loss) as (int, float). Write it as chained generator expressions or one generator.
    """
    raise NotImplementedError


def grid_points(xs, ys):
    """All (x, y) pairs as a list, using itertools.product (no nested loops)."""
    raise NotImplementedError
