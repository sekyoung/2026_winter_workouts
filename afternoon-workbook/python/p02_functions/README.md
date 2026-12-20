# P02 · Functions as values: arguments, closures, scope (Day 2, 1 h)

**Goal:** treat functions as ordinary objects you can pass around, return and build at run time. This is the base of decorators (P03), callbacks (ODE right-hand sides) and the `key=` arguments everywhere in Python.

## Notes

**Arguments.** Order in a signature: positional, `*args` (extra positionals as a tuple), keyword-only, `**kwargs` (extra keywords as a dict). `def f(a, b=2, *args, scale=1.0, **kwargs)`. A bare `*` makes everything after it keyword-only: `def solve(A, b, *, tol=1e-8)` forces `solve(A, b, tol=1e-6)`, which keeps calls readable.

**Functions are objects.** `g = f` copies a reference. You can store them in lists and dicts, pass them (`sorted(xs, key=len)`, `solve_ivp(rhs, ...)`) and return them.

**Scope: LEGB.** A name is looked up in Local, Enclosing function, Global, Built-in scope, in that order. Assigning to a name inside a function makes it local, unless you declare `nonlocal` (enclosing function) or `global`.

**Closures.** A nested function that uses a variable of its enclosing function keeps that variable alive after the outer function returns. `make_scaler(3)` returns a function that remembers `k = 3`. Closures are lightweight objects with one method.

**Late binding.** A closure looks the variable up *when called*, not when created. `[lambda x: i * x for i in range(3)]` gives three functions that all use the last `i`. Bind early with a default argument `lambda x, i=i: i * x`, or use `functools.partial`.

**lambda** is a one-expression anonymous function. Use it for short `key=` functions; give anything longer a name with `def`.

## Exercises

`describe`, `call_with`, `make_counter`, `make_scaler`, `compose`, `make_scalers_buggy`, `make_scalers_fixed`, `newton`, `sort_by_norm`.

## Check yourself

- What does `def f(*, x)` mean, and why would an API designer use it?
- In `make_counter`, what goes wrong without `nonlocal`? Try it and read the error.
- `scipy.integrate.solve_ivp(fun, t_span, y0, args=(c,))`: how is `args` passed into `fun`?
