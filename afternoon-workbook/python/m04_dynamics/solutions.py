"""M04: Simulating and linearizing dynamical systems (reference solutions).

This is the bridge from linear algebra to the F-16: you generate data from a nonlinear model,
linearize it at an operating point, and discretize it, which is what every later module needs.
"""
import numpy as np
from scipy.linalg import expm

GIVEN = ["pendulum", "lorenz"]


def pendulum(t, x, u=0.0, g=9.81, L=1.0, c=0.2):
    """GIVEN. Damped pendulum with torque input. x = [theta, omega]; theta = 0 hangs down."""
    th, om = x
    return np.array([om, -(g / L) * np.sin(th) - c * om + u])


def lorenz(t, x, sigma=10.0, rho=28.0, beta=8.0 / 3.0):
    """GIVEN. Lorenz system."""
    return np.array([sigma * (x[1] - x[0]), x[0] * (rho - x[2]) - x[1], x[0] * x[1] - beta * x[2]])


# ---------- Day 7: integrators ----------

def rk4_step(f, t, x, dt):
    """One classical Runge-Kutta 4 step for dx/dt = f(t, x)."""
    k1 = f(t, x)
    k2 = f(t + dt / 2, x + dt / 2 * k1)
    k3 = f(t + dt / 2, x + dt / 2 * k2)
    k4 = f(t + dt, x + dt * k3)
    return x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def simulate(f, x0, t):
    """Integrate with fixed-step RK4 on the time grid t (shape (N,)). Returns X of shape (N, n), X[0] = x0."""
    X = np.zeros((len(t), len(x0)))
    X[0] = x0
    for k in range(len(t) - 1):
        X[k + 1] = rk4_step(f, t[k], X[k], t[k + 1] - t[k])
    return X


def convergence_order(f, x0, T, dt):
    """Estimate the order p of RK4: error(dt) / error(dt/2) ~= 2^p.

    Use a reference solution with step dt/16. Compare the final states at time T for steps dt and dt/2,
    and return log2(err_dt / err_dt2). For RK4 this should come out close to 4.
    """
    def final(h):
        n = int(round(T / h))
        return simulate(f, np.asarray(x0, float), np.linspace(0, T, n + 1))[-1]

    ref = final(dt / 16)
    e1 = np.linalg.norm(final(dt) - ref)
    e2 = np.linalg.norm(final(dt / 2) - ref)
    return float(np.log2(e1 / e2))


# ---------- Day 8: linearize and discretize ----------

def jacobians_fd(f, x0, u0, eps=1e-6):
    """Central-difference Jacobians of f(x, u) at (x0, u0): returns A = df/dx, B = df/du.

    f takes (x, u) with x shape (n,), u shape (m,), and returns shape (n,).
    Column j of A is (f(x0 + eps e_j, u0) - f(x0 - eps e_j, u0)) / (2 eps).
    """
    x0, u0 = np.asarray(x0, float), np.asarray(u0, float)
    n, m = len(x0), len(u0)
    A = np.zeros((n, n))
    B = np.zeros((n, m))
    for j in range(n):
        d = np.zeros(n)
        d[j] = eps
        A[:, j] = (f(x0 + d, u0) - f(x0 - d, u0)) / (2 * eps)
    for j in range(m):
        d = np.zeros(m)
        d[j] = eps
        B[:, j] = (f(x0, u0 + d) - f(x0, u0 - d)) / (2 * eps)
    return A, B


def c2d_zoh(A, B, dt):
    """Zero-order-hold discretization: Ad = e^{A dt}, Bd = (int_0^dt e^{A s} ds) B.

    Trick: expm of the block matrix [[A, B], [0, 0]] * dt equals [[Ad, Bd], [0, I]].
    """
    A, B = np.atleast_2d(A).astype(float), np.atleast_2d(B).astype(float)
    n, m = B.shape
    M = np.zeros((n + m, n + m))
    M[:n, :n] = A
    M[:n, n:] = B
    E = expm(M * dt)
    return E[:n, :n], E[:n, n:]


def multisine(t, freqs, amps, seed=0):
    """Excitation signal sum_k amps[k] sin(2 pi freqs[k] t + phi_k), phases phi_k uniform in [0, 2pi) from seed.

    Random phases keep the peak small for the same power (good for exciting a system without leaving
    the region where a linear model holds).
    """
    rng = np.random.default_rng(seed)
    phases = rng.uniform(0, 2 * np.pi, len(freqs))
    t = np.asarray(t, float)
    return sum(a * np.sin(2 * np.pi * fr * t + p) for fr, a, p in zip(freqs, amps, phases))
