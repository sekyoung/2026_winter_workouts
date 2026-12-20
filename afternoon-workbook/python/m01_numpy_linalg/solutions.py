"""M01: NumPy as a linear-algebra language (reference solutions).

Every function here mirrors a hand computation from Lay ch. 1-6.
Try exercises.py first; read this only after your tests pass or you are stuck for 20+ minutes.
"""
import numpy as np

GIVEN = []


# ---------- Day 1: arrays, broadcasting, row reduction ----------

def outer_sum(x, y):
    """Return M with M[i, j] = x[i] + y[j], using broadcasting (no Python loops).

    x: shape (m,), y: shape (n,). Returns shape (m, n).
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    return x[:, None] + y[None, :]


def pairwise_distances(P):
    """Euclidean distance matrix of points P (shape (N, d)) without loops.

    D[i, j] = ||P[i] - P[j]||. Hint: ||a-b||^2 = a.a + b.b - 2 a.b, or broadcast P[:,None,:]-P[None,:,:].
    Clip tiny negatives to 0 before the square root.
    """
    P = np.asarray(P, dtype=float)
    sq = np.sum(P**2, axis=1)
    D2 = sq[:, None] + sq[None, :] - 2.0 * P @ P.T
    return np.sqrt(np.clip(D2, 0.0, None))


def rotation(theta):
    """2x2 rotation matrix by angle theta (radians, counter-clockwise)."""
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])


def is_orthogonal(Q, tol=1e-10):
    """True if the square matrix Q satisfies Q^T Q = I within tol (max abs entry)."""
    Q = np.asarray(Q, dtype=float)
    if Q.ndim != 2 or Q.shape[0] != Q.shape[1]:
        return False
    return bool(np.max(np.abs(Q.T @ Q - np.eye(Q.shape[0]))) <= tol)


def rref(A, tol=1e-12):
    """Reduced row echelon form with partial pivoting.

    Returns (R, pivots) where R is the RREF of A (float array) and pivots is a list of
    pivot column indices. Entries with |value| < tol count as zero.
    rank(A) == len(pivots); this is Lay ch. 1.2 in code.
    """
    R = np.array(A, dtype=float)
    m, n = R.shape
    pivots = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        p = row + int(np.argmax(np.abs(R[row:, col])))
        if abs(R[p, col]) < tol:
            R[row:, col] = 0.0
            continue
        R[[row, p]] = R[[p, row]]
        R[row] /= R[row, col]
        others = [i for i in range(m) if i != row]
        R[others] -= np.outer(R[others, col], R[row])
        pivots.append(col)
        row += 1
    R[np.abs(R) < tol] = 0.0
    return R, pivots


def null_space_basis(A, tol=1e-12):
    """Basis of Nul A from the RREF (Lay ch. 4.2): one column per free variable.

    Returns an array of shape (n, n - rank). Do not use SVD here; read it off rref().
    """
    R, piv = rref(A, tol)
    n = R.shape[1]
    free = [j for j in range(n) if j not in piv]
    N = np.zeros((n, len(free)))
    for k, f in enumerate(free):
        N[f, k] = 1.0
        for i, p in enumerate(piv):
            N[p, k] = -R[i, f]
    return N


# ---------- Day 2: factorizations and iteration ----------

def lu_partial_pivot(A):
    """LU with partial pivoting: returns (P, L, U) with P @ A = L @ U.

    L is unit lower triangular, U upper triangular, P a permutation matrix (Lay ch. 2.5).
    """
    U = np.array(A, dtype=float)
    n = U.shape[0]
    L = np.eye(n)
    perm = np.arange(n)
    for k in range(n - 1):
        p = k + int(np.argmax(np.abs(U[k:, k])))
        if p != k:
            U[[k, p]] = U[[p, k]]
            perm[[k, p]] = perm[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]
        if U[k, k] == 0:
            continue
        L[k + 1:, k] = U[k + 1:, k] / U[k, k]
        U[k + 1:] -= np.outer(L[k + 1:, k], U[k])
    P = np.eye(n)[perm]
    return P, L, np.triu(U)


def forward_sub(L, b):
    """Solve L y = b for lower-triangular L by forward substitution."""
    L = np.asarray(L, dtype=float)
    y = np.zeros_like(np.asarray(b, dtype=float))
    for i in range(L.shape[0]):
        y[i] = (b[i] - L[i, :i] @ y[:i]) / L[i, i]
    return y


def back_sub(U, y):
    """Solve U x = y for upper-triangular U by back substitution."""
    U = np.asarray(U, dtype=float)
    n = U.shape[0]
    x = np.zeros_like(np.asarray(y, dtype=float))
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x


def solve_lu(A, b):
    """Solve A x = b using your lu_partial_pivot, forward_sub and back_sub."""
    P, L, U = lu_partial_pivot(A)
    return back_sub(U, forward_sub(L, P @ np.asarray(b, dtype=float)))


def modified_gram_schmidt(A):
    """Thin QR by modified Gram-Schmidt (Lay ch. 6.4): returns Q (m x n), R (n x n), A = Q R.

    Assumes A has full column rank. 'Modified' means: orthogonalize the *remaining*
    columns against q_k right after q_k is formed. It is far more stable than the textbook version.
    """
    V = np.array(A, dtype=float)
    m, n = V.shape
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    for k in range(n):
        R[k, k] = np.linalg.norm(V[:, k])
        Q[:, k] = V[:, k] / R[k, k]
        R[k, k + 1:] = Q[:, k] @ V[:, k + 1:]
        V[:, k + 1:] -= np.outer(Q[:, k], R[k, k + 1:])
    return Q, R


def power_iteration(A, iters=500, seed=0):
    """Dominant eigenpair of A by power iteration (Lay ch. 5.8).

    Returns (lam, v) with ||v|| = 1 and lam the Rayleigh quotient v^T A v.
    """
    rng = np.random.default_rng(seed)
    v = rng.standard_normal(A.shape[0])
    v /= np.linalg.norm(v)
    for _ in range(iters):
        w = A @ v
        v = w / np.linalg.norm(w)
    return float(v @ A @ v), v
