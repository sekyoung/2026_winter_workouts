"""Simulated TCLab heater: the plant for the whole sprint (given, nothing to write here).

Two states, both in degC:
    TH  heater temperature
    TC  sensor temperature (the only thing a real kit measures)
Input q: heater power in percent, 0..100.

    m Cp dTH/dt = U A (Ta - TH) + eps sigma A (Ta^4 - TH^4) + alpha q     (radiation in kelvin)
         dTC/dt = (TH - TC) / tau_s

Same physics as the `tclab` simulator, written in NumPy so a 30-minute run takes milliseconds.
The radiation term makes it mildly nonlinear: that is what SINDy has to find, and why a
linear model drifts away from the truth at high temperature.
"""
import numpy as np

TA = 23.0  # ambient [degC]
DT = 1.0  # sample time [s], same as the kit
U, A, M, CP, EPS, SIGMA, ALPHA, TAU_S = 10.0, 1.2e-3, 4e-3, 500.0, 0.9, 5.67e-8, 0.01, 20.0
X0 = np.array([TA, TA])  # start at ambient


def f(x, q, ta=TA):
    """True dynamics dx/dt for state x = [TH, TC] and heater input q [%]."""
    th, tc = x
    thk, tak = th + 273.15, ta + 273.15
    dth = (U * A * (ta - th) + EPS * SIGMA * A * (tak**4 - thk**4) + ALPHA * q) / (M * CP)
    return np.array([dth, (th - tc) / TAU_S])


def rk4_step(fun, x, q, dt=DT, **kw):
    """One RK4 step of dx/dt = fun(x, q) with q held constant (zero-order hold, like the kit)."""
    k1 = fun(x, q, **kw)
    k2 = fun(x + dt / 2 * k1, q, **kw)
    k3 = fun(x + dt / 2 * k2, q, **kw)
    k4 = fun(x + dt * k3, q, **kw)
    return x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def simulate(u, x0=X0, fun=f, dt=DT):
    """Open-loop run: returns X with shape (len(u), 2), X[k] the state before input u[k] is applied."""
    X = np.empty((len(u), 2))
    X[0] = x0
    for k in range(len(u) - 1):
        X[k + 1] = rk4_step(fun, X[k], u[k], dt)
    return X


def prbs(n, low=20.0, high=70.0, hold=60, seed=0):
    """Random two-level input: may switch between low and high every `hold` samples (as run_experiment.py)."""
    rng = np.random.default_rng(seed)
    u = np.empty(n)
    level = high
    for k in range(0, n, hold):
        if rng.random() < 0.5:
            level = high if level == low else low
        u[k : k + hold] = level
    return u


def run_loop(controller, sp, x0=X0, noise=0.0, ta=TA, seed=0):
    """Closed loop on the true plant.

    controller(sp_k, x_meas) -> q is called once per sample; its output is clipped to 0..100.
    sp: set-point for TC, one value per sample. ta: ambient, scalar or one value per sample
    (a step in ta is a disturbance the controller never sees). x_meas = x + Gaussian noise.
    Returns (X, Q): states (n, 2) and applied inputs (n,).
    """
    rng = np.random.default_rng(seed)
    n = len(sp)
    ta = np.broadcast_to(ta, n)
    X, Q = np.empty((n, 2)), np.empty(n)
    x = np.asarray(x0, float)
    for k in range(n):
        X[k] = x
        Q[k] = np.clip(controller(sp[k], x + noise * rng.standard_normal(2)), 0.0, 100.0)
        x = rk4_step(f, x, Q[k], ta=ta[k])
    return X, Q


def iae(sp, y):
    """Integral of absolute error (per sample, dt = 1 s): one number to compare controllers."""
    return float(np.sum(np.abs(np.asarray(sp) - np.asarray(y))) * DT)
