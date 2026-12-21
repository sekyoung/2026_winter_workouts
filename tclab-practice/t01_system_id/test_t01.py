import numpy as np
from wbtools import todo

dt = 1.0
K0, tau0, d0 = 0.6, 150.0, 12
a0 = np.exp(-dt / tau0)
b0 = K0 * (1 - a0)
rng = np.random.default_rng(1)
n = 1500
u = np.zeros(n)
u[30:] = 50.0
u[700:] = 20.0
y_true = np.empty(n)
y_true[0] = 0.0
for k in range(n - 1):
    uk = u[k - d0] if k >= d0 else u[0]
    y_true[k + 1] = a0 * y_true[k] + b0 * uk


def test_fopdt_step(ex):
    t = np.array([0.0, 5.0, 10.0, 10.0 + 150.0, 1e6])
    y = todo(ex.fopdt_step, t, 0.6, 150.0, 10.0, du=50.0, y0=21.0)
    assert np.allclose(y[:3], 21.0)
    assert np.isclose(y[3], 21.0 + 30.0 * (1 - np.exp(-1)))
    assert np.isclose(y[4], 51.0)


def test_regressors_shape(ex):
    Phi, target = todo(ex.arx1_regressors, y_true, u, 5)
    assert Phi.shape == (n - 1 - 5, 3)
    assert np.allclose(Phi[0], [y_true[5], u[0], 1.0])
    assert np.isclose(target[0], y_true[6])


def test_fit_arx1_exact(ex):
    a, b, c = todo(ex.fit_arx1, y_true, u, d0)
    assert np.allclose([a, b, c], [a0, b0, 0.0], atol=1e-8)


def test_simulate_roundtrip(ex):
    y = todo(ex.simulate_arx1, a0, b0, 0.0, u, 0.0, d0)
    assert np.allclose(y, y_true)


def test_arx_to_fopdt(ex):
    K, tau, theta = todo(ex.arx1_to_fopdt, a0, b0, dt, d0)
    assert np.allclose([K, tau, theta], [K0, tau0, d0 * dt])


def test_nrmse(ex):
    assert np.isclose(todo(ex.nrmse_fit, y_true, y_true), 100.0)
    assert np.isclose(ex.nrmse_fit(y_true, np.full(n, y_true.mean())), 0.0)


def test_fit_fopdt_noisy(ex):
    y = 21.0 + y_true + 0.1 * rng.standard_normal(n)
    m = todo(ex.fit_fopdt, y, u, dt, 30)
    assert abs(m["delay"] - d0) <= 3
    assert abs(m["K"] - K0) < 0.03
    assert abs(m["tau"] - tau0) / tau0 < 0.1
    assert m["fit"] > 95


def test_energy_balance(ex):
    p1, p2 = 1 / 200.0, 0.004
    T = todo(ex.simulate_energy_balance, p1, p2, u, dt, 22.0)
    assert np.isclose(T[0], 22.0) and T[600] > T[30]
    q1, q2 = todo(ex.fit_energy_balance, T, u, dt)
    assert np.allclose([q1, q2], [p1, p2], rtol=0.02)


def test_moving_average(ex):
    x = np.arange(10.0)
    s = todo(ex.moving_average, x, 3)
    assert s.shape == x.shape
    assert np.allclose(s[1:-1], x[1:-1])
