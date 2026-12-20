import numpy as np
from wbtools import todo

rng = np.random.default_rng(5)


def linear_traj(A, x0, N):
    X = np.zeros((len(x0), N))
    X[:, 0] = x0
    for k in range(N - 1):
        X[:, k + 1] = A @ X[:, k]
    return X


def test_snapshot_pairs(ex):
    X = np.arange(12.0).reshape(3, 4)
    X1, X2 = todo(ex.snapshot_pairs, X)
    assert X1.shape == (3, 3) and np.allclose(X2[:, 0], X[:, 1])


def test_dmd_recovers_eigs(ex):
    lam = np.array([0.95, 0.8, 0.5])
    S = rng.standard_normal((3, 3))
    A = S @ np.diag(lam) @ np.linalg.inv(S)
    # lift to 20-dim measurements with a random orthonormal map
    Q, _ = np.linalg.qr(rng.standard_normal((20, 3)))
    X = Q @ linear_traj(A, rng.standard_normal(3), 60)
    eigs, Phi, At = todo(ex.dmd, X, 3)
    assert np.allclose(np.sort(eigs.real), np.sort(lam), atol=1e-8)
    assert At.shape == (3, 3) and Phi.shape == (20, 3)


def test_continuous_eigs(ex):
    dt = 0.1
    w = todo(ex.continuous_eigs, np.exp(np.array([-0.5 + 2j, -1.0]) * dt), dt)
    assert np.allclose(w, [-0.5 + 2j, -1.0])


def test_reconstruct_oscillator(ex):
    dt, w = 0.05, 2.0
    A = np.array([[np.cos(w * dt), -np.sin(w * dt)], [np.sin(w * dt), np.cos(w * dt)]]) * 0.99
    X = linear_traj(A, np.array([1.0, 0.0]), 100)
    eigs, Phi, _ = todo(ex.dmd, X, 2)
    Xr = todo(ex.dmd_reconstruct, eigs, Phi, X[:, 0], 100)
    assert np.allclose(Xr, X, atol=1e-8)


def test_delay_embed(ex):
    H = todo(ex.delay_embed, np.arange(6.0), 3)
    assert np.allclose(H, [[0, 1, 2, 3], [1, 2, 3, 4], [2, 3, 4, 5]])


def test_dmdc(ex):
    A = np.array([[0.9, 0.1], [-0.2, 0.8]])
    B = np.array([[0.0], [0.5]])
    N = 200
    U = rng.standard_normal((1, N))
    X = np.zeros((2, N))
    for k in range(N - 1):
        X[:, k + 1] = A @ X[:, k] + B @ U[:, k]
    Ah, Bh = todo(ex.dmdc, X, U)
    assert np.allclose(Ah, A) and np.allclose(Bh, B)
