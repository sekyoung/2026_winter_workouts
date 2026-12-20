# P12 · Type hints and writing your own tests (Day 12, 1 h)

**Goal:** annotate code so the editor's type checker catches mistakes before you run anything, and write pytest tests yourself instead of only passing mine.

## Notes

**Hints are for tools.** `def mean(xs: Sequence[float]) -> float:` changes nothing at run time. Pyright/basedpyright (in your editor) or `mypy` read the hints and flag wrong calls, missing returns and `None` you forgot to handle.

**Common forms (Python 3.10+).**
| Hint | Meaning |
| --- | --- |
| `list[float]`, `dict[str, int]`, `tuple[float, float]` | built-in containers |
| `Sequence[float]`, `Iterable[str]`, `Mapping[str, Any]` (`collections.abc`) | accept anything list-like; prefer these for *arguments* |
| `int \| None` | optional value |
| `Callable[[float], float]` | a function from float to float |
| `TypeVar("T")`, `Generic[T]` | "same type in and out": `first(items: Sequence[T]) -> T \| None` |
| `TypedDict` | a dict with fixed, typed keys (rows of a log) |
| `Protocol` | structural interfaces (P08) |

Accept general types (`Sequence`), return specific ones (`list`).

**In this module the hints were removed from `exercises.py`:** writing them back is part of the exercise, and the tests check they are there.

**Writing tests with pytest.**
- A test is a function named `test_*` with plain `assert`s. pytest rewrites them to show the values on failure.
- `pytest.approx` for floats, `pytest.raises(ValueError, match="...")` for errors.
- `@pytest.mark.parametrize("name,order", [...])` runs one test over many inputs (used in P08's tests: read them).
- Fixtures (`@pytest.fixture`) build shared setup and are injected by argument name (`ex` in every workbook test is one: see `python/conftest.py`).
- Test behaviour, not implementation; include an edge case (empty input) and an error case.

## Exercises

1. In `exercises.py`, implement `mean`, `first`, `apply_all`, `Stack`, `load_points` **with full type hints**. `FlightPoint` is given.
2. Write `python/p12_typing_testing/test_mine.py` with at least: one parametrized test for `mean`, one fixture that builds a filled `Stack`, and one `pytest.raises` test. Run it.
3. Run the type checker: in VS Code, Pylance shows errors inline (type checking is set to "standard" in the dev container); on the command line run `basedpyright python/p12_typing_testing/exercises.py` (installed in the container). Then add a deliberate mistake (`mean(["a"])`) and see it flagged.

## Check yourself

- Why `Sequence[float]` and not `list[float]` for `mean`'s argument?
- What does the checker know about `first(["a", "b"])` that it would not know with `-> object`?
- Look at the tests in this workbook. Which ones would you change, now that you write your own?
