"""P04: Iterators, generators and itertools (reference solutions).

Generators let you stream data (a long simulation, a big log file) without holding it all in memory.
`for x in obj` calls iter(obj), then next() until StopIteration: that is the whole protocol.
"""
import itertools

GIVEN = []


class Countdown:
    """Iterator class: Countdown(3) yields 3, 2, 1. Implement __iter__ and __next__ by hand."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def countdown(start):
    """Generator function doing the same as Countdown, with yield (compare how much shorter it is)."""
    while start > 0:
        yield start
        start -= 1


def euler_trajectory(f, x0, dt):
    """Infinite generator of (t, x) for x' = f(x) by explicit Euler, starting at (0, x0).

    Use it with itertools.islice to take as many steps as you need.
    """
    t, x = 0.0, x0
    while True:
        yield t, x
        x = x + dt * f(x)
        t += dt


def take_until(gen, pred):
    """List of items from gen up to and including the first one where pred(item) is True."""
    out = []
    for item in gen:
        out.append(item)
        if pred(item):
            break
    return out


def windows(seq, n):
    """Sliding windows of length n as tuples: windows([1,2,3,4], 2) -> (1,2), (2,3), (3,4). Return a generator.

    Hint: itertools.islice and collections.deque(maxlen=n), or itertools.tee. (Python 3.12 has itertools.batched, not this.)
    """
    from collections import deque

    it = iter(seq)
    win = deque(itertools.islice(it, n), maxlen=n)
    if len(win) == n:
        yield tuple(win)
    for x in it:
        win.append(x)
        yield tuple(win)


def parse_log(lines):
    """Generator pipeline: from lines like 'k=3 loss=0.25', skip blanks and lines starting with '#',
    and yield (k, loss) as (int, float). Write it as chained generator expressions or one generator.
    """
    clean = (ln.strip() for ln in lines)
    kept = (ln for ln in clean if ln and not ln.startswith("#"))
    for ln in kept:
        fields = dict(part.split("=") for part in ln.split())
        yield int(fields["k"]), float(fields["loss"])


def grid_points(xs, ys):
    """All (x, y) pairs as a list, using itertools.product (no nested loops)."""
    return list(itertools.product(xs, ys))
