"""M02: Least squares, conditioning, and your first system identification (reference solutions).

Lay ch. 6.5-6.6 in code. SINDy, DMD and ARX models are all least-squares problems underneath.
"""
import numpy as np

GIVEN = ["simulate_arx"]


# ---------- Day 3: three ways to solve least squares ----------

def lstsq_normal(A, b):
    """Least-squares solution via the normal equations A^T A x = A^T b (Lay 6.5).

    Use np.linalg.solve on the normal equations. Fast, but squares the condition number.
    """
    A = np.asarray(A, dtype=float)
    return np.linalg.solve(A.T @ A, A.T @ b)


def lstsq_qr(A, b):
    """Least-squares solution via thin QR: R x = Q^T b (Lay 6.5, Theorem 15).

    Use np.linalg.qr (mode='reduced') and scipy-free back substitution (np.linalg.solve on R is fine).
    """
    Q, R = np.linalg.qr(np.asarray(A, dtype=float), mode="reduced")
    return np.linalg.solve(R, Q.T @ b)


def lstsq_svd(A, b, rcond=1e-12):
    """Minimum-norm least-squares solution via the SVD: x = V S^+ U^T b.

    Singular values below rcond * s_max are treated as zero, so this also works for
    rank-deficient A (normal equations and QR would fail there).
    """
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    keep = s > rcond * s[0]
    return Vt[keep].T @ ((U[:, keep].T @ b) / s[keep])


def residual_is_orthogonal(A, b, x, tol=1e-8):
    """True if the residual b - A x is orthogonal to Col A (the geometric meaning of least squares).

    Check max |A^T (b - A x)| <= tol * ||A|| * ||b||.
    """
    A = np.asarray(A, dtype=float)
    r = b - A @ x
    return bool(np.max(np.abs(A.T @ r)) <= tol * np.linalg.norm(A) * np.linalg.norm(b))


def vandermonde(t, deg):
    """Design matrix for a degree-`deg` polynomial: columns 1, t, t^2, ..., t^deg."""
    t = np.asarray(t, dtype=float)
    return t[:, None] ** np.arange(deg + 1)[None, :]


def fit_poly(t, y, deg):
    """Coefficients c (lowest power first) of the least-squares polynomial fit. Use lstsq_qr."""
    return lstsq_qr(vandermonde(t, deg), y)


def condition_number(A):
    """2-norm condition number s_max / s_min from the singular values (inf if s_min == 0)."""
    s = np.linalg.svd(np.asarray(A, dtype=float), compute_uv=False)
    return float(np.inf) if s[-1] == 0 else float(s[0] / s[-1])


def ridge(A, b, lam):
    """Ridge (Tikhonov) solution argmin ||Ax-b||^2 + lam ||x||^2.

    Solve it as an ordinary least-squares problem on the stacked system [A; sqrt(lam) I] x = [b; 0]
    with lstsq_qr. This avoids forming A^T A.
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[1]
    A_aug = np.vstack([A, np.sqrt(lam) * np.eye(n)])
    b_aug = np.concatenate([b, np.zeros(n)])
    return lstsq_qr(A_aug, b_aug)


# ---------- Day 4: least squares as system identification ----------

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
    u, y = np.asarray(u, float), np.asarray(y, float)
    n0 = max(na, nb)
    N = len(y)
    cols = [y[n0 - i - 1: N - i - 1] for i in range(na)]
    cols += [u[n0 - j - 1: N - j - 1] for j in range(nb)]
    return np.column_stack(cols), y[n0:]


def fit_arx(u, y, na, nb):
    """Estimate ARX parameters theta = [a_1..a_na, b_1..b_nb] by least squares."""
    Phi, target = arx_regressors(u, y, na, nb)
    return lstsq_qr(Phi, target)


def rls_update(theta, P, phi, y, forgetting=1.0):
    """One recursive-least-squares step (the Woodbury identity in action).

        k     = P phi / (forgetting + phi^T P phi)
        theta = theta + k (y - phi^T theta)
        P     = (P - k phi^T P) / forgetting

    Returns (theta_new, P_new). With forgetting = 1 and P0 = big * I, RLS converges to batch least squares.
    """
    phi = np.asarray(phi, float)
    Pphi = P @ phi
    k = Pphi / (forgetting + phi @ Pphi)
    theta = theta + k * (y - phi @ theta)
    P = (P - np.outer(k, Pphi)) / forgetting
    return theta, P
