"""P08: Abstract base classes, duck typing and Protocols.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p08_abc_protocols
Unfinished functions show up as skipped tests.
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
    raise NotImplementedError


class Euler(Integrator):
    """Explicit Euler: order 1."""

    @property
    def order(self):
        raise NotImplementedError

    def step(self, f, t, x, dt):
        raise NotImplementedError


class Heun(Integrator):
    """Heun / explicit trapezoid (RK2): order 2. k1 = f(t,x), k2 = f(t+dt, x+dt k1), x + dt/2 (k1+k2)."""

    @property
    def order(self):
        raise NotImplementedError

    def step(self, f, t, x, dt):
        raise NotImplementedError


class RK4(Integrator):
    """Classical Runge-Kutta 4: order 4."""

    @property
    def order(self):
        raise NotImplementedError

    def step(self, f, t, x, dt):
        raise NotImplementedError


@runtime_checkable
class HasRhs(Protocol):
    """GIVEN. Anything with an rhs(t, x) method counts as a system. No inheritance needed."""

    def rhs(self, t, x): ...


def run(system, integrator, x0, dt, n):
    """Integrate any HasRhs `system` with any Integrator. Raise TypeError if `system` lacks rhs
    (check with isinstance(system, HasRhs)) or `integrator` is not an Integrator.
    """
    raise NotImplementedError


def make_integrator(name):
    """Factory: 'euler' | 'heun' | 'rk4' -> a new instance. Unknown names raise ValueError listing the valid ones."""
    raise NotImplementedError
