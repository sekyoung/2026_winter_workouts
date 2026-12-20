"""Command line: wbsim --system lorenz --method rk4 --dt 0.01 --t-end 1"""
import argparse

from .integrators import make_integrator
from .systems import SYSTEMS


def main(argv=None):
    parser = argparse.ArgumentParser(prog="wbsim", description="Simulate a toy system and print the final state.")
    parser.add_argument("--system", choices=sorted(SYSTEMS), default="pendulum")
    parser.add_argument("--method", choices=["euler", "rk4"], default="rk4")
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--t-end", type=float, default=1.0)
    args = parser.parse_args(argv)

    cls, x0 = SYSTEMS[args.system]
    system, integ = cls(), make_integrator(args.method)
    x, n = list(x0), round(args.t_end / args.dt)
    for k in range(n):
        x = integ.step(system.rhs, k * args.dt, x, args.dt)
    line = " ".join(f"{v:.6f}" for v in x)
    print(line)
    return 0
