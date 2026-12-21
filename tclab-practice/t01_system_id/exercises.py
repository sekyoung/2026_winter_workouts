"""T01: System identification on the TCLab (least squares, FOPDT, energy balance, SINDy).

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest t01_system_id
Unfinished functions show up as skipped tests.
"""
import csv
import numpy as np

GIVEN = ["load_csv"]


def load_csv(path):
    """Load a run saved by run_experiment.py. Returns a dict of numpy arrays: t, T1, T2, Q1, Q2."""
    with open(path) as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}


def fopdt_step(t, K, tau, theta, du=1.0, y0=0.0):
    """Step response of a first-order-plus-dead-time (FOPDT) model.

    A step of size du is applied at t = 0. The output is
        y(t) = y0                                    for t < theta
        y(t) = y0 + K du (1 - exp(-(t - theta)/tau))  for t >= theta
    K is the gain [degC per % heater], tau the time constant [s], theta the dead time [s].
    """
    raise NotImplementedError


def arx1_regressors(y, u, delay):
    """Regression matrix for the first-order ARX model  y[k+1] = a y[k] + b u[k-delay] + c.

    Returns (Phi, target): Phi has columns [y[k], u[k-delay], 1] for every k where all terms
    exist (k from delay to len(y)-2), target is the matching y[k+1].
    """
    raise NotImplementedError


def fit_arx1(y, u, delay=0):
    """Least-squares fit of y[k+1] = a y[k] + b u[k-delay] + c. Returns (a, b, c).

    Use arx1_regressors and np.linalg.lstsq (M02).
    """
    raise NotImplementedError


def simulate_arx1(a, b, c, u, y0, delay=0):
    """Free-run simulation of the ARX model from y[0] = y0 using only the input u (no measured y).

    u[k-delay] for k < delay is taken as u[0]. Returns an array with the same length as u.
    """
    raise NotImplementedError


def arx1_to_fopdt(a, b, dt, delay):
    """Convert ARX coefficients to FOPDT parameters (K, tau, theta).

    ZOH discretization of tau dy/dt = -y + K u gives a = exp(-dt/tau), b = K (1 - a)  (M04).
    Dead time theta = delay * dt.
    """
    raise NotImplementedError


def nrmse_fit(y, yhat):
    """Fit in percent, as in MATLAB's compare: 100 (1 - ||y - yhat|| / ||y - mean(y)||). 100 is perfect."""
    raise NotImplementedError


def fit_fopdt(y, u, dt=1.0, max_delay=60):
    """Identify an FOPDT model by scanning the dead time.

    For each delay 0..max_delay: fit_arx1, simulate_arx1 from y[0], score with nrmse_fit.
    Keep the delay with the best simulation fit (not the best one-step residual: one-step
    prediction always looks good on slow thermal data). Skip fits with a outside (0, 1).
    Returns a dict with keys K, tau, theta, delay, a, b, c, fit.
    """
    raise NotImplementedError


def central_diff(x, dt):
    """Derivative estimate: central differences inside, one-sided at both ends (np.gradient does this)."""
    raise NotImplementedError


def fit_energy_balance(T, Q, dt, Ta=None):
    """Fit the one-state energy balance  dT/dt = p1 (Ta - T) + p2 Q  by least squares.

    Physics: m cp dT/dt = U A (Ta - T) + alpha Q, so p1 = U A / (m cp) and p2 = alpha / (m cp).
    Ta (ambient) defaults to T[0] (the kit starts at room temperature).
    Estimate dT/dt with central_diff, build the 2-column regression and solve.
    Returns (p1, p2). Equivalent FOPDT: tau = 1/p1, K = p2/p1.
    """
    raise NotImplementedError


def simulate_energy_balance(p1, p2, Q, dt, T0, Ta=None):
    """Integrate dT/dt = p1 (Ta - T) + p2 Q with RK4 (M04), Q held constant over each step (ZOH)."""
    raise NotImplementedError


def moving_average(x, n):
    """Centred moving average of odd width n with edge padding; same length as x. Smooths sensor noise
    (TCLab sensors are quantized to about 0.3 degC) before differentiating for SINDy."""
    raise NotImplementedError
