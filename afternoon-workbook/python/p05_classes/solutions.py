"""P05: Classes from scratch: state, methods, properties, class attributes (reference solutions).

A class bundles data (attributes) with the functions that act on it (methods). `self` is just
the instance, passed in automatically: obj.method(a) is Class.method(obj, a).
"""
import math

GIVEN = []


class BankAccount:
    """A minimal class. balance starts at `initial` (default 0).

    deposit(x) and withdraw(x) change the balance; withdraw raises ValueError if it would go negative
    or if x <= 0. history is a list of ('deposit'|'withdraw', amount) tuples, one per successful call.
    """

    def __init__(self, owner, initial=0.0):
        self.owner = owner
        self.balance = float(initial)
        self.history = []

    def deposit(self, x):
        """Add x (> 0) to the balance."""
        if x <= 0:
            raise ValueError("deposit must be positive")
        self.balance += x
        self.history.append(("deposit", x))

    def withdraw(self, x):
        """Take x (> 0) from the balance; ValueError if insufficient funds."""
        if x <= 0 or x > self.balance:
            raise ValueError("invalid withdrawal")
        self.balance -= x
        self.history.append(("withdraw", x))

    def __repr__(self):
        """Return e.g. "BankAccount('kim', balance=10.00)". repr is what you see in the REPL and debugger."""
        return f"BankAccount({self.owner!r}, balance={self.balance:.2f})"


class Pendulum:
    """Simple pendulum with length L (m) and gravity g (default 9.81).

    Class attribute: count, the number of Pendulum objects created so far (shared by all instances).
    Property `period`: small-angle period 2*pi*sqrt(L/g), computed on access (read-only).
    Property `length` with a setter that rejects L <= 0 with ValueError (store it in self._L).
    """

    count = 0

    def __init__(self, L, g=9.81):
        self.length = L  # goes through the setter, so validation runs here too
        self.g = g
        Pendulum.count += 1

    @property
    def length(self):
        """Length in metres."""
        return self._L

    @length.setter
    def length(self, value):
        """Reject non-positive lengths."""
        if value <= 0:
            raise ValueError("length must be positive")
        self._L = value

    @property
    def period(self):
        """Small-angle period in seconds."""
        return 2 * math.pi * math.sqrt(self._L / self.g)

    def rhs(self, x):
        """State derivative for x = (theta, omega): returns (omega, -(g/L) sin theta)."""
        th, om = x
        return (om, -(self.g / self._L) * math.sin(th))

    @classmethod
    def with_period(cls, T, g=9.81):
        """Alternative constructor: the pendulum whose small-angle period is T. (classmethod gets cls, not self.)"""
        return cls(g * (T / (2 * math.pi)) ** 2, g)

    @staticmethod
    def deg(rad):
        """Utility that needs no instance or class: radians to degrees."""
        return rad * 180.0 / math.pi
