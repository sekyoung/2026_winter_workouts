import math

import pytest
from wbtools import todo


def V(ex, *c):
    return todo(ex.Vector, *c)


def test_basics(ex):
    v = V(ex, 1, 2, 3)
    assert todo(repr, v) == "Vector(1.0, 2.0, 3.0)"
    assert todo(len, v) == 3
    assert todo(lambda: v[1]) == 2.0
    assert todo(lambda: v[1:]) == ex.Vector(2, 3)
    assert todo(list, v) == [1.0, 2.0, 3.0]


def test_eq_hash(ex):
    assert todo(lambda: ex.Vector(1, 2) == ex.Vector(1, 2))
    assert ex.Vector(1, 2) != ex.Vector(2, 1)
    assert ex.Vector(1, 2) != (1, 2)
    assert len(todo(lambda: {ex.Vector(1, 2), ex.Vector(1, 2)})) == 1


def test_arithmetic(ex):
    a, b = ex.Vector(1, 2), ex.Vector(3, 4)
    assert todo(lambda: a + b) == ex.Vector(4, 6)
    assert todo(lambda: b - a) == ex.Vector(2, 2)
    assert todo(lambda: a * 2) == ex.Vector(2, 4)
    assert todo(lambda: 2 * a) == ex.Vector(2, 4)
    assert todo(lambda: a @ b) == 11
    assert math.isclose(todo(abs, b), 5)
    assert todo(bool, ex.Vector(0, 0)) is False and bool(a) is True
    with pytest.raises(ValueError):
        a + ex.Vector(1, 2, 3)
    with pytest.raises(TypeError):
        a + 1


def test_polynomial(ex):
    p = todo(ex.Polynomial, [1, 0, 2, 0])
    assert p.coeffs == [1, 0, 2]
    assert todo(repr, p) == "Polynomial([1, 0, 2])"
    assert todo(p, 3) == 19
    assert todo(lambda: p + ex.Polynomial([0, 1])) == ex.Polynomial([1, 1, 2])
    assert todo(p.derivative) == ex.Polynomial([0, 4])
    assert ex.Polynomial([5]).derivative() == ex.Polynomial([0])
