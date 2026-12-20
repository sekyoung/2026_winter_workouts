# P09 · dataclasses and enums (Day 9, 1 h)

**Goal:** stop writing boilerplate `__init__`/`__repr__`/`__eq__` for parameter and config objects, and replace magic strings with enums.

## Notes

**@dataclass.** Annotated class attributes become fields; the decorator writes `__init__`, `__repr__` and `__eq__` in field order.
```python
@dataclass(frozen=True)
class AircraftParams:
    name: str
    mass: float
    wing_area: float
    cl_alpha: float = 5.7      # fields with defaults must come after those without
```

**Options that matter.** `frozen=True`: read-only, and hashable. `order=True`: adds `<`, `>`. `slots=True` (3.10+): less memory, no accidental new attributes. `kw_only=True`: force keyword arguments.

**Validation.** `__post_init__` runs after the generated `__init__`. Raise there for invalid values.

**Mutable defaults.** `outputs: list[str] = []` is refused by `dataclass` (it is the P01 trap). Use `field(default_factory=list)`.

**Helpers.** `dataclasses.asdict(obj)` (nested dict, e.g. for JSON/YAML), `replace(obj, mass=...)` (a modified copy: the way to "change" a frozen object), `fields(cls)`.

**Enums.** `class Method(Enum): EULER = "euler"`. `Method("euler")` converts from a string (from a config file or command line), `Method.EULER.value` converts back, and a typo like `Method.EULR` fails immediately instead of silently falling through an `if` chain.

**Dataclass vs class vs dict vs NamedTuple.** Dict: quick, no checking. NamedTuple: immutable, tuple-like, positional. Dataclass: the default for records with behaviour. Hand-written class: when invariants or complex behaviour dominate (P05).

## Exercises

`AircraftParams` (`__post_init__`, `wing_loading`), `SimConfig` (`n_steps`, `from_dict`, `to_dict`), `heavier`. The fields are already written; `Method` is given.

## Check yourself

- Why can a frozen dataclass be a dict key but a regular one cannot?
- Where in the F-16 flagship would you use a frozen dataclass, and where a mutable one?
- Read `pysindy`'s or `scipy.integrate.solve_ivp`'s options. Would a config dataclass make them nicer?
