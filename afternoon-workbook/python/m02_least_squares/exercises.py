"""M02: Least squares, conditioning, and your first system identification.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/m02_least_squares
Unfinished functions show up as skipped tests.
"""
import numpy as np

GIVEN = ["simulate_arx"]


def lstsq_normal(A, b):
    """Least-squares solution via the normal equations A^T A x = A^T b (Lay 6.5).

    Use np.linalg.solve on the normal equations. Fast, but squares the condition number.
    """
    raise NotImplementedError


def lstsq_qr(A, b):
    """Least-squares solution via thin QR: R x = Q^T b (Lay 6.5, Theorem 15).

    Use np.linalg.qr (mode='reduced') and scipy-free back substitution (np.linalg.solve on R is fine).
    """
    raise NotImplementedError


def lstsq_svd(A, b, rcond=1e-12):
    """Minimum-norm least-squares solution via the SVD: x = V S^+ U^T b.

    Singular values below rcond * s_max are treated as zero, so this also works for
    rank-deficient A (normal equations and QR would fail there).
    """
    raise NotImplementedError


def residual_is_orthogonal(A, b, x, tol=1e-8):
    """True if the residual b - A x is orthogonal to Col A (the geometric meaning of least squares).

    Check max |A^T (b - A x)| <= tol * ||A|| * ||b||.
    """
    raise NotImplementedError


def vandermonde(t, deg):
    """Design matrix for a degree-`deg` polynomial: columns 1, t, t^2, ..., t^deg."""
    raise NotImplementedError


def fit_poly(t, y, deg):
    """Coefficients c (lowest power first) of the least-squares polynomial fit. Use lstsq_qr."""
    raise NotImplementedError


def condition_number(A):
    """2-norm condition number s_max / s_min from the singular values (inf if s_min == 0)."""
    raise NotImplementedError


def ridge(A, b, lam):
    """Ridge (Tikhonov) solution argmin ||Ax-b||^2 + lam ||x||^2.

    Solve it as an ordinary least-squares problem on the stacked system [A; sqrt(lam) I] x = [b; 0]
    with lstsq_qr. This avoids forming A^T A.
    """
    raise NotImplementedError


def simulate_arx(a, b, u, noise_std=0.0, seed=0):
    """GIVEN. Simulate y[k] = sum_i a[i] y[k-1-i] + sum_j b[j] u[k-1-j] + e[k]."""
    rng = np.random.default_rng(seed)
    a, b = np.asarray(a, float), np.asarray(b, float)
    y = np.zeros(len(u))
    for k in range(len(u)):
        acc = 0.0
        for i in range(len(a)):
            if k - 1 - i >= 0:
                acc += a[i] * y[k - 1 - i]
        for j in range(len(b)):
            if k - 1 - j >= 0:
                acc += b[j] * u[k - 1 - j]
        y[k] = acc + noise_std * rng.standard_normal()
    return y


def arx_regressors(u, y, na, nb):
    """Build (Phi, target) for an ARX(na, nb) model.

    Row for time k (k from n0 = max(na, nb) to N-1) is
        [y[k-1], ..., y[k-na], u[k-1], ..., u[k-nb]]
    and target[k - n0] = y[k]. Returns Phi of shape (N - n0, na + nb).
    """
    raise NotImplementedError


def fit_arx(u, y, na, nb):
    """Estimate ARX parameters theta = [a_1..a_na, b_1..b_nb] by least squares."""
    raise NotImplementedError


def rls_update(theta, P, phi, y, forgetting=1.0):
    """One recursive-least-squares step (the Woodbury identity in action).

        k     = P phi / (forgetting + phi^T P phi)
        theta = theta + k (y - phi^T theta)
        P     = (P - k phi^T P) / forgetting

    Returns (theta_new, P_new). With forgetting = 1 and P0 = big * I, RLS converges to batch least squares.
    """
    raise NotImplementedError
