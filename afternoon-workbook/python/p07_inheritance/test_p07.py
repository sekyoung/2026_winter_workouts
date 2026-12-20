import math

import pytest


def test_base(ex):
    s = ex.DynamicalSystem("toy", 1)
    assert s.describe() == "toy: 1-state system"
    with pytest.raises(NotImplementedError) as e:
        s.rhs(0, [0])
    assert "DynamicalSystem" in str(e.value)  # this one is *meant* to raise


def test_pendulum(ex):
    p = ex.Pendulum(9.81, c=0.5)
    assert isinstance(p, ex.DynamicalSystem)
    assert p.describe() == "pendulum: 2-state system"
    assert p.rhs(0, [math.pi / 2, 1.0]) == pytest.approx([1.0, -1.0 - 0.5])


def test_forced(ex):
    fp = ex.ForcedPendulum(9.81, u=lambda t: 2 * t)
    assert isinstance(fp, ex.Pendulum)
    assert fp.rhs(1.0, [0.0, 0.0]) == pytest.approx([0.0, 2.0])
    assert fp.describe() == "forced pendulum: 2-state system with input"
    assert ex.ForcedPendulum.__mro__[1] is ex.Pendulum


def test_lorenz_sim(ex):
    xs = ex.Lorenz().simulate_euler([1, 1, 1], 0.001, 10)
    assert len(xs) == 11 and len(xs[-1]) == 3


def test_recorder(ex):
    rec = ex.Recorder(ex.Lorenz())
    assert not isinstance(rec, ex.DynamicalSystem)
    assert rec.name == "lorenz" and rec.describe() == "lorenz: 3-state system"
    ex.DynamicalSystem.simulate_euler(rec, [1, 1, 1], 0.01, 5)
    assert len(rec.calls) == 5 and rec.calls[0] == (0.0, [1, 1, 1])
