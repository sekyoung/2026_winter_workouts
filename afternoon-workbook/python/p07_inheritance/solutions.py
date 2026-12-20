"""P07: Inheritance, super() and composition (reference solutions).

Inheritance says "is a" (a Pendulum is a DynamicalSystem); composition says "has a"
(a Simulator has a system and an integrator). Prefer composition unless the subclass truly
is a special case of the base class.
"""
import math

GIVEN = ["DynamicalSystem.simulate_euler"]


class DynamicalSystem:
    """Base class for x' = f(t, x) with a name and a state dimension.

    Subclasses override rhs(t, x). The base rhs raises NotImplementedError.
    describe() returns "<name>: <dim>-state system" and uses self.name/self.dim, so subclasses get it for free.
    """

    def __init__(self, name, dim):
        self.name = name
        self.dim = dim

    def rhs(self, t, x):
        """Return dx/dt as a list. Subclasses must override."""
        raise NotImplementedError(f"{type(self).__name__} must implement rhs")

    def describe(self):
        return f"{self.name}: {self.dim}-state system"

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
        super().__init__("pendulum", 2)
        self.L, self.g, self.c = L, g, c

    def rhs(self, t, x):
        th, om = x
        return [om, -(self.g / self.L) * math.sin(th) - self.c * om]


class ForcedPendulum(Pendulum):
    """Pendulum plus torque input u(t) (a function of time). Reuse Pendulum.rhs via super() and add u(t).

    Its name is "forced pendulum" (set it after super().__init__).
    describe() extends the parent's: "<parent describe()> with input".
    """

    def __init__(self, L, u, g=9.81, c=0.0):
        super().__init__(L, g, c)
        self.name = "forced pendulum"
        self.u = u

    def rhs(self, t, x):
        dth, dom = super().rhs(t, x)
        return [dth, dom + self.u(t)]

    def describe(self):
        return super().describe() + " with input"


class Lorenz(DynamicalSystem):
    """Lorenz(sigma=10, rho=28, beta=8/3), name "lorenz", 3 states."""

    def __init__(self, sigma=10.0, rho=28.0, beta=8.0 / 3.0):
        super().__init__("lorenz", 3)
        self.sigma, self.rho, self.beta = sigma, rho, beta

    def rhs(self, t, x):
        a, b, c = x
        return [self.sigma * (b - a), a * (self.rho - c) - b, a * b - self.beta * c]


class Recorder:
    """Composition example: wraps any DynamicalSystem and records every (t, x) passed to rhs.

    It is *not* a subclass. It forwards rhs to the wrapped system and keeps a list self.calls.
    It also forwards unknown attributes (name, dim, describe, ...) using __getattr__.
    Since Recorder has an rhs, you can pass it to DynamicalSystem.simulate_euler(recorder, ...) too.
    """

    def __init__(self, system):
        self.system = system
        self.calls = []

    def rhs(self, t, x):
        self.calls.append((t, list(x)))
        return self.system.rhs(t, x)

    def __getattr__(self, attr):
        # only called when normal lookup fails
        return getattr(self.system, attr)
