import math

import pytest
from wbtools import todo


def test_describe(ex):
    assert todo(ex.describe, 1, 2, a=3) == "args=(1, 2) kwargs={'a': 3}"


def test_call_with(ex):
    assert todo(ex.call_with, pow, 2, 10) == 1024
    assert ex.call_with(sorted, [3, 1, 2], reverse=True) == [3, 2, 1]


def test_counter(ex):
    c1, c2 = todo(ex.make_counter), ex.make_counter()
    assert [c1(), c1(), c1()] == [1, 2, 3]
    assert c2() == 1  # independent state


def test_scaler_and_compose(ex):
    double, triple = todo(ex.make_scaler, 2), ex.make_scaler(3)
    assert double(5) == 10 and triple(5) == 15
    f = todo(ex.compose, double, lambda x: x + 1)
    assert f(3) == 8
    assert ex.compose()(7) == 7


def test_late_binding(ex):
    assert [f(10) for f in todo(ex.make_scalers_buggy)] == [20, 20, 20]
    assert [f(10) for f in todo(ex.make_scalers_fixed)] == [0, 10, 20]


def test_newton(ex):
    r = todo(ex.newton, lambda x: x * x - 2, lambda x: 2 * x, 1.0)
    assert math.isclose(r, math.sqrt(2))
    with pytest.raises(RuntimeError):
        ex.newton(lambda x: x * x + 1, lambda x: 2 * x, 0.5, max_iter=20)


def test_sort_key(ex):
    assert todo(ex.sort_by_norm, [(3, 4), (1, 0), (0, 2)]) == [(1, 0), (0, 2), (3, 4)]
