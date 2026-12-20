"""M06: SINDy from scratch, then with PySINDy (reference solutions).

Sparse identification of nonlinear dynamics: dX/dt ~= Theta(X) Xi with Xi sparse,
found by sequentially thresholded least squares (STLSQ). Brunton & Kutz ch. 7.3 (2nd ed.).
"""
from itertools import combinations_with_replacement

import numpy as np

GIVEN = []


# ---------- Day 11: library and derivatives ----------

def poly_library(X, degree, names=None):
    """Polynomial candidate library Theta(X) up to `degree`, including the constant term.

    X: (N, n). Columns in this order: 1, then all degree-1 monomials, then degree 2, ...,
    with monomials of each degree in itertools.combinations_with_replacement order.
    Returns (Theta, labels), e.g. labels ['1', 'x', 'y', 'x^2', 'x y', 'y^2'] for names ['x', 'y'].
    """
    X = np.asarray(X, float)
    N, n = X.shape
    names = names or [f"x{i}" for i in range(n)]
    cols, labels = [np.ones(N)], ["1"]
    for d in range(1, degree + 1):
        for combo in combinations_with_replacement(range(n), d):
            cols.append(np.prod(X[:, combo], axis=1))
            parts = []
            for i in sorted(set(combo)):
                c = combo.count(i)
                parts.append(names[i] if c == 1 else f"{names[i]}^{c}")
            labels.append(" ".join(parts))
    return np.column_stack(cols), labels


def central_diff(X, dt):
    """Time derivative of X (N, n) by 2nd-order central differences; one-sided 2nd-order at both ends."""
    X = np.asarray(X, float)
    D = np.empty_like(X)
    D[1:-1] = (X[2:] - X[:-2]) / (2 * dt)
    D[0] = (-3 * X[0] + 4 * X[1] - X[2]) / (2 * dt)
    D[-1] = (3 * X[-1] - 4 * X[-2] + X[-3]) / (2 * dt)
    return D


# ---------- Day 12: sparse regression ----------

def stlsq(Theta, dX, threshold, max_iter=10):
    """Sequentially thresholded least squares.

    Xi = lstsq(Theta, dX). Repeat max_iter times: zero every |Xi| < threshold, then
    refit each column of dX by least squares on its remaining (nonzero) library terms only.
    Returns Xi of shape (n_features, n_states).
    """
    Xi = np.linalg.lstsq(Theta, dX, rcond=None)[0]
    for _ in range(max_iter):
        small = np.abs(Xi) < threshold
        Xi[small] = 0.0
        for j in range(dX.shape[1]):
            big = ~small[:, j]
            if big.any():
                Xi[big, j] = np.linalg.lstsq(Theta[:, big], dX[:, j], rcond=None)[0]
    return Xi


def sindy_fit(X, dt, degree=2, threshold=0.1, names=None):
    """Full pipeline: derivatives by central_diff, library by poly_library, coefficients by stlsq.

    Returns (Xi, labels).
    """
    dX = central_diff(X, dt)
    Theta, labels = poly_library(X, degree, names)
    return stlsq(Theta, dX, threshold), labels


def equations(Xi, labels, names, precision=3):
    """Pretty-print: one string per state, e.g. "x' = -10 x + 10 y". Skip zero terms; '0' if none."""
    out = []
    for j, nm in enumerate(names):
        terms = []
        for i, lab in enumerate(labels):
            if Xi[i, j] != 0:
                coef = f"{Xi[i, j]:.{precision}g}"
                terms.append(coef if lab == "1" else f"{coef} {lab}")
        out.append(f"{nm}' = " + (" + ".join(terms) if terms else "0"))
    return out
