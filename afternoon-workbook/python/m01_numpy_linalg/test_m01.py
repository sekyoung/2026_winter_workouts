import numpy as np
from wbtools import todo

rng = np.random.default_rng(1)


def test_outer_sum(ex):
    M = todo(ex.outer_sum, [1, 2, 3], [10, 20])
    assert M.shape == (3, 2)
    assert np.allclose(M, [[11, 21], [12, 22], [13, 23]])


def test_pairwise_distances(ex):
    P = rng.standard_normal((7, 3))
    D = todo(ex.pairwise_distances, P)
    ref = np.linalg.norm(P[:, None, :] - P[None, :, :], axis=-1)
    assert np.allclose(D, ref, atol=1e-7)


def test_rotation_orthogonal(ex):
    R = todo(ex.rotation, 0.3)
    assert np.allclose(R @ [1, 0], [np.cos(0.3), np.sin(0.3)])
    assert todo(ex.is_orthogonal, R)
    assert not ex.is_orthogonal(2 * R)
    assert np.allclose(R @ ex.rotation(-0.3), np.eye(2))


def test_rref_rank(ex):
    A = np.array([[1, 2, 3], [2, 4, 6], [1, 0, 1.0]])
    R, piv = todo(ex.rref, A)
    assert piv == [0, 1]
    assert np.allclose(R, [[1, 0, 1], [0, 1, 1], [0, 0, 0]])
    B = rng.standard_normal((4, 6))
    _, piv = ex.rref(B)
    assert len(piv) == 4


def test_null_space(ex):
    A = rng.standard_normal((3, 5)) @ np.diag([1, 1, 1, 0, 0]) @ rng.standard_normal((5, 5))
    N = todo(ex.null_space_basis, A, 1e-9)
    assert N.shape == (5, 5 - np.linalg.matrix_rank(A))
    assert np.allclose(A @ N, 0, atol=1e-8)


def test_lu(ex):
    A = rng.standard_normal((5, 5))
    P, L, U = todo(ex.lu_partial_pivot, A)
    assert np.allclose(P @ A, L @ U)
    assert np.allclose(L, np.tril(L)) and np.allclose(np.diag(L), 1)
    assert np.allclose(U, np.triu(U))
    assert np.all(np.abs(L) <= 1 + 1e-12)  # partial pivoting keeps multipliers <= 1


def test_solve_lu(ex):
    A = rng.standard_normal((6, 6))
    b = rng.standard_normal(6)
    x = todo(ex.solve_lu, A, b)
    assert np.allclose(A @ x, b)


def test_mgs(ex):
    A = rng.standard_normal((8, 4))
    Q, R = todo(ex.modified_gram_schmidt, A)
    assert np.allclose(Q.T @ Q, np.eye(4))
    assert np.allclose(Q @ R, A)
    assert np.allclose(R, np.triu(R))


def test_mgs_is_stable(ex):
    # Nearly dependent columns: classical GS loses orthogonality badly here, MGS much less.
    eps = 1e-8
    A = np.array([[1, 1, 1], [eps, 0, 0], [0, eps, 0], [0, 0, eps]])
    Q, _ = todo(ex.modified_gram_schmidt, A)
    assert np.max(np.abs(Q.T @ Q - np.eye(3))) < 1e-7


def test_power_iteration(ex):
    S = rng.standard_normal((5, 5))
    A = S @ np.diag([5.0, 2, 1, 0.5, 0.1]) @ np.linalg.inv(S)
    lam, v = todo(ex.power_iteration, A)
    assert abs(lam - 5.0) < 1e-6 or np.allclose(A @ v, 5.0 * v, atol=1e-6)
    assert np.allclose(A @ v, 5.0 * v, atol=1e-6)
