"""M05: Dynamic mode decomposition from scratch (reference solutions).

DMD fits the best linear map X2 ~= A X1 between snapshot matrices using a truncated SVD.
It is the linear-algebra core of Koopman methods (PyKoopman) that the flagship uses.
Brunton & Kutz ch. 7.2 (2nd ed.).
"""
import numpy as np

GIVEN = []


# ---------- Day 9: exact DMD ----------

def snapshot_pairs(X):
    """Split a trajectory X (shape (n, N), columns are states in time order) into X1 = X[:, :-1], X2 = X[:, 1:]."""
    X = np.asarray(X, float)
    return X[:, :-1], X[:, 1:]


def dmd(X, r):
    """Exact DMD with rank-r truncation.

    1. X1, X2 = snapshot_pairs(X)
    2. X1 ~= U_r S_r V_r^T  (truncated SVD)
    3. Atilde = U_r^T X2 V_r S_r^{-1}   (r x r)
    4. eigen-decompose Atilde W = W Lambda
    5. modes Phi = X2 V_r S_r^{-1} W
    Returns (eigs, Phi, Atilde). eigs are discrete-time eigenvalues.
    """
    X1, X2 = snapshot_pairs(X)
    U, s, Vt = np.linalg.svd(X1, full_matrices=False)
    U, s, V = U[:, :r], s[:r], Vt[:r].T
    Atilde = U.T @ X2 @ V / s
    eigs, W = np.linalg.eig(Atilde)
    Phi = X2 @ V / s @ W
    return eigs, Phi, Atilde


def continuous_eigs(eigs, dt):
    """Map discrete-time eigenvalues to continuous time: omega = log(lambda) / dt."""
    return np.log(np.asarray(eigs, complex)) / dt


def dmd_reconstruct(eigs, Phi, x0, N):
    """Predict N snapshots x_k = Phi diag(eigs)^k b with amplitudes b = lstsq(Phi, x0).

    Return the real part, shape (n, N).
    """
    b = np.linalg.lstsq(Phi, np.asarray(x0, complex), rcond=None)[0]
    k = np.arange(N)
    return np.real(Phi @ (b[:, None] * eigs[:, None] ** k[None, :]))


# ---------- Day 10: delays and control ----------

def delay_embed(x, q):
    """Hankel matrix of a scalar signal x with q delays: shape (q, len(x) - q + 1), H[i, j] = x[i + j].

    Time-delay coordinates let DMD (and later SINDy/Koopman) work from a single measured signal.
    """
    x = np.asarray(x, float)
    N = len(x) - q + 1
    return np.array([x[i: i + N] for i in range(q)])


def dmdc(X, U):
    """DMD with control, full-state version: X2 ~= A X1 + B U1, solved as [A B] = X2 pinv([X1; U1]).

    X: (n, N) states, U: (m, N) inputs (only the first N-1 input columns are used).
    Returns (A, B).
    """
    X1, X2 = snapshot_pairs(X)
    U1 = np.atleast_2d(np.asarray(U, float))[:, :-1]
    Omega = np.vstack([X1, U1])
    G = X2 @ np.linalg.pinv(Omega)
    n = X.shape[0]
    return G[:, :n], G[:, n:]
