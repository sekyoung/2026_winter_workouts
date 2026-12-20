import math

import pytest
from wbtools import todo


def test_account(ex):
    a = ex.BankAccount("kim", 10)
    todo(a.deposit, 5)
    todo(a.withdraw, 3)
    assert a.balance == 12
    assert a.history == [("deposit", 5), ("withdraw", 3)]
    with pytest.raises(ValueError):
        a.withdraw(100)
    with pytest.raises(ValueError):
        a.deposit(-1)
    assert todo(repr, a) == "BankAccount('kim', balance=12.00)"


def test_pendulum_properties(ex):
    before = ex.Pendulum.count
    p = todo(ex.Pendulum, 1.0)
    ex.Pendulum(2.0)
    assert ex.Pendulum.count == before + 2
    assert math.isclose(todo(lambda: p.period), 2 * math.pi / math.sqrt(9.81))
    with pytest.raises(ValueError):
        p.length = -1
    p.length = 4.0
    assert math.isclose(p.period, 2 * 2 * math.pi / math.sqrt(9.81))
    with pytest.raises(AttributeError):
        p.period = 3  # read-only property


def test_rhs(ex):
    p = todo(ex.Pendulum, 9.81)
    dth, dom = todo(p.rhs, (math.pi / 2, 0.5))
    assert dth == 0.5 and math.isclose(dom, -1.0)


def test_class_and_static(ex):
    p = todo(ex.Pendulum.with_period, 2.0)
    assert isinstance(p, ex.Pendulum)
    assert math.isclose(p.period, 2.0)
    assert todo(ex.Pendulum.deg, math.pi) == 180.0
