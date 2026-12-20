# P05 · Classes from scratch (Day 5, 1 h)

**Goal:** write classes with confidence: attributes, methods, `self`, properties, class attributes, classmethods and staticmethods. This is the start of the OOP block (P05 to P09).

## Notes

**Why classes.** A class bundles state with the operations that keep it valid. A `BankAccount` can never go negative because the only way to change the balance is through methods that check. Free functions plus a dict cannot promise that.

**Anatomy.**
```python
class Pendulum:
    count = 0                      # class attribute: one value shared by all instances

    def __init__(self, L, g=9.81): # runs when you call Pendulum(...); sets up the instance
        self.L = L                 # instance attribute: one per object
        self.g = g
        Pendulum.count += 1

    def rhs(self, x):              # method: Python passes the instance as self
        ...
```
`p.rhs(x)` is `Pendulum.rhs(p, x)`. There is nothing magic about the name `self`; it is a convention.

**Instance vs class attributes.** Reading `p.count` looks on the instance first, then the class. *Assigning* `p.count = 5` creates an instance attribute that hides the class one. Change shared state via the class: `Pendulum.count += 1`.

**Properties.** `@property` makes a method look like an attribute: `p.period` instead of `p.period()`. Use it for values computed from other attributes, and with `@x.setter` to validate on assignment. No setter means read-only (assigning raises `AttributeError`). Store the real value under a "private" name like `self._L` (a convention: Python does not enforce privacy).

**Three kinds of method.**
| Kind | First argument | Use |
| --- | --- | --- |
| normal | `self` (the instance) | most methods |
| `@classmethod` | `cls` (the class) | alternative constructors: `Pendulum.with_period(2.0)`, `dict.fromkeys`, `np.array` style |
| `@staticmethod` | none | a plain function that lives in the class namespace for organisation |

A classmethod uses `cls(...)`, not `Pendulum(...)`, so subclasses get the right type back (P07).

**`__repr__`.** Always write one. It is what the REPL, debugger and error messages show. Aim for something that looks like the constructor call.

## Exercises

`BankAccount` (all methods), `Pendulum` (`__init__`, `length` property and setter, `period`, `rhs`, `with_period`, `deg`).

## Check yourself

- What happens if you forget `self` in `def rhs(x)` and call `p.rhs(x)`? Read the error message.
- Why does `__init__` assign `self.length = L` (through the setter) rather than `self._L = L`?
- When would you choose a module-level function over a staticmethod?
