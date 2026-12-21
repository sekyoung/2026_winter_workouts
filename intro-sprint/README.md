# Intro sprint: the whole winter in 7 hours

A short tour of everything the 12-week plan teaches (linearization, SINDy, PID, LQR, MPC) on one small plant, before the plan starts on Dec 26. Each tool gets only a first look. What this sprint should give you is a feel for what each tool does and where it breaks, so the 12 weeks have hooks to hang on.

**When:** Tue Dec 22 (about 4.5 h) and Wed Dec 23 morning (about 3 h).

**Plant:** a simulated TCLab heater (`plant.py`). It has the same physics as the kit that arrives by Dec 30, so on Jan 2 the same controllers run on real hardware. It has two states: heater temperature TH and sensor temperature TC. The input is heater power 0–100 %. It is mildly nonlinear because of radiation, and slow (time constants about 100 s and 20 s).

## Files

| File | What it is |
| --- | --- |
| `intro_sprint.ipynb` | **Where you work.** Notes, function stubs, a Check cell and a Try cell for each session |
| `intro_sprint_solutions.ipynb` | Reference solutions, run, with plots. Open only after your check passes, or after 20 minutes stuck |
| `plant.py` | The simulated heater (given). The notebook imports it, so keep it next to the notebook |

## Set up (15 min)

```bash
cd intro-sprint
pip install -r ../afternoon-workbook/requirements.txt   # skip in the dev container
jupyter lab intro_sprint.ipynb                          # or open it in VS Code
```

Run the cells from top to bottom. After each session, the Check cell prints ✓ when a function passes and · when it is not written yet. A wrong function stops the cell with an AssertionError. The models you build in the S1 Try cell are reused in S3–S6.

## Schedule

| When | Session | Functions you write | Plan week it previews |
| --- | --- | --- | --- |
| **Tue** 0:00–0:15 | Set up, read `plant.py` | none | |
| 0:15–1:15 | **S1 Models:** steady state, linearize, discretize | `operating_point`, `linearize`, `zoh` | M04, weeks 1–2 |
| 1:15–2:30 | **S2 SINDy:** identify the plant from data | `fit_sindy`, `sindy_rhs`, `nrmse_fit` | M06, weeks 3–5 |
| *break* | | | |
| 2:45–4:15 | **S3 PID:** tune from the model, anti-windup | `fopdt_from_linear`, `imc_pi`, `PID.__call__` | TCLab weeks 5–6 |
| 4:15–4:30 | Write today's notes | | |
| **Wed** 0:00–1:00 | **S4 LQR:** optimal state feedback | `dlqr`, `steady_target`, `LQR.__call__` | TCLab week 7 |
| 1:00–2:30 | **S5 MPC:** LQR with constraints, as a least-squares problem | `prediction_matrices`, `mpc_first_move`, `MPC.__call__` | M09, weeks 8–9 |
| 2:30–3:00 | **S6 Race:** all four controllers on one scenario, write `NOTES.md` | none | write-up weeks |

If you run behind, drop the Try extras, not the sessions. The point is to touch all five tools.

## What this sprint skips (on purpose)

Koopman/EDMD and neural ODEs (weeks 5–7), Kalman filtering (week 10), a real QP solver, nonlinear MPC, and real hardware (Jan 2). You meet each of them later in the plan.
