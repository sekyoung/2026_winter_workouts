# P07 · Inheritance, super() and composition (Day 7, 1 h)

**Goal:** know when to inherit, when to compose, and how `super()` and method resolution work.

## Notes

**Inheritance: "is a".** `class Pendulum(DynamicalSystem)` gets every method of the base class and can *override* some. Code written for a `DynamicalSystem` (like `simulate_euler`) works on any subclass: that is polymorphism.

**super().** `super().__init__(...)` runs the parent's initializer so its attributes get set. `super().rhs(t, x)` calls the parent's version from inside an override, so `ForcedPendulum` adds the input without copying the pendulum equations. Never call `Pendulum.rhs(self, ...)` by name if `super()` will do: it breaks under multiple inheritance.

**Method resolution order (MRO).** `ForcedPendulum.__mro__` is the order Python searches for an attribute: `ForcedPendulum → Pendulum → DynamicalSystem → object`. `super()` means "the next class in the MRO", not "my parent" (they are the same in single inheritance).

**A base method that raises.** `DynamicalSystem.rhs` raises `NotImplementedError` to say "subclasses must provide this". P08 shows the stricter way (abstract base classes), which fails at construction time instead of call time.

**Composition: "has a".** `Recorder` holds a system and adds behaviour around it, without inheriting from it. `__getattr__` (called only when normal lookup fails) forwards everything else to the wrapped object. Composition keeps classes small and lets you combine features freely: a Recorder can wrap a Pendulum, a Lorenz or anything else with an `rhs`.

**Rule of thumb.** Inherit when the subclass is genuinely a special case and should be usable wherever the base is expected (the Liskov substitution principle). Otherwise compose. Deep inheritance trees (more than 2–3 levels) are a warning sign.

## Exercises

`DynamicalSystem` (`__init__`, `rhs`, `describe`; `simulate_euler` is given), `Pendulum`, `ForcedPendulum`, `Lorenz`, `Recorder`.

## Check yourself

- In `ForcedPendulum.__init__`, what happens to `self.name` if you set it *before* calling `super().__init__`?
- Why does `Recorder` not need to inherit from `DynamicalSystem` for `simulate_euler(rec, ...)` to work?
- Sketch the classes for the flagship: where would you use inheritance, and where composition (system, identified model, integrator, controller)?
