"""P06: The data model: make your own types behave like built-ins (reference solutions).

Python calls special ("dunder") methods for operators and built-ins: a + b is a.__add__(b),
len(v) is v.__len__(), v[i] is v.__getitem__(i), for x in v uses __iter__. NumPy arrays are
just a class that implements all of these.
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
        self._c = tuple(float(c) for c in components)

    def __repr__(self):
        """Vector(1.0, 2.0)"""
        return f"Vector({', '.join(repr(c) for c in self._c)})"

    def __len__(self):
        return len(self._c)

    def __getitem__(self, i):
        """Support v[0] and slices; a slice returns a Vector."""
        if isinstance(i, slice):
            return Vector(*self._c[i])
        return self._c[i]

    def __iter__(self):
        return iter(self._c)

    def __eq__(self, other):
        """Equal to another Vector with the same components. Return NotImplemented for other types."""
        if not isinstance(other, Vector):
            return NotImplemented
        return self._c == other._c

    def __hash__(self):
        """Immutable and has __eq__, so make it hashable (usable in sets and as dict keys)."""
        return hash(self._c)

    def _check(self, other):
        if len(self) != len(other):
            raise ValueError("dimension mismatch")

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return Vector(*(a + b for a, b in zip(self, other)))

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return Vector(*(a - b for a, b in zip(self, other)))

    def __mul__(self, k):
        """v * k for a number k."""
        if not isinstance(k, (int, float)):
            return NotImplemented
        return Vector(*(k * a for a in self))

    def __rmul__(self, k):
        """k * v: Python tries k.__mul__(v) first, gets NotImplemented, then calls v.__rmul__(k)."""
        return self * k

    def __matmul__(self, other):
        """v @ w is the dot product."""
        if not isinstance(other, Vector):
            return NotImplemented
        self._check(other)
        return sum(a * b for a, b in zip(self, other))

    def __abs__(self):
        return math.sqrt(self @ self)

    def __bool__(self):
        return any(self._c)


class Polynomial:
    """Polynomial with coefficients lowest power first: Polynomial([1, 0, 2]) is 1 + 2x^2.

    Callable: p(x) evaluates it (Horner's rule). Supports + with another Polynomial,
    .derivative() returning a new Polynomial, and repr like "Polynomial([1, 0, 2])".
    Trailing zero coefficients are stripped (but keep at least one coefficient).
    """

    def __init__(self, coeffs):
        c = list(coeffs) or [0]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.coeffs = c

    def __repr__(self):
        return f"Polynomial({self.coeffs})"

    def __call__(self, x):
        acc = 0
        for c in reversed(self.coeffs):
            acc = acc * x + c
        return acc

    def __add__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        a = self.coeffs + [0] * (n - len(self.coeffs))
        b = other.coeffs + [0] * (n - len(other.coeffs))
        return Polynomial([x + y for x, y in zip(a, b)])

    def __eq__(self, other):
        return isinstance(other, Polynomial) and self.coeffs == other.coeffs

    def derivative(self):
        return Polynomial([i * c for i, c in enumerate(self.coeffs)][1:])
