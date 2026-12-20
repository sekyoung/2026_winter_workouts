"""P07: Inheritance, super() and composition.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p07_inheritance
Unfinished functions show up as skipped tests.
"""
import math

GIVEN = ["DynamicalSystem.simulate_euler"]


class DynamicalSystem:
    """Base class for x' = f(t, x) with a name and a state dimension.

    Subclasses override rhs(t, x). The base rhs raises NotImplementedError.
    describe() returns "<name>: <dim>-state system" and uses self.name/self.dim, so subclasses get it for free.
    """

    def __init__(self, name, dim):
        raise NotImplementedError

    def rhs(self, t, x):
        """Return dx/dt as a list. Subclasses must override."""
        raise NotImplementedError

    def describe(self):
        raise NotImplementedError

    def simulate_euler(self, x0, dt, n):
        """GIVEN. n explicit-Euler steps; returns the list of states (n+1 of them)."""
        xs = [list(x0)]
        for k in range(n):
            dx = self.rhs(k * dt, xs[-1])
            xs.append([xi + dt * di for xi, di in zip(xs[-1], dx)])
        return xs


class Pendulum(DynamicalSystem):
    """Pendulum(L, g=9.81, c=0.0) with damping c. Call super().__init__("pendulum", 2)."""

    def __init__(self, L, g=9.81, c=0.0):
        raise NotImplementedError

    def rhs(self, t, x):
        raise NotImplementedError


class ForcedPendulum(Pendulum):
    """Pendulum plus torque input u(t) (a function of time). Reuse Pendulum.rhs via super() and add u(t).

    Its name is "forced pendulum" (set it after super().__init__).
    describe() extends the parent's: "<parent describe()> with input".
    """

    def __init__(self, L, u, g=9.81, c=0.0):
        raise NotImplementedError

    def rhs(self, t, x):
        raise NotImplementedError

    def describe(self):
        raise NotImplementedError


class Lorenz(DynamicalSystem):
    """Lorenz(sigma=10, rho=28, beta=8/3), name "lorenz", 3 states."""

    def __init__(self, sigma=10.0, rho=28.0, beta=8.0 / 3.0):
        raise NotImplementedError

    def rhs(self, t, x):
        raise NotImplementedError


class Recorder:
    """Composition example: wraps any DynamicalSystem and records every (t, x) passed to rhs.

    It is *not* a subclass. It forwards rhs to the wrapped system and keeps a list self.calls.
    It also forwards unknown attributes (name, dim, describe, ...) using __getattr__.
    Since Recorder has an rhs, you can pass it to DynamicalSystem.simulate_euler(recorder, ...) too.
    """

    def __init__(self, system):
        raise NotImplementedError

    def rhs(self, t, x):
        raise NotImplementedError

    def __getattr__(self, attr):
        # only called when normal lookup fails
        raise NotImplementedError
