"""P03: Decorators.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p03_decorators
Unfinished functions show up as skipped tests.
"""
import functools
import time

GIVEN = []


def count_calls(func):
    """Decorator: count how many times func is called, in an attribute wrapper.calls (starts at 0).

    Use functools.wraps so the wrapper keeps func's __name__ and __doc__.
    """
    raise NotImplementedError


def timed(func):
    """Decorator: run func, store the elapsed seconds of the last call in wrapper.last_elapsed, return func's result.

    Use time.perf_counter().
    """
    raise NotImplementedError


def repeat(n):
    """Decorator *factory*: @repeat(3) calls the function 3 times and returns a list of the results.

    Three levels: repeat(n) returns a decorator, which returns a wrapper.
    """
    raise NotImplementedError


def memoize(func):
    """Decorator: cache results by positional arguments in a dict wrapper.cache (args tuple -> result).

    (In real code use functools.lru_cache or functools.cache; write it by hand once to see how.)
    """
    raise NotImplementedError


def validate_positive(*names):
    """Decorator factory: raise ValueError if any of the named keyword-or-positional args is <= 0.

    Use inspect.signature(func).bind(*args, **kwargs) to find argument values by name.
    Example: @validate_positive("dt") on def step(x, dt) rejects step(1.0, -0.1).
    """
    raise NotImplementedError
REGISTRY = {}


def register(name):
    """Decorator factory that stores the function in REGISTRY[name] and returns it *unchanged*.

    This is how libraries let you plug in solvers by name (PySINDy's optimizers, pytest's fixtures...).
    """
    raise NotImplementedError
