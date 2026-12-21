# 2026 winter workouts

Winter 2026-27 plan (Dec 26, 2026 to Mar 19, 2027): open-source physics, control and physical AI.
Flagship: data-driven F-16 dynamics (SINDy, Koopman, neural ODE) plus MPC, with theory mornings and project afternoons. From Jan 2 the afternoon programming block ends with TCLab hardware practice. Korean public holidays are days off (Jan 1, Feb 6–9, Mar 1), and Feb 5 is a personal day off; the day-by-day schedule is `afternoon-workbook/schedule.md`.

- `Open-source physics, control and physical AI - plan.md`: the full plan
- `Winter Plan Tracker 2026-27 (two tracks).pdf`: printable weekly tracker
- `make_tracker.py`: regenerates the tracker PDF (`pip install reportlab`; needs DejaVu fonts)

## Folders

- `intro-sprint/`: a 7-hour warm-up (Dec 22–23) that tries linearization, SINDy, PID, LQR and MPC on a simulated TCLab heater, as a Jupyter notebook with built-in checks and a solutions notebook
- `linear-algebra-review/`: problem sheets and review notes for linear algebra (Lay ch. 1–7 plus control and system-ID topics beyond it)
- `afternoon-workbook/`: afternoon study material: twelve pure-Python lessons (OOP, decorators, generators, packaging), six math-programming modules (NumPy linear algebra to SINDy), twelve git drills, and the day-by-day schedule
- `tclab-practice/`: hands-on system ID and control on the TCLab kit from Jan 2, 2027 (labs, a tested system-ID module, an experiment runner that also works on the simulator)
- `hardware-control-kits/`: low-cost real hardware (TCLab, reaction-wheel pendulum, balancing robots) for practising system ID and control, with vendors and prices
- `.devcontainer/`: dev container configs: learning (VS Code with AI features off) and practical (VS Code with Copilot); see its README
