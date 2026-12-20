# P04 · Iterators, generators and itertools (Day 4, 1 h)

**Goal:** understand what `for` really does, and write generators that stream data lazily: simulation steps, log lines, mini-batches.

## Notes

**The protocol.** `for x in obj:` calls `it = iter(obj)` (which calls `obj.__iter__()`), then `next(it)` (`it.__next__()`) repeatedly until it raises `StopIteration`. An *iterable* has `__iter__`; an *iterator* also has `__next__` and returns itself from `__iter__`. A list is iterable but not an iterator; `iter(list)` gives you one.

**Generators.** A function containing `yield` returns a generator when called; nothing in its body runs until the first `next()`. Each `yield` hands out a value and *pauses*, keeping all local variables. Writing `Countdown` both ways shows how much bookkeeping `yield` saves.

**Lazy and infinite.** `euler_trajectory` never ends; you take what you need with `itertools.islice(gen, n)` or stop with a condition. Memory stays constant however long the run.

**Pipelines.** Chain generator expressions: each stage pulls one item at a time from the previous one.
```python
lines = open("log.txt")
clean = (ln.strip() for ln in lines)
data  = (parse(ln) for ln in clean if ln and not ln.startswith("#"))
```

**itertools worth knowing:** `islice`, `count`, `cycle`, `chain`, `product` (nested loops), `combinations`, `combinations_with_replacement` (you used it for the SINDy library in M06), `accumulate`, `groupby` (groups *consecutive* equal keys), `pairwise`, `batched` (3.12+).

**One-shot.** An iterator is consumed once. `list(gen)` twice gives `[]` the second time. If you need to go over data twice, keep a list or re-create the generator.

## Exercises

`Countdown` (class with `__iter__`/`__next__`), `countdown`, `euler_trajectory`, `take_until`, `windows`, `parse_log`, `grid_points`.

## Check yourself

- What does `next(g)` return the first time for `def g(): print("hi"); yield 1`? When is "hi" printed?
- Why does `windows(itertools.count(), 3)` not hang?
- What is the difference between `[x*x for x in xs]` and `(x*x for x in xs)`? When would you pick each?
