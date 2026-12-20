"""P10: Exceptions and context managers (reference solutions).

Raise specific exceptions with useful messages, catch only what you can handle, and use
`with` to guarantee cleanup (files, timers, temporary settings) even when errors happen.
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
        super().__init__(f"diverged at step {step}: |x| = {value:.2g}")
        self.step = step
        self.value = value


def iterate_map(f, x0, n, limit=1e6):
    """Apply x <- f(x) n times and return the list of iterates [x0, ..., xn].

    Raise DivergenceError(k, abs(x)) at the first k where abs(x) > limit.
    """
    xs = [x0]
    for k in range(1, n + 1):
        x = f(xs[-1])
        if abs(x) > limit:
            raise DivergenceError(k, abs(x))
        xs.append(x)
    return xs


def safe_ratio(a, b, default=float("nan")):
    """a / b, but return default on ZeroDivisionError. Let every other error (e.g. TypeError) propagate."""
    try:
        return a / b
    except ZeroDivisionError:
        return default


def parse_float_list(text):
    """Parse '1, 2.5, x, 3' into floats. Try every token; collect the ones that fail and, at the end,
    raise one ValueError that lists all of them (a better message than stopping at the first).
    Return the list if every token parses.
    """
    out, bad = [], []
    for tok in text.split(","):
        tok = tok.strip()
        try:
            out.append(float(tok))
        except ValueError:
            bad.append(tok)
    if bad:
        raise ValueError(f"could not parse: {bad}")
    return out


class Timer:
    """Context manager class: `with Timer() as t: ...` then t.elapsed holds the seconds spent inside.

    Implement __enter__ (start the clock, return self) and __exit__ (stop it; return False so
    exceptions inside the block still propagate).
    """

    def __init__(self):
        self.elapsed = None

    def __enter__(self):
        self._t0 = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self._t0
        return False


@contextlib.contextmanager
def temporary_attr(obj, name, value):
    """Generator-based context manager: set obj.name = value inside the block, restore the old value
    afterwards, even if the block raises. (try/finally around the yield.)
    """
    old = getattr(obj, name)
    setattr(obj, name, value)
    try:
        yield obj
    finally:
        setattr(obj, name, old)
