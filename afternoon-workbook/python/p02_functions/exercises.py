"""P02: Functions as values: *args/**kwargs, closures, scope and higher-order functions.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p02_functions
Unfinished functions show up as skipped tests.
"""
import math

GIVEN = []


def describe(*args, **kwargs):
    """Return a string 'args=(...) kwargs={...}' showing exactly what was received.

    describe(1, 2, a=3) -> "args=(1, 2) kwargs={'a': 3}"
    """
    raise NotImplementedError


def call_with(f, *args, **kwargs):
    """Call f with the given arguments and return its result (forwarding *args/**kwargs)."""
    raise NotImplementedError


def make_counter():
    """Return a function that returns 1, 2, 3, ... on successive calls.

    Use a closure over a local variable and `nonlocal` (no globals, no classes).
    """
    raise NotImplementedError


def make_scaler(k):
    """Return a function x -> k * x. Each scaler remembers its own k."""
    raise NotImplementedError


def compose(*fs):
    """compose(f, g, h)(x) == f(g(h(x))). compose() with no functions is the identity."""
    raise NotImplementedError


def make_scalers_buggy():
    """Return [lambda x: i * x for i in range(3)] exactly as written (late-binding bug).

    All three use the *final* i (2). The test checks this, so you see it happen.
    """
    raise NotImplementedError


def make_scalers_fixed():
    """Same list, but each lambda keeps its own i. Hint: a default argument (i=i) binds early."""
    raise NotImplementedError


def newton(f, df, x0, tol=1e-12, max_iter=50):
    """Root of f by Newton's method, f and df passed in as functions. Raise RuntimeError if it does not converge."""
    raise NotImplementedError


def sort_by_norm(vectors):
    """Sort a list of tuples by Euclidean length, using sorted(..., key=...) with math.hypot."""
    raise NotImplementedError
