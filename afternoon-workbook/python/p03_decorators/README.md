# P03 · Decorators (Day 3, 1 h)

**Goal:** read and write decorators, including ones with arguments. You will meet them constantly: `@property`, `@classmethod`, `@dataclass`, `@pytest.fixture`, `@functools.cache`, `@torch.no_grad()`, `@jax.jit`.

## Notes

**The one rule.**
```python
@deco
def f(x): ...
```
is exactly `f = deco(f)`. A decorator is any callable that takes a function and returns something (usually a new function that wraps the old one).

**The standard shape.**
```python
import functools

def deco(func):
    @functools.wraps(func)          # copy __name__, __doc__, ... onto the wrapper
    def wrapper(*args, **kwargs):   # accept anything, so it works on any function
        # before
        result = func(*args, **kwargs)
        # after
        return result
    return wrapper
```
Without `functools.wraps`, every decorated function would be called "wrapper" in tracebacks and help().

**State on the wrapper.** Functions are objects, so `wrapper.calls = 0` attaches data to it. That is how `count_calls` and `memoize` keep their counters and caches.

**Decorators with arguments** need one more level: `@repeat(3)` first calls `repeat(3)`, which must *return* the decorator.
```python
def repeat(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs): ...
        return wrapper
    return decorator
```

**Decorators that do not wrap.** `register` just records the function and returns it unchanged. Plug-in registries in libraries work this way.

**Stacking.** `@a` above `@b` above `def f` means `f = a(b(f))`: the decorator nearest the function is applied first.

**In the standard library:** `functools.cache` / `lru_cache(maxsize=...)` (memoize), `functools.wraps`, `contextlib.contextmanager` (P10), `dataclasses.dataclass` (P09), `property`, `staticmethod`, `classmethod` (P05). Classes can be decorated too.

## Exercises

`count_calls`, `timed`, `repeat`, `memoize`, `validate_positive`, `register`.

## Check yourself

- What does `@functools.lru_cache` require of the function's arguments, and why? (Hint: dict keys.)
- `test_memoize` checks that `fib(30)` calls the inner function only 31 times. Why does that work, when the recursion calls `fib` by name?
- Write out, without the `@` syntax, what `@timed @count_calls def f` does.
