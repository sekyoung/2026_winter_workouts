# Afternoon workbook

Self-contained afternoon study material for the winter plan (Dec 26, 2026 to Mar 19, 2027), written to replace reading book chapters with short notes plus exercises you code and test.
Each afternoon is about 4 hours. In weeks 1–2 (twelve workbook days) it is:

- **13:30–14:30 pure Python (P01–P12):** the language itself, with extra weight on OOP: functions and closures, decorators, generators, classes, dunder methods, inheritance, ABCs, dataclasses, exceptions, packaging, type hints.
- **14:30–16:30 math programming (M01–M06):** turns the morning's linear algebra into working NumPy code.
- **16:30–17:30 git and collaboration (G01–G12).**

From week 3 the 13:30–16:30 block goes to the flagship (data-driven F-16 dynamics with SINDy, Koopman and MPC), built as a proper package with the P-track skills, and the git hour becomes real upstream and PR work. Evenings stay free.

**TCLab from Sat Jan 2.** The TCLab kit takes the end of the programming block: on workbook days 6–12 the math block is 14:30–16:00 and TCLab 16:00–16:30; from week 3 the flagship is 13:30–15:30 and TCLab 15:30–16:30. Material: [`../tclab-practice/`](../tclab-practice/README.md).

**Red days off.** Korean public holidays are not study days: Jan 1, Feb 6–9 (Seollal) and Mar 1. Feb 5 is also off (personal plans). Because Jan 1 is off, workbook days 6–12 run Jan 2–9 and the flagship starts Mon Jan 11.

## What is here

| Path | What it is |
| --- | --- |
| [`schedule.md`](schedule.md) | Day-by-day plan with dates and times (Seoul). `schedule.json` is the same data, used to fill the calendar |
| `python/p01_core_types/` … `p12_typing_testing/` | Pure Python, one hour each: P01 core types and comprehensions, P02 functions and closures, P03 decorators, P04 iterators and generators, P05 classes, P06 dunder methods, P07 inheritance and composition, P08 ABCs and Protocols, P09 dataclasses and enums, P10 exceptions and context managers, P11 packaging and a CLI (you build a small package `wbsim`), P12 type hints and writing your own tests |
| `python/m01_numpy_linalg/` | NumPy as a linear-algebra language: broadcasting, RREF, LU, Gram–Schmidt, power iteration |
| `python/m02_least_squares/` | Three least-squares solvers, conditioning, ridge, ARX identification, recursive least squares |
| `python/m03_svd/` | Low-rank approximation, image compression, pseudoinverse, PCA, optimal hard threshold |
| `python/m04_dynamics/` | RK4 and convergence order, finite-difference linearization, ZOH discretization, multisine excitation |
| `python/m05_dmd/` | Exact DMD, continuous-time eigenvalues, reconstruction, delay embedding, DMD with control |
| `python/m06_sindy/` | SINDy from scratch (library, derivatives, STLSQ), then the same fit in PySINDy |
| [`git-lab/`](git-lab/README.md) | Twelve one-hour git drills (commits to bisect, PR flow, fork/upstream, CI) and a sandbox script |
| `tools/` | `make_stubs.py` regenerates `exercises.py` from `solutions.py`; `make_schedule.py` regenerates the schedule |

Each Python module (P and M) has:

- `README.md`: the notes (theory mapped to code, pitfalls), the day split, open-ended **Explore** tasks and **Check yourself** questions
- `exercises.py`: function stubs with docstrings. **This is where you work.**
- `test_mXX.py`: tests that check your functions. Unfinished functions show as skipped, not failed
- `solutions.py`: reference solutions. Open only after your tests pass, or after 20 minutes stuck

Modules M07 (EDMD and Koopman with control), M08 (neural ODE in PyTorch) and M09 (MPC as a QP) come later, ahead of weeks 5, 7 and 8.

## Set up (once)

Easiest: open the repo in its dev container (see [`../.devcontainer/README.md`](../.devcontainer/README.md)); everything below is already installed. By hand:

```bash
cd afternoon-workbook
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                      # all tests skipped: nothing implemented yet
WB_SOLUTIONS=1 pytest       # all pass: checks the tests against the reference solutions
```

## A workbook afternoon

1. **13:30 pure Python.** Read the P lesson's notes (15 min), fill in its `exercises.py`, run `pytest python/p0X_...` until green.
2. **14:30 math.** Read the day's section of the M module README (about 20 min), with the morning's notes open. Implement the day's functions and run `pytest python/m0X_...` often.
3. If time is left, do one **Explore** task in a notebook (`notebooks/` in the module folder) and save one figure. With 2 hours, Explore is optional; the tests are not.
4. Answer the **Check yourself** questions in 2–3 lines each.
5. **16:30 git hour:** the day's drill in [`git-lab/drills.md`](git-lab/drills.md). From day 7 (G07), commit the day's work through an issue, branch and PR.

If a day runs over, carry the leftover into the next day rather than staying late.
