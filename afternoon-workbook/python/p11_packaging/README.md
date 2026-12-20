# P11 · Packages, modules and the command line (Day 11, 1 h)

**Goal:** turn loose scripts into an installable package with a command-line tool. Your flagship repo needs exactly this layout, and so does every upstream project you will contribute to.

## Notes

**Module vs package.** A module is one `.py` file. A package is a directory of modules with an `__init__.py`. `import wbsim.systems` loads `wbsim/__init__.py`, then `wbsim/systems.py`.

**The src layout.**
```
mine/
├── pyproject.toml
└── src/
    └── wbsim/
        ├── __init__.py      # public API: re-export the names users should import
        ├── systems.py
        ├── integrators.py
        └── cli.py
```
Putting the package under `src/` stops Python from importing it straight from the working directory, so your tests run against the *installed* package, as users would.

**pyproject.toml** is the one config file: build backend, name, version, dependencies, optional extras (`[project.optional-dependencies] dev = [...]`), console scripts and tool settings (ruff, pytest). `[project.scripts] wbsim = "wbsim.cli:main"` creates a `wbsim` command on install.

**Editable install.** `pip install -e mine/` installs a link to your source, so edits take effect without reinstalling. Contributing guides (PySINDy's included) start with `pip install -e ".[dev]"`.

**Imports inside a package.** Use relative imports between your own modules (`from .integrators import RK4`) or absolute ones (`from wbsim.integrators import RK4`). Never `sys.path` hacks in library code.

**`if __name__ == "__main__":`** runs code only when a file is executed directly, not when imported. With a console script you rarely need it.

**argparse.** `parser.add_argument("--t-end", type=float, default=1.0)` gives you typed options, defaults, `--help` and error messages for free. Write `main(argv=None)` and pass `argv` to `parse_args` so tests can call `main([...])` without a subprocess.

## Exercise (build it)

1. Create `python/p11_packaging/mine/` with the layout above.
2. Move your P07 systems (`Pendulum`, `Lorenz`) into `systems.py` with a `SYSTEMS = {"pendulum": (Pendulum, [1.0, 0.0]), "lorenz": (Lorenz, [1.0, 1.0, 1.0])}` table, and your P08 `Euler`, `RK4`, `make_integrator` into `integrators.py`.
3. In `__init__.py`, export `Euler, RK4, make_integrator, Lorenz, Pendulum` and set `__version__ = "0.1.0"`.
4. Write `cli.py` with `main(argv=None)`: options `--system`, `--method`, `--dt`, `--t-end`; print the final state as space-separated numbers with 6 decimals; return 0.
5. Write `pyproject.toml` (name `wbsim`, console script `wbsim`).
6. `pip install -e python/p11_packaging/mine` and run `wbsim --system lorenz --t-end 1` and `wbsim --help`.
7. `pytest python/p11_packaging` (the tests import from `mine/src`).

Reference version: `solution/`. Peek only if stuck.

## Check yourself

- What does `pip show -f wbsim` list after an editable install?
- Why does the src layout catch the bug "my tests pass only because I ran them from the repo root"?
- Open PySINDy's `pyproject.toml`. Which build backend, extras and tool settings does it use?
