import pytest
from wbtools import todo


def test_count_calls(ex):
    def add(a, b):
        """Add."""
        return a + b

    f = todo(ex.count_calls, add)
    assert f(1, 2) == 3 and f(3, 4) == 7
    assert f.calls == 2
    assert f.__name__ == "add" and f.__doc__ == "Add."


def test_timed(ex):
    import time

    f = todo(ex.timed, lambda: time.sleep(0.02) or "done")
    assert f() == "done"
    assert 0.015 < f.last_elapsed < 0.5


def test_repeat(ex):
    deco = todo(ex.repeat, 3)
    counter = iter(range(10))
    f = todo(deco, lambda: next(counter))
    assert f() == [0, 1, 2]


def test_memoize(ex):
    calls = []

    def fib(n):
        calls.append(n)
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    fib = todo(ex.memoize, fib)  # the recursive calls now hit the cache too
    assert fib(30) == 832040
    assert len(calls) == 31
    assert (30,) in fib.cache


def test_validate_positive(ex):
    deco = todo(ex.validate_positive, "dt")

    def step(x, dt=0.1):
        return x - dt * x

    step = todo(deco, step)
    assert step(1.0) == pytest.approx(0.9)
    assert step(1.0, dt=0.5) == pytest.approx(0.5)
    with pytest.raises(ValueError):
        step(1.0, -0.1)


def test_register(ex):
    deco = todo(ex.register, "euler")

    def euler():
        return "e"

    out = todo(deco, euler)
    assert out is euler
    assert ex.REGISTRY["euler"] is euler
