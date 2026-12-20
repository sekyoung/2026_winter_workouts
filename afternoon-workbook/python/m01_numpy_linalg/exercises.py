"""M01: NumPy as a linear-algebra language.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/m01_numpy_linalg
Unfinished functions show up as skipped tests.
"""
import numpy as np

GIVEN = []


def outer_sum(x, y):
    """Return M with M[i, j] = x[i] + y[j], using broadcasting (no Python loops).

    x: shape (m,), y: shape (n,). Returns shape (m, n).
    """
    raise NotImplementedError


def pairwise_distances(P):
    """Euclidean distance matrix of points P (shape (N, d)) without loops.

    D[i, j] = ||P[i] - P[j]||. Hint: ||a-b||^2 = a.a + b.b - 2 a.b, or broadcast P[:,None,:]-P[None,:,:].
    Clip tiny negatives to 0 before the square root.
    """
    raise NotImplementedError


def rotation(theta):
    """2x2 rotation matrix by angle theta (radians, counter-clockwise)."""
    raise NotImplementedError


def is_orthogonal(Q, tol=1e-10):
    """True if the square matrix Q satisfies Q^T Q = I within tol (max abs entry)."""
    raise NotImplementedError


def rref(A, tol=1e-12):
    """Reduced row echelon form with partial pivoting.

    Returns (R, pivots) where R is the RREF of A (float array) and pivots is a list of
    pivot column indices. Entries with |value| < tol count as zero.
    rank(A) == len(pivots); this is Lay ch. 1.2 in code.
    """
    raise NotImplementedError


def null_space_basis(A, tol=1e-12):
    """Basis of Nul A from the RREF (Lay ch. 4.2): one column per free variable.

    Returns an array of shape (n, n - rank). Do not use SVD here; read it off rref().
    """
    raise NotImplementedError


def lu_partial_pivot(A):
    """LU with partial pivoting: returns (P, L, U) with P @ A = L @ U.

    L is unit lower triangular, U upper triangular, P a permutation matrix (Lay ch. 2.5).
    """
    raise NotImplementedError


def forward_sub(L, b):
    """Solve L y = b for lower-triangular L by forward substitution."""
    raise NotImplementedError


def back_sub(U, y):
    """Solve U x = y for upper-triangular U by back substitution."""
    raise NotImplementedError


def solve_lu(A, b):
    """Solve A x = b using your lu_partial_pivot, forward_sub and back_sub."""
    raise NotImplementedError


def modified_gram_schmidt(A):
    """Thin QR by modified Gram-Schmidt (Lay ch. 6.4): returns Q (m x n), R (n x n), A = Q R.

    Assumes A has full column rank. 'Modified' means: orthogonalize the *remaining*
    columns against q_k right after q_k is formed. It is far more stable than the textbook version.
    """
    raise NotImplementedError


def power_iteration(A, iters=500, seed=0):
    """Dominant eigenpair of A by power iteration (Lay ch. 5.8).

    Returns (lam, v) with ||v|| = 1 and lam the Rayleigh quotient v^T A v.
    """
    raise NotImplementedError
