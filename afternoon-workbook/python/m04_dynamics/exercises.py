"""M04: Simulating and linearizing dynamical systems.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/m04_dynamics
Unfinished functions show up as skipped tests.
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


def rk4_step(f, t, x, dt):
    """One classical Runge-Kutta 4 step for dx/dt = f(t, x)."""
    raise NotImplementedError


def simulate(f, x0, t):
    """Integrate with fixed-step RK4 on the time grid t (shape (N,)). Returns X of shape (N, n), X[0] = x0."""
    raise NotImplementedError


def convergence_order(f, x0, T, dt):
    """Estimate the order p of RK4: error(dt) / error(dt/2) ~= 2^p.

    Use a reference solution with step dt/16. Compare the final states at time T for steps dt and dt/2,
    and return log2(err_dt / err_dt2). For RK4 this should come out close to 4.
    """
    raise NotImplementedError


def jacobians_fd(f, x0, u0, eps=1e-6):
    """Central-difference Jacobians of f(x, u) at (x0, u0): returns A = df/dx, B = df/du.

    f takes (x, u) with x shape (n,), u shape (m,), and returns shape (n,).
    Column j of A is (f(x0 + eps e_j, u0) - f(x0 - eps e_j, u0)) / (2 eps).
    """
    raise NotImplementedError


def c2d_zoh(A, B, dt):
    """Zero-order-hold discretization: Ad = e^{A dt}, Bd = (int_0^dt e^{A s} ds) B.

    Trick: expm of the block matrix [[A, B], [0, 0]] * dt equals [[Ad, Bd], [0, I]].
    """
    raise NotImplementedError


def multisine(t, freqs, amps, seed=0):
    """Excitation signal sum_k amps[k] sin(2 pi freqs[k] t + phi_k), phases phi_k uniform in [0, 2pi) from seed.

    Random phases keep the peak small for the same power (good for exciting a system without leaving
    the region where a linear model holds).
    """
    raise NotImplementedError
