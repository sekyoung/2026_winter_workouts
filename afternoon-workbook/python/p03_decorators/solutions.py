"""P03: Decorators (reference solutions).

`@deco` above `def f` means exactly `f = deco(f)`. A decorator is a function that takes a
function and returns a (usually wrapped) function. Everything below follows from that line.
"""
import functools
import time

GIVEN = []


def count_calls(func):
    """Decorator: count how many times func is called, in an attribute wrapper.calls (starts at 0).

    Use functools.wraps so the wrapper keeps func's __name__ and __doc__.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def timed(func):
    """Decorator: run func, store the elapsed seconds of the last call in wrapper.last_elapsed, return func's result.

    Use time.perf_counter().
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_elapsed = time.perf_counter() - t0

    wrapper.last_elapsed = None
    return wrapper


def repeat(n):
    """Decorator *factory*: @repeat(3) calls the function 3 times and returns a list of the results.

    Three levels: repeat(n) returns a decorator, which returns a wrapper.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(n)]

        return wrapper

    return decorator


def memoize(func):
    """Decorator: cache results by positional arguments in a dict wrapper.cache (args tuple -> result).

    (In real code use functools.lru_cache or functools.cache; write it by hand once to see how.)
    """
    @functools.wraps(func)
    def wrapper(*args):
        if args not in wrapper.cache:
            wrapper.cache[args] = func(*args)
        return wrapper.cache[args]

    wrapper.cache = {}
    return wrapper


def validate_positive(*names):
    """Decorator factory: raise ValueError if any of the named keyword-or-positional args is <= 0.

    Use inspect.signature(func).bind(*args, **kwargs) to find argument values by name.
    Example: @validate_positive("dt") on def step(x, dt) rejects step(1.0, -0.1).
    """
    import inspect

    def decorator(func):
        sig = inspect.signature(func)

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            for nm in names:
                if bound.arguments[nm] <= 0:
                    raise ValueError(f"{nm} must be positive, got {bound.arguments[nm]}")
            return func(*args, **kwargs)

        return wrapper

    return decorator


REGISTRY = {}


def register(name):
    """Decorator factory that stores the function in REGISTRY[name] and returns it *unchanged*.

    This is how libraries let you plug in solvers by name (PySINDy's optimizers, pytest's fixtures...).
    """
    def decorator(func):
        REGISTRY[name] = func
        return func

    return decorator
