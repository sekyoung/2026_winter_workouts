"""Run a TCLab experiment and save it as CSV (works on the real kit or the simulator).

Examples (from tclab-practice/):
    python run_experiment.py step --q1 50 --minutes 20 --out data/step_q1_50.csv
    python run_experiment.py prbs --minutes 20 --out data/prbs_q1.csv
    python run_experiment.py step --sim --speedup 30 --out data/sim_step.csv   # no kit needed

Columns: t [s], T1, T2 [degC], Q1, Q2 [% heater].
The heaters are switched off when the run ends or when you press Ctrl-C.
"""
import argparse
import csv
import sys

import numpy as np

SAFE_T = 70.0  # degC: stop if a sensor goes above this


def step_profile(n, q1, start=30):
    """Heater 1 off for `start` seconds, then at q1 percent."""
    u = np.zeros(n)
    u[start:] = q1
    return u


def prbs_profile(n, low=20.0, high=70.0, hold=60, seed=0):
    """Random two-level signal: switches between low and high every `hold` s with probability 1/2."""
    rng = np.random.default_rng(seed)
    u = np.empty(n)
    level = high
    for k in range(0, n, hold):
        if rng.random() < 0.5:
            level = high if level == low else low
        u[k : k + hold] = level
    return u


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("kind", choices=["step", "prbs"])
    p.add_argument("--q1", type=float, default=50.0, help="step size for heater 1 [percent]")
    p.add_argument("--minutes", type=float, default=20.0)
    p.add_argument("--seed", type=int, default=0, help="PRBS seed (use a new one for validation data)")
    p.add_argument("--sim", action="store_true", help="use the tclab simulator instead of the kit")
    p.add_argument("--speedup", type=float, default=1.0, help="simulator only: run faster than real time")
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)

    from tclab import clock, setup

    n = int(a.minutes * 60)
    u1 = step_profile(n, a.q1) if a.kind == "step" else prbs_profile(n, seed=a.seed)
    Lab = setup(connected=not a.sim, speedup=a.speedup if a.sim else 1)
    rows = []
    with Lab() as lab:
        try:
            for t in clock(n - 1, 1):
                k = min(int(round(t)), n - 1)
                lab.Q1(u1[k])
                rows.append((t, lab.T1, lab.T2, u1[k], 0.0))
                if k % 30 == 0:
                    print(f"t={t:6.0f} s  T1={lab.T1:5.1f}  Q1={u1[k]:4.0f}", flush=True)
                if max(lab.T1, lab.T2) > SAFE_T:
                    print("Too hot: stopping", file=sys.stderr)
                    break
        except KeyboardInterrupt:
            print("Stopped by user", file=sys.stderr)
        finally:
            lab.Q1(0)
            lab.Q2(0)
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t", "T1", "T2", "Q1", "Q2"])
        w.writerows(rows)
    print(f"{len(rows)} samples written to {a.out}")


if __name__ == "__main__":
    main()
