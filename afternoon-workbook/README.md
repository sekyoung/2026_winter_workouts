# Afternoon workbook

Self-contained afternoon study material for the winter plan (Dec 26, 2026 to Mar 19, 2027), written to replace reading book chapters with short notes plus exercises you code and test.
Each afternoon is about 4 hours: **3 hours of programming** that turns that morning's linear algebra into working code, and **1 hour of git and collaboration** practice. Evenings stay free.

Weeks 1–2 are twelve workbook days (one Python session plus one git drill per day). From week 3 the programming time goes to the flagship (data-driven F-16 dynamics with SINDy, Koopman and MPC), and the git hour becomes real upstream and PR work.

## What is here

| Path | What it is |
| --- | --- |
| [`schedule.md`](schedule.md) | Day-by-day plan with dates and times (Seoul). `schedule.json` is the same data, used to fill the calendar |
| `python/m01_numpy_linalg/` | NumPy as a linear-algebra language: broadcasting, RREF, LU, Gram–Schmidt, power iteration |
| `python/m02_least_squares/` | Three least-squares solvers, conditioning, ridge, ARX identification, recursive least squares |
| `python/m03_svd/` | Low-rank approximation, image compression, pseudoinverse, PCA, optimal hard threshold |
| `python/m04_dynamics/` | RK4 and convergence order, finite-difference linearization, ZOH discretization, multisine excitation |
| `python/m05_dmd/` | Exact DMD, continuous-time eigenvalues, reconstruction, delay embedding, DMD with control |
| `python/m06_sindy/` | SINDy from scratch (library, derivatives, STLSQ), then the same fit in PySINDy |
| [`git-lab/`](git-lab/README.md) | Twelve one-hour git drills (commits to bisect, PR flow, fork/upstream, CI) and a sandbox script |
| `tools/` | `make_stubs.py` regenerates `exercises.py` from `solutions.py`; `make_schedule.py` regenerates the schedule |

Each Python module has:

- `README.md`: the notes (theory mapped to code, pitfalls), the day split, open-ended **Explore** tasks and **Check yourself** questions
- `exercises.py`: function stubs with docstrings. **This is where you work.**
- `test_mXX.py`: tests that check your functions. Unfinished functions show as skipped, not failed
- `solutions.py`: reference solutions. Open only after your tests pass, or after 20 minutes stuck

Modules M07 (EDMD and Koopman with control), M08 (neural ODE in PyTorch) and M09 (MPC as a QP) come later, ahead of weeks 5, 7 and 8.

## Set up (once)

```bash
cd afternoon-workbook
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                      # all tests skipped: nothing implemented yet
WB_SOLUTIONS=1 pytest       # all pass: checks the tests against the reference solutions
```

## A workbook afternoon

1. **13:30** Read the day's section of the module README (20–30 min). Keep the morning's notes open.
2. Implement the day's functions in `exercises.py`. Run `pytest python/m0X_...` often; aim for green, not perfect.
3. Do at least one **Explore** task in a notebook (`notebooks/` in the module folder) and save one figure.
4. Answer the **Check yourself** questions in 2–3 lines each at the bottom of your notebook.
5. **16:30** Git hour: the day's drill in [`git-lab/drills.md`](git-lab/drills.md). From day 7 (G07), commit the day's module work through an issue, branch and PR.

If a day runs over, carry the leftover into the next day rather than staying late. The Explore tasks are the part to cut first; the tests are the part to keep.
