"""Write schedule.md (and schedule.json, used to fill the calendar) for the afternoon workbook.

Study days are Monday to Saturday, Sunday off, from Sat Dec 26, 2026 to Fri Mar 19, 2027.
Plan weeks start on Saturday, as in the winter plan (week 1 = Dec 26).
Edit the tables below and re-run:  python tools/make_schedule.py
"""
import datetime as dt
import json
from pathlib import Path

START, END = dt.date(2026, 12, 26), dt.date(2027, 3, 19)
SLOTS = {"morning": ("09:00", "11:30"), "python": ("13:30", "14:30"), "code": ("14:30", "16:30"), "git": ("16:30", "17:30")}
# From week 3 there is no separate Python hour: the code block runs 13:30-16:30.
FLAGSHIP_CODE = ("13:30", "16:30")

# Days 1-12: one workbook session per study day (math module, git drill, pure-Python lesson).
DAILY = [
    ("M01 NumPy as a linear-algebra language, part 1: broadcasting, rref, null space", "python/m01_numpy_linalg", "G01 Commits that explain themselves"),
    ("M01 part 2: LU, modified Gram-Schmidt, power iteration", "python/m01_numpy_linalg", "G02 Looking at history and undoing safely"),
    ("M02 Least squares, part 1: three solvers, conditioning, ridge", "python/m02_least_squares", "G03 Branches and merging"),
    ("M02 part 2: ARX identification and recursive least squares", "python/m02_least_squares", "G04 Merge conflicts"),
    ("M03 SVD, part 1: low rank, compression, pseudoinverse", "python/m03_svd", "G05 Rebase and cleaning up history"),
    ("M03 part 2: PCA and choosing the rank (hard threshold)", "python/m03_svd", "G06 Remotes: fetch, pull, push"),
    ("M04 Dynamics, part 1: RK4 and convergence order", "python/m04_dynamics", "G07 Pull-request flow on your own repo"),
    ("M04 part 2: linearize, ZOH discretize, excitation; install AeroBenchVVPython", "python/m04_dynamics", "G08 Fork and upstream (PySINDy)"),
    ("M05 DMD, part 1: exact DMD, eigenvalues, reconstruction", "python/m05_dmd", "G09 Tests, linters, pre-commit, CI"),
    ("M05 part 2: delay embedding and DMD with control", "python/m05_dmd", "G10 Issues, READMEs, PR descriptions"),
    ("M06 SINDy, part 1: library and derivatives", "python/m06_sindy", "G11 Stash, cherry-pick, reflog"),
    ("M06 part 2: STLSQ, full pipeline, PySINDy comparison", "python/m06_sindy", "G12 Tags, releases, bisect"),
]

PYTHON = [
    ('P01 Core types, mutability, comprehensions', 'p01_core_types'),
    ('P02 Functions as values: args, closures, scope', 'p02_functions'),
    ('P03 Decorators', 'p03_decorators'),
    ('P04 Iterators, generators, itertools', 'p04_iterators'),
    ('P05 Classes from scratch', 'p05_classes'),
    ('P06 Dunder methods (Vector, Polynomial)', 'p06_dunder'),
    ('P07 Inheritance, super(), composition', 'p07_inheritance'),
    ('P08 Abstract base classes and Protocols', 'p08_abc_protocols'),
    ('P09 dataclasses and enums', 'p09_dataclasses'),
    ('P10 Exceptions and context managers', 'p10_errors_context'),
    ('P11 Packages, modules, command line', 'p11_packaging'),
    ('P12 Type hints and writing your own tests', 'p12_typing_testing'),
]

# Weeks 3-12: flagship work (from the winter plan's weekly checklist).
WEEKLY_CODE = {
    3: "Flagship: generate F-16 flight data with excitation inputs (AeroBenchVVPython + M04); first SINDy fits",
    4: "Flagship: SINDy on F-16 longitudinal dynamics; submit first upstream PR",
    5: "Flagship: SINDy validation on held-out manoeuvres; M07 EDMD/Koopman workbook",
    6: "Flagship: EDMD with control on the F-16 (PyKoopman)",
    7: "Flagship: neural ODE baseline in PyTorch (M08 workbook); Gate 2",
    8: "Flagship: MPC on each identified model vs MPC on the true model (M09 workbook)",
    9: "Flagship: robustness of each MPC under noise and model error; PR 2",
    10: "Flagship: final F-16 benchmark; PR 3",
    11: "Flagship: write-up, plots, upstream example notebooks",
    12: "Flagship: posts, CONTRIBUTIONS.md, tidy repos",
}
WEEKLY_GIT = "Standing hour: upstream PR reviews, flagship PR flow, read one merged upstream PR"

