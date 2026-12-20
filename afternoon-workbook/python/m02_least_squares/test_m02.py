import numpy as np
from wbtools import todo

rng = np.random.default_rng(2)
A = rng.standard_normal((30, 4))
b = rng.standard_normal(30)
x_ref = np.linalg.lstsq(A, b, rcond=None)[0]


def test_normal(ex):
    assert np.allclose(todo(ex.lstsq_normal, A, b), x_ref)


def test_qr(ex):
    assert np.allclose(todo(ex.lstsq_qr, A, b), x_ref)


def test_svd_full_and_deficient(ex):
    assert np.allclose(todo(ex.lstsq_svd, A, b), x_ref)
    Ad = np.column_stack([A, A[:, 0] + A[:, 1]])  # rank 4, 5 columns
    x = ex.lstsq_svd(Ad, b)
    assert np.allclose(x, np.linalg.pinv(Ad) @ b)


def test_residual_orthogonal(ex):
    assert todo(ex.residual_is_orthogonal, A, b, x_ref)
    assert not ex.residual_is_orthogonal(A, b, x_ref + 0.1)


def test_poly_fit(ex):
    t = np.linspace(-1, 1, 50)
    y = 1 - 2 * t + 0.5 * t**3
    c = todo(ex.fit_poly, t, y, 3)
    assert np.allclose(c, [1, -2, 0, 0.5])
    assert todo(ex.vandermonde, t, 3).shape == (50, 4)


def test_condition_squares(ex):
    V = todo(ex.vandermonde, np.linspace(0, 1, 40), 8)
    k = todo(ex.condition_number, V)
    assert np.isclose(k, np.linalg.cond(V), rtol=1e-6)
    assert np.isclose(ex.condition_number(V.T @ V), k**2, rtol=1e-2)


def test_ridge(ex):
    lam = 0.7
    x = todo(ex.ridge, A, b, lam)
    assert np.allclose(x, np.linalg.solve(A.T @ A + lam * np.eye(4), A.T @ b))


def test_arx_regressors_shape(ex):
    u = np.arange(10.0)
    y = np.arange(10.0) * 2
    Phi, tgt = todo(ex.arx_regressors, u, y, 2, 3)
    assert Phi.shape == (7, 5)
    assert np.allclose(Phi[0], [y[2], y[1], u[2], u[1], u[0]])
    assert tgt[0] == y[3]


def test_fit_arx_recovers(ex):
    a, bb = [1.5, -0.7], [0.5, 0.25]
    u = rng.standard_normal(2000)
    y = ex.simulate_arx(a, bb, u, noise_std=0.01)
    theta = todo(ex.fit_arx, u, y, 2, 2)
    assert np.allclose(theta, a + bb, atol=0.01)


def test_rls_matches_batch(ex):
    Phi = rng.standard_normal((200, 3))
    y = Phi @ [1.0, -2.0, 0.5] + 0.01 * rng.standard_normal(200)
    theta, P = np.zeros(3), 1e6 * np.eye(3)
    for k in range(200):
        theta, P = todo(ex.rls_update, theta, P, Phi[k], y[k])
    assert np.allclose(theta, np.linalg.lstsq(Phi, y, rcond=None)[0], atol=1e-4)
