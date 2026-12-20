# P01 · Core types, mutability, comprehensions (Day 1, 1 h)

**Goal:** get the everyday Python back: what is shared and what is copied, and the tools that replace hand-written loops.

## Notes

**Names point at objects.** `a = [1, 2]; b = a` gives two names for one list. `b.append(3)` changes what `a` shows too. `id(a) == id(b)` and `a is b` say they are the same object. Integers, floats, strings and tuples are *immutable*, so sharing them never surprises you; lists, dicts and sets are *mutable*.

**The mutable-default trap.** Default values are created once, when `def` runs, not on every call. `def f(x, items=[])` shares one list across all calls. Use `items=None` and create the list inside.

**Copies.** `list(a)`, `a[:]`, `a.copy()` and `dict(d)` are *shallow*: a new outer container holding the same inner objects. `copy.deepcopy` copies all the way down. A list of lists (a grid) is where this bites.

**Comprehensions.**
```python
[n * n for n in nums if n % 2 == 0]         # list
{k: v for k, v in pairs}                    # dict
{w.lower() for w in words}                  # set
sum(x * x for x in xs)                      # generator expression, no list built
```
Read them left to right as "the expression, for each item, if the condition".

**The collections module.** `defaultdict(list)` creates missing keys on first access (grouping without `if key not in d`). `Counter` counts hashable things and has `most_common(k)`. `deque` is a fast double-ended queue (used in P04).

**Unpacking.** `a, b = b, a` swaps. `first, *rest = seq` splits. `for i, x in enumerate(xs)` and `for a, b in zip(xs, ys)` replace index loops. `f(*args)` and `f(**kwargs)` unpack into a call (P02).

## Exercises

`exercises.py`: `append_bad`, `append_good`, `squares_of_evens`, `invert`, `group_by_first_letter`, `top_k_words`, `unique_in_order`, `head_and_tail`, `deep_vs_shallow`. Run `pytest python/p01_core_types`.

## Check yourself

- Why is `t = ([1], 2)` a tuple you can still change? What exactly is immutable about it?
- Can a list be a dict key? A tuple of lists? Why not? (Hint: hashing, P06.)
- Rewrite `out = []; for x in xs: if x > 0: out.append(2 * x)` as one comprehension.
