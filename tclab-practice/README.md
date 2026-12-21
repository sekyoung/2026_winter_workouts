# TCLab practice

Hands-on system identification and control on the TCLab temperature control kit (two heaters, two temperature sensors, Arduino), alongside the simulation work in the winter plan. The kit was ordered on 2026-12-21 and is due by Dec 30; practice starts **Sat Jan 2, 2027**. Why this kit: see [`../hardware-control-kits/README.md`](../hardware-control-kits/README.md).

Everything here runs on the real kit or on the `tclab` simulator (same API), so you can try a lab before the kit arrives or when it is unplugged: add `--sim --speedup 30` to `run_experiment.py`.

## When (Seoul time, Monday to Saturday, no Korean public holidays)

| Dates | Slot | Track |
| --- | --- | --- |
| Jan 2 – Jan 9 (workbook days 6–12) | 16:00–16:30, the last half hour of the math block (math runs 14:30–16:00) | L01–L07: first contact, step test, FOPDT and energy-balance fits, SINDy |
| Jan 11 – Mar 19 (weeks 3–12) | 15:30–16:30, the last hour of the programming block (flagship runs 13:30–15:30) | Weekly blocks below |

| Weeks | Dates | Topic | Ties to |
| --- | --- | --- | --- |
| 3–4 | Jan 11 – Jan 22 | System ID deep dive: both heaters (MIMO ARX), recursive least squares online, parameter uncertainty, PySINDy with control, validation on a fresh day | M02, M06, flagship SINDy weeks |
| 5–6 | Jan 23 – Feb 4 (Feb 5 off) | PID: IMC tuning from the identified FOPDT, anti-windup, set-point and disturbance tests (heater 2 as disturbance), sim vs real | Strogatz / linear systems mornings |
| 7 | Feb 10 – Feb 12 | State space: ZOH-discretize the energy-balance model, pole placement, LQR with integral action | M04, Seollal week (Feb 6, 8, 9 off) |
| 8–9 | Feb 13 – Feb 26 | MPC as a QP with the identified model, input limits 0–100 %, then MPC with model mismatch (ARX vs SINDy model), both heaters | M09, flagship MPC weeks |
| 10 | Feb 27 – Mar 5 | Kalman filter for the heater state, MPC + estimator (Mar 1 off) | optional Kalman mornings |
| 11–12 | Mar 6 – Mar 19 | Write-up: one notebook comparing the identified models and controllers on real data, plots, short README section for the portfolio | flagship write-up weeks |

Labs L01–L07 are in [`labs.md`](labs.md). Week 3–12 notes and modules (T02 PID, T03 state space and LQR, T04 MPC, T05 Kalman) are written ahead of each block.

## What is here

| Path | What it is |
| --- | --- |
| [`labs.md`](labs.md) | Session-by-session instructions for L01–L07 and the weekly blocks, with **Check yourself** questions |
| `run_experiment.py` | Runs a step or PRBS test on the kit (or the simulator) and saves a CSV in `data/`. Heaters switch off at the end, on Ctrl-C, or above 70 °C |
| `t01_system_id/` | Tested module, same pattern as the afternoon workbook: `exercises.py` (you work here), `test_t01.py`, `solutions.py` (open after your tests pass). FOPDT step response, ARX by least squares, dead-time scan, energy-balance fit, RK4 simulation, fit metric |
| `data/` | Your logged runs (commit them: real data is part of the portfolio) |

## Set up (once, on Jan 2)

1. Plug the TCLab into a USB port and connect the 5 V power supply (the heaters need it; USB alone only powers the Arduino).
2. Install and test:
   ```bash
   cd tclab-practice
   pip install -r requirements.txt
   pytest                       # all skipped: nothing implemented yet
   WB_SOLUTIONS=1 pytest        # all pass
   python -c "import tclab; tclab.diagnose()"
   ```
3. **Where the code runs.** The kit must be on the machine whose Python talks to it. If you use the Coder dev container on jinjuserver, plug the kit into jinjuserver and pass the serial port into the container (`"runArgs": ["--device=/dev/ttyACM0"]` in a local copy of the devcontainer config, and make sure your user is in the `dialout` group on the host). If that is a hassle, run the TCLab labs on the computer the kit is plugged into, with a plain venv, and push the CSVs.
4. Linux shows the kit as `/dev/ttyACM0`; Windows as a COM port. `tclab` finds it on its own.

Safety: the heaters reach about 60 °C at 100 %. Don't touch the heater sinks during a run, and keep the kit away from paper.
