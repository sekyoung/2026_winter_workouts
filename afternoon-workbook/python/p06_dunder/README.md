# P06 · The data model: dunder methods (Day 6, 1 h)

**Goal:** make your own classes work with operators, `len`, indexing, `for` and `==`. After this you can read how NumPy, PyTorch tensors and SymPy expressions are built.

## Notes

**Operators are method calls.**

| You write | Python calls |
| --- | --- |
| `a + b` | `a.__add__(b)`, and if that returns `NotImplemented`, `b.__radd__(a)` |
| `a * k`, `k * a` | `a.__mul__(k)`, `a.__rmul__(k)` |
| `a @ b` | `a.__matmul__(b)` |
| `a == b` | `a.__eq__(b)` |
| `abs(a)`, `len(a)`, `bool(a)` | `__abs__`, `__len__`, `__bool__` (falls back to `__len__`) |
| `a[i]`, `a[1:3]` | `__getitem__(i)` / `__getitem__(slice(1, 3))` |
| `for x in a` | `__iter__` (or `__getitem__` with 0, 1, 2, ...) |
| `a(x)` | `__call__(x)` |
| `repr(a)`, `str(a)` | `__repr__`, `__str__` |

**Return `NotImplemented`, do not raise.** When your `__add__` gets a type it does not understand, return the special value `NotImplemented`. Python then tries the other operand's reflected method and only raises `TypeError` if both decline. That is how `2 * v` works: `int.__mul__` declines, `Vector.__rmul__` handles it.

**Equality and hashing go together.** If you define `__eq__`, Python sets `__hash__ = None` (unhashable) unless you define it too. Only hash immutable objects: if the components could change, the object would get lost inside a set. Hash a tuple of the fields: `hash(self._c)`.

**Immutability by convention.** Store data in a tuple and give no methods that change it. Every operation returns a new object (like Python's `int` and `str`). `@dataclass(frozen=True)` (P09) does this for you.

**Callable objects.** `__call__` lets an instance behave like a function and still carry state: `Polynomial([1, 0, 2])(3.0)`. A trained model with a `__call__` is the same idea (PyTorch's `nn.Module`).

## Exercises

`Vector` (every method), `Polynomial` (`__init__`, `__repr__`, `__call__`, `__add__`, `__eq__`, `derivative`).

## Check yourself

- Why does `Vector(1, 2) == (1, 2)` give `False` and not an error?
- What breaks if `Vector` were mutable and hashable?
- NumPy's `a * b` is element-wise and `a @ b` is matrix multiplication. Which dunder methods does `ndarray` implement for each?
