import math

import pytest


class Decay:
    """Not a subclass of anything: duck typing."""

    def rhs(self, t, x):
        return [-x[0]]


def test_abc_refuses_instances(ex):
    with pytest.raises(TypeError):
        ex.Integrator()

    class Half(ex.Integrator):
        def step(self, f, t, x, dt):
            return x

    with pytest.raises(TypeError):  # 'order' still abstract
        Half()


@pytest.mark.parametrize("name,order", [("euler", 1), ("heun", 2), ("rk4", 4)])
def test_orders(ex, name, order):
    integ = ex.make_integrator(name)
    assert integ.order == order
    f = Decay().rhs
    errs = [abs(integ.integrate(f, [1.0], 1.0 / n, n)[0] - math.exp(-1)) for n in (20, 40)]
    assert math.log2(errs[0] / errs[1]) == pytest.approx(order, abs=0.3)


def test_run_and_protocol(ex):
    assert isinstance(Decay(), ex.HasRhs)
    x = ex.run(Decay(), ex.RK4(), [1.0], 0.01, 100)
    assert x[0] == pytest.approx(math.exp(-1), rel=1e-8)
    with pytest.raises(TypeError):
        ex.run(object(), ex.RK4(), [1.0], 0.1, 1)
    with pytest.raises(TypeError):
        ex.run(Decay(), "rk4", [1.0], 0.1, 1)


def test_factory_errors(ex):
    with pytest.raises(ValueError, match="rk4"):
        ex.make_integrator("leapfrog")
