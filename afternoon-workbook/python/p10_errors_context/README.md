# P10 · Exceptions and context managers (Day 10, 1 h)

**Goal:** raise and catch errors deliberately, define your own exception types, and use `with` for guaranteed cleanup.

## Notes

**Raise specific, catch narrow.** Raise the most specific built-in that fits (`ValueError` for bad values, `TypeError` for wrong types, `KeyError`, `IndexError`, `RuntimeError` for "this failed to converge") with a message that includes the offending value. Catch only exceptions you can do something about. A bare `except:` or `except Exception:` that swallows errors hides bugs.

**try / except / else / finally.**
```python
try:
    x = risky()
except ZeroDivisionError:
    x = fallback          # handle the one case you understand
else:
    log(x)                # runs only if no exception
finally:
    close_things()        # runs no matter what
```

**Your own exceptions.** A small hierarchy (`SimulationError` → `DivergenceError`) lets callers catch your package's errors as a group. Store useful data as attributes (`.step`, `.value`) and pass a message to `super().__init__`.

**Chaining.** Inside an `except`, `raise NewError(...) from err` keeps the original traceback ("The above exception was the direct cause..."). `from None` hides it when it would only confuse.

**Context managers.** `with open(path) as f:` guarantees the file closes even if the block raises. Any object with `__enter__` and `__exit__` works. `__exit__(exc_type, exc, tb)` receives the exception if there was one; return `False` (or nothing) to let it propagate.

**@contextlib.contextmanager** is the short way: code before `yield` is `__enter__`, code after it (inside `finally`) is `__exit__`. Useful built-ins: `contextlib.suppress(FileNotFoundError)`, `contextlib.ExitStack`, `tempfile.TemporaryDirectory()`, `np.errstate(divide="ignore")`, `torch.no_grad()`.

## Exercises

`SimulationError`, `DivergenceError`, `iterate_map`, `safe_ratio`, `parse_float_list`, `Timer`, `temporary_attr`.

## Check yourself

- Why does `safe_ratio("a", 2)` have to raise rather than return the default?
- What happens in `Timer.__exit__` if it returns `True`? When could that ever be right?
- Find a `with` statement in the PySINDy or SciPy source. What does it guarantee?
