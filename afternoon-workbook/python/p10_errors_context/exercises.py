"""P10: Exceptions and context managers.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p10_errors_context
Unfinished functions show up as skipped tests.
"""
import contextlib
import time

GIVEN = []


class SimulationError(Exception):
    """Base class for this package's errors, so callers can catch them all with one except."""


class DivergenceError(SimulationError):
    """Raised when a state blows up. Stores .step and .value and has a message like
    'diverged at step 12: |x| = 1.2e+07'.
    """

    def __init__(self, step, value):
        raise NotImplementedError


def iterate_map(f, x0, n, limit=1e6):
    """Apply x <- f(x) n times and return the list of iterates [x0, ..., xn].

    Raise DivergenceError(k, abs(x)) at the first k where abs(x) > limit.
    """
    raise NotImplementedError


def safe_ratio(a, b, default=float("nan")):
    """a / b, but return default on ZeroDivisionError. Let every other error (e.g. TypeError) propagate."""
    raise NotImplementedError


def parse_float_list(text):
    """Parse '1, 2.5, x, 3' into floats. Try every token; collect the ones that fail and, at the end,
    raise one ValueError that lists all of them (a better message than stopping at the first).
    Return the list if every token parses.
    """
    raise NotImplementedError


class Timer:
    """Context manager class: `with Timer() as t: ...` then t.elapsed holds the seconds spent inside.

    Implement __enter__ (start the clock, return self) and __exit__ (stop it; return False so
    exceptions inside the block still propagate).
    """

    def __init__(self):
        raise NotImplementedError

    def __enter__(self):
        raise NotImplementedError

    def __exit__(self, exc_type, exc, tb):
        raise NotImplementedError


@contextlib.contextmanager
def temporary_attr(obj, name, value):
    """Generator-based context manager: set obj.name = value inside the block, restore the old value
    afterwards, even if the block raises. (try/finally around the yield.)
    """
    raise NotImplementedError
