"""P06: The data model: make your own types behave like built-ins.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p06_dunder
Unfinished functions show up as skipped tests.
"""
import math

GIVEN = []


class Vector:
    """An immutable n-dimensional vector of floats.

    Vector(1, 2, 3). Supports: repr, len, indexing, iteration, ==, +, -, scalar * (both sides),
    @ (dot product), abs (Euclidean norm), bool (False only for the zero vector), hash.
    Adding vectors of different lengths raises ValueError.
    """

    def __init__(self, *components):
        raise NotImplementedError

    def __repr__(self):
        """Vector(1.0, 2.0)"""
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, i):
        """Support v[0] and slices; a slice returns a Vector."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

    def __eq__(self, other):
        """Equal to another Vector with the same components. Return NotImplemented for other types."""
        raise NotImplementedError

    def __hash__(self):
        """Immutable and has __eq__, so make it hashable (usable in sets and as dict keys)."""
        raise NotImplementedError

    def _check(self, other):
        raise NotImplementedError

    def __add__(self, other):
        raise NotImplementedError

    def __sub__(self, other):
        raise NotImplementedError

    def __mul__(self, k):
        """v * k for a number k."""
        raise NotImplementedError

    def __rmul__(self, k):
        """k * v: Python tries k.__mul__(v) first, gets NotImplemented, then calls v.__rmul__(k)."""
        raise NotImplementedError

    def __matmul__(self, other):
        """v @ w is the dot product."""
        raise NotImplementedError

    def __abs__(self):
        raise NotImplementedError

    def __bool__(self):
        raise NotImplementedError


class Polynomial:
    """Polynomial with coefficients lowest power first: Polynomial([1, 0, 2]) is 1 + 2x^2.

    Callable: p(x) evaluates it (Horner's rule). Supports + with another Polynomial,
    .derivative() returning a new Polynomial, and repr like "Polynomial([1, 0, 2])".
    Trailing zero coefficients are stripped (but keep at least one coefficient).
    """

    def __init__(self, coeffs):
        raise NotImplementedError

    def __repr__(self):
        raise NotImplementedError

    def __call__(self, x):
        raise NotImplementedError

    def __add__(self, other):
        raise NotImplementedError

    def __eq__(self, other):
        raise NotImplementedError

    def derivative(self):
        raise NotImplementedError
