"""M06: SINDy from scratch, then with PySINDy.

YOUR WORK GOES HERE. Fill in each function, then run:
    pytest python/m06_sindy
Unfinished functions show up as skipped tests.
"""
from itertools import combinations_with_replacement
import numpy as np

GIVEN = []


def poly_library(X, degree, names=None):
    """Polynomial candidate library Theta(X) up to `degree`, including the constant term.

    X: (N, n). Columns in this order: 1, then all degree-1 monomials, then degree 2, ...,
    with monomials of each degree in itertools.combinations_with_replacement order.
    Returns (Theta, labels), e.g. labels ['1', 'x', 'y', 'x^2', 'x y', 'y^2'] for names ['x', 'y'].
    """
    raise NotImplementedError


def central_diff(X, dt):
    """Time derivative of X (N, n) by 2nd-order central differences; one-sided 2nd-order at both ends."""
    raise NotImplementedError


def stlsq(Theta, dX, threshold, max_iter=10):
    """Sequentially thresholded least squares.

    Xi = lstsq(Theta, dX). Repeat max_iter times: zero every |Xi| < threshold, then
    refit each column of dX by least squares on its remaining (nonzero) library terms only.
    Returns Xi of shape (n_features, n_states).
    """
    raise NotImplementedError


def sindy_fit(X, dt, degree=2, threshold=0.1, names=None):
    """Full pipeline: derivatives by central_diff, library by poly_library, coefficients by stlsq.

    Returns (Xi, labels).
    """
    raise NotImplementedError


def equations(Xi, labels, names, precision=3):
    """Pretty-print: one string per state, e.g. "x' = -10 x + 10 y". Skip zero terms; '0' if none."""
    raise NotImplementedError