# Morning theory per plan week (from the winter plan; Pro Git moved to the afternoon git hour).
MORNING = {
    1: "Linear algebra: review notes Part II and problem sheet 8 (beyond Lay)",
    2: "Linear algebra: projections, eigen, SVD (MML ch. 3-4) and problem sheets",
    3: "Probability: rules, Bayes, covariance, multivariate Gaussian (MML ch. 6)",
    4: "MML ch. 8-9 (maximum likelihood, linear regression); Strogatz ch. 2-3",
    5: "Strogatz ch. 5-6 (linear systems, phase plane); MML ch. 7 optimization",
    6: "Strogatz ch. 7-8 (limit cycles, bifurcations); Lagrange multipliers and KKT",
    7: "Modern Robotics ch. 2-3 (configuration space, SO(3)/SE(3))",
    8: "Modern Robotics ch. 4; Lagrangian/Hamiltonian review",
    9: "Modern Robotics ch. 8 (dynamics of open chains)",
    10: "Optional: Kalman filter (linear, extended, unscented)",
    11: "Light: re-derive what the write-up needs",
    12: "Light: re-derive what the write-up needs",
}

REPO = "https://github.com/sekyoung/2026_winter_workouts/tree/main/afternoon-workbook"
PLAN = "https://github.com/sekyoung/2026_winter_workouts/blob/main/Open-source%20physics%2C%20control%20and%20physical%20AI%20-%20plan.md"


def study_days():
    d = START
    while d <= END:
        if d.weekday() != 6:  # Sunday off
            yield d
        d += dt.timedelta(days=1)


def main():
    rows = []
    for i, d in enumerate(study_days()):
        week = (d - START).days // 7 + 1
        if i < len(DAILY):
            code, folder, git = DAILY[i]
            py, py_folder = PYTHON[i]
            code_link = f"{REPO}/{folder}"
            py_link = f"{REPO}/python/{py_folder}"
            git_link = f"{REPO}/git-lab/drills.md"
        else:
            code, git = WEEKLY_CODE[week], WEEKLY_GIT
            py = py_link = None
            code_link = PLAN
            git_link = f"{REPO}/git-lab/drills.md#weeks-312--the-standing-hour"
        rows.append({"date": d.isoformat(), "weekday": d.strftime("%a"), "week": week,
                     "morning": MORNING[week], "python": py, "python_link": py_link, "code": code, "code_link": code_link,
                     "git": git, "git_link": git_link})

    root = Path(__file__).resolve().parent.parent
    (root / "schedule.json").write_text(json.dumps({"slots": SLOTS, "days": rows}, indent=1, ensure_ascii=False) + "\n")

    s = SLOTS
    out = ["# Daily schedule, Dec 26, 2026 to Mar 19, 2027", "",
           f"Monday to Saturday, Sunday off. Times (Seoul): linear algebra / theory {s['morning'][0]}–{s['morning'][1]}, "
           f"pure Python {s['python'][0]}–{s['python'][1]}, math programming {s['code'][0]}–{s['code'][1]}, git {s['git'][0]}–{s['git'][1]} "
           f"(from week 3: flagship programming {FLAGSHIP_CODE[0]}–{FLAGSHIP_CODE[1]}). Evenings are free.", "",
           "Generated by `tools/make_schedule.py`; edit that file, not this one.", "",
           "## Weeks 1–2: workbook days", "",
           "| Day | Date | Pure Python (1 h) | Math programming (2 h) | Git (1 h) |", "| --- | --- | --- | --- | --- |"]
    for i, r in enumerate(rows[: len(DAILY)]):
        out.append(f"| {i + 1} | {r['weekday']} {r['date']} | {r['python']} | {r['code']} | {r['git']} |")
    out += ["", "## Weeks 3–12: flagship weeks", "",
            "| Week | Starts | Programming (3 h/day) | Git (1 h/day) |", "| --- | --- | --- | --- |"]
    seen = set()
    for r in rows[len(DAILY):]:
        if r["week"] in seen:
            continue
        seen.add(r["week"])
        out.append(f"| {r['week']} | {r['weekday']} {r['date']} | {r['code']} | {WEEKLY_GIT} |")
    out += ["", "## Mornings (theory)", "", "| Week | Morning (2.5 h) |", "| --- | --- |"]
    out += [f"| {w} | {m} |" for w, m in MORNING.items()]
    (root / "schedule.md").write_text("\n".join(out) + "\n")
    print(f"{len(rows)} study days written")


if __name__ == "__main__":
    main()
