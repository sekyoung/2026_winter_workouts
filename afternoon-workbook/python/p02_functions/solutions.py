"""P02: Functions as values: *args/**kwargs, closures, scope and higher-order functions (reference solutions).

Decorators (P03) are just closures that take a function. Get closures solid here first.
"""
import math

GIVEN = []


def describe(*args, **kwargs):
    """Return a string 'args=(...) kwargs={...}' showing exactly what was received.

    describe(1, 2, a=3) -> "args=(1, 2) kwargs={'a': 3}"
    """
    return f"args={args} kwargs={kwargs}"


def call_with(f, *args, **kwargs):
    """Call f with the given arguments and return its result (forwarding *args/**kwargs)."""
    return f(*args, **kwargs)


def make_counter():
    """Return a function that returns 1, 2, 3, ... on successive calls.

    Use a closure over a local variable and `nonlocal` (no globals, no classes).
    """
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


def make_scaler(k):
    """Return a function x -> k * x. Each scaler remembers its own k."""
    return lambda x: k * x


def compose(*fs):
    """compose(f, g, h)(x) == f(g(h(x))). compose() with no functions is the identity."""
    def composed(x):
        for f in reversed(fs):
            x = f(x)
        return x

    return composed


def make_scalers_buggy():
    """Return [lambda x: i * x for i in range(3)] exactly as written (late-binding bug).

    All three use the *final* i (2). The test checks this, so you see it happen.
    """
    return [lambda x: i * x for i in range(3)]


def make_scalers_fixed():
    """Same list, but each lambda keeps its own i. Hint: a default argument (i=i) binds early."""
    return [lambda x, i=i: i * x for i in range(3)]


def newton(f, df, x0, tol=1e-12, max_iter=50):
    """Root of f by Newton's method, f and df passed in as functions. Raise RuntimeError if it does not converge."""
    x = x0
    for _ in range(max_iter):
        step = f(x) / df(x)
        x -= step
        if abs(step) < tol:
            return x
    raise RuntimeError("Newton did not converge")


def sort_by_norm(vectors):
    """Sort a list of tuples by Euclidean length, using sorted(..., key=...) with math.hypot."""
    return sorted(vectors, key=lambda v: math.hypot(*v))
