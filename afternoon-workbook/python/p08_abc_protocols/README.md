# P08 · Abstract base classes and Protocols (Day 8, 1 h)

**Goal:** define interfaces two ways (nominal with ABCs, structural with Protocols) and see how library APIs like scikit-learn's `fit`/`predict` (which PySINDy and PyKoopman follow) are built.

## Notes

**ABCs.** Inherit from `abc.ABC` and mark required methods with `@abstractmethod`. The class cannot be instantiated until a subclass implements *all* of them, so a missing method fails loudly at construction, not halfway through a simulation. ABCs can also carry shared concrete methods (`integrate` here is written once, in terms of the abstract `step`). That is the *template method* pattern.

**Abstract properties.** Stack `@property` over `@abstractmethod` to require a read-only attribute such as `order`.

**Duck typing.** Python does not require inheritance to call a method: if it has `rhs`, you can integrate it. That is why `Decay` in the tests works with no base class.

**Protocols (typing).** A `Protocol` writes duck typing down so a type checker can verify it: any class with a matching `rhs(t, x)` *is* a `HasRhs`, with no inheritance. `@runtime_checkable` also allows `isinstance(obj, HasRhs)` (it only checks that the method exists, not its signature).

| | ABC | Protocol |
| --- | --- | --- |
| Membership | must inherit | any class with the methods |
| Checked | at instantiation | by the type checker (and shallowly by isinstance) |
| Shared code | yes | no (it is only a description) |
| Use when | you own the hierarchy | you accept other people's objects |

**Factories.** `make_integrator("rk4")` turns configuration strings into objects in one place. Combine with P03's `register` decorator and users can add their own entries without editing the factory.

## Exercises

`Euler`, `Heun`, `RK4` (property `order` and `step`), `run`, `make_integrator`. `Integrator` and `HasRhs` are given; read them first.

## Check yourself

- What exact error does `Integrator()` raise, and when? Compare with P07's base `rhs` that raises only when called.
- Look up `sklearn.base.BaseEstimator`. Is scikit-learn's estimator API an ABC, a Protocol or a convention?
- `test_orders` measures the order from two step sizes. Why does it compare `log2` of the error ratio?
