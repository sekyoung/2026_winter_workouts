"""P08: Abstract base classes, duck typing and Protocols (reference solutions).

An ABC states an interface and refuses to be instantiated until every abstract method is
implemented. A Protocol states an interface *structurally*: anything with the right methods
fits, with no inheritance. scikit-learn's fit/predict API (which PySINDy follows) is duck typing.
"""
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable

GIVEN = ["Integrator", "HasRhs", "Integrator.integrate", "Integrator.order"]


class Integrator(ABC):
    """GIVEN. Abstract one-step integrator for x' = f(t, x) with x a list of floats."""

    @property
    @abstractmethod
    def order(self) -> int:
        """Global order of accuracy."""

    @abstractmethod
    def step(self, f, t, x, dt):
        """Return x(t + dt)."""

    def integrate(self, f, x0, dt, n):
        """Concrete method shared by all subclasses: n steps, returns final state."""
        x, t = list(x0), 0.0
        for _ in range(n):
            x = self.step(f, t, x, dt)
            t += dt
        return x


def _axpy(a, x, y):
    return [a * xi + yi for xi, yi in zip(x, y)]


class Euler(Integrator):
    """Explicit Euler: order 1."""

    @property
    def order(self):
        return 1

    def step(self, f, t, x, dt):
        return _axpy(dt, f(t, x), x)


class Heun(Integrator):
    """Heun / explicit trapezoid (RK2): order 2. k1 = f(t,x), k2 = f(t+dt, x+dt k1), x + dt/2 (k1+k2)."""

    @property
    def order(self):
        return 2

    def step(self, f, t, x, dt):
        k1 = f(t, x)
        k2 = f(t + dt, _axpy(dt, k1, x))
        return [xi + dt / 2 * (a + b) for xi, a, b in zip(x, k1, k2)]


class RK4(Integrator):
    """Classical Runge-Kutta 4: order 4."""

    @property
    def order(self):
        return 4

    def step(self, f, t, x, dt):
        k1 = f(t, x)
        k2 = f(t + dt / 2, _axpy(dt / 2, k1, x))
        k3 = f(t + dt / 2, _axpy(dt / 2, k2, x))
        k4 = f(t + dt, _axpy(dt, k3, x))
        return [xi + dt / 6 * (a + 2 * b + 2 * c + d) for xi, a, b, c, d in zip(x, k1, k2, k3, k4)]


@runtime_checkable
class HasRhs(Protocol):
    """GIVEN. Anything with an rhs(t, x) method counts as a system. No inheritance needed."""

    def rhs(self, t, x): ...


def run(system, integrator, x0, dt, n):
    """Integrate any HasRhs `system` with any Integrator. Raise TypeError if `system` lacks rhs
    (check with isinstance(system, HasRhs)) or `integrator` is not an Integrator.
    """
    if not isinstance(system, HasRhs):
        raise TypeError("system must have an rhs(t, x) method")
    if not isinstance(integrator, Integrator):
        raise TypeError("integrator must be an Integrator")
    return integrator.integrate(system.rhs, x0, dt, n)


def make_integrator(name):
    """Factory: 'euler' | 'heun' | 'rk4' -> a new instance. Unknown names raise ValueError listing the valid ones."""
    table = {"euler": Euler, "heun": Heun, "rk4": RK4}
    try:
        return table[name]()
    except KeyError:
        raise ValueError(f"unknown integrator {name!r}; choose from {sorted(table)}") from None
