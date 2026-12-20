"""P09: dataclasses and enums.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/p09_dataclasses
Unfinished functions show up as skipped tests.
"""
from dataclasses import asdict, dataclass, field, replace
from enum import Enum

GIVEN = ["Method"]


class Method(Enum):
    """GIVEN. Integration methods as an Enum."""

    EULER = "euler"
    RK4 = "rk4"


@dataclass(frozen=True)
class AircraftParams:
    """Immutable aircraft parameters. Fields (in this order): name: str, mass: float (kg),
    wing_area: float (m^2), cl_alpha: float = 5.7 (per rad).

    __post_init__ must raise ValueError if mass or wing_area is not positive.
    Method wing_loading() returns mass / wing_area. frozen=True makes instances read-only and hashable.
    """
    name: str
    mass: float
    wing_area: float
    cl_alpha: float = 5.7

    def __post_init__(self):
        raise NotImplementedError

    def wing_loading(self):
        raise NotImplementedError


@dataclass
class SimConfig:
    """Mutable simulation settings: dt: float = 0.01, t_end: float = 10.0, method: Method = Method.RK4,
    outputs: list[str] = field(default_factory=list)  (never use a bare [] default: see P01).

    Property-like method n_steps() = round(t_end / dt).
    Class method from_dict(d) builds a SimConfig from a plain dict where method is a string like "euler".
    """
    dt: float = 0.01
    t_end: float = 10.0
    method: Method = Method.RK4
    outputs: list[str] = field(default_factory=list)

    def n_steps(self):
        raise NotImplementedError

    @classmethod
    def from_dict(cls, d):
        raise NotImplementedError

    def to_dict(self):
        """Plain dict (method as its string value) that from_dict can read back. Use dataclasses.asdict."""
        raise NotImplementedError


def heavier(p: AircraftParams, factor: float) -> AircraftParams:
    """A copy of p with mass multiplied by factor, using dataclasses.replace (p itself is frozen)."""
    raise NotImplementedError
