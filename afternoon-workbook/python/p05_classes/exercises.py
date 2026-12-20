"""P05: Classes from scratch: state, methods, properties, class attributes.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p05_classes
Unfinished functions show up as skipped tests.
"""
import math

GIVEN = []


class BankAccount:
    """A minimal class. balance starts at `initial` (default 0).

    deposit(x) and withdraw(x) change the balance; withdraw raises ValueError if it would go negative
    or if x <= 0. history is a list of ('deposit'|'withdraw', amount) tuples, one per successful call.
    """

    def __init__(self, owner, initial=0.0):
        raise NotImplementedError

    def deposit(self, x):
        """Add x (> 0) to the balance."""
        raise NotImplementedError

    def withdraw(self, x):
        """Take x (> 0) from the balance; ValueError if insufficient funds."""
        raise NotImplementedError

    def __repr__(self):
        """Return e.g. "BankAccount('kim', balance=10.00)". repr is what you see in the REPL and debugger."""
        raise NotImplementedError


class Pendulum:
    """Simple pendulum with length L (m) and gravity g (default 9.81).

    Class attribute: count, the number of Pendulum objects created so far (shared by all instances).
    Property `period`: small-angle period 2*pi*sqrt(L/g), computed on access (read-only).
    Property `length` with a setter that rejects L <= 0 with ValueError (store it in self._L).
    """
    count = 0

    def __init__(self, L, g=9.81):
        raise NotImplementedError

    @property
    def length(self):
        """Length in metres."""
        raise NotImplementedError

    @length.setter
    def length(self, value):
        """Reject non-positive lengths."""
        raise NotImplementedError

    @property
    def period(self):
        """Small-angle period in seconds."""
        raise NotImplementedError

    def rhs(self, x):
        """State derivative for x = (theta, omega): returns (omega, -(g/L) sin theta)."""
        raise NotImplementedError

    @classmethod
    def with_period(cls, T, g=9.81):
        """Alternative constructor: the pendulum whose small-angle period is T. (classmethod gets cls, not self.)"""
        raise NotImplementedError

    @staticmethod
    def deg(rad):
        """Utility that needs no instance or class: radians to degrees."""
        raise NotImplementedError
