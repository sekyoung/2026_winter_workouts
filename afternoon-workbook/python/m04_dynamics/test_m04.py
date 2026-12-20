import numpy as np
from wbtools import todo


def test_rk4_exponential(ex):
    f = lambda t, x: -x
    x1 = todo(ex.rk4_step, f, 0.0, np.array([1.0]), 0.1)
    assert abs(x1[0] - np.exp(-0.1)) < 1e-7


def test_simulate_harmonic(ex):
    f = lambda t, x: np.array([x[1], -x[0]])
    t = np.linspace(0, 2 * np.pi, 2001)
    X = todo(ex.simulate, f, np.array([1.0, 0.0]), t)
    assert X.shape == (2001, 2)
    assert np.allclose(X[-1], [1, 0], atol=1e-8)


def test_order_is_four(ex):
    f = lambda t, x: ex.pendulum(t, x)
    p = todo(ex.convergence_order, f, [1.0, 0.0], 2.0, 0.05)
    assert 3.6 < p < 4.4


def test_jacobians_pendulum(ex):
    g, L, c = 9.81, 1.0, 0.2
    f = lambda x, u: ex.pendulum(0.0, x, u[0], g, L, c)
    A, B = todo(ex.jacobians_fd, f, [0.0, 0.0], [0.0])
    assert np.allclose(A, [[0, 1], [-g / L, -c]], atol=1e-6)
    assert np.allclose(B, [[0], [1]], atol=1e-6)
    A_up, _ = ex.jacobians_fd(f, [np.pi, 0.0], [0.0])
    assert np.isclose(A_up[1, 0], g / L, atol=1e-5)  # upright is unstable


def test_c2d(ex):
    A = np.array([[0.0, 1.0], [-2.0, -0.3]])
    B = np.array([[0.0], [1.0]])
    dt = 0.05
    Ad, Bd = todo(ex.c2d_zoh, A, B, dt)
    from scipy.linalg import expm
    assert np.allclose(Ad, expm(A * dt))
    # Bd = A^{-1}(Ad - I) B when A is invertible
    assert np.allclose(Bd, np.linalg.solve(A, (Ad - np.eye(2)) @ B))


def test_multisine(ex):
    t = np.linspace(0, 10, 10001)
    u = todo(ex.multisine, t, [0.5, 1.3], [1.0, 0.5])
    assert u.shape == t.shape
    assert np.isclose(np.mean(u**2), (1 + 0.25) / 2, rtol=0.05)
