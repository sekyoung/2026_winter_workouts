import numpy as np
from wbtools import todo

rng = np.random.default_rng(3)


def test_low_rank_and_errors(ex):
    A = rng.standard_normal((20, 12))
    A3 = todo(ex.low_rank, A, 3)
    assert np.linalg.matrix_rank(A3) == 3
    e2, eF = todo(ex.truncation_errors, A, 3)
    assert np.isclose(np.linalg.norm(A - A3, 2), e2)
    assert np.isclose(np.linalg.norm(A - A3, "fro"), eF)


def test_energy_rank(ex):
    s = np.array([3.0, 2.0, 1.0, 0.0])
    assert todo(ex.energy_rank, s, 0.5) == 1   # 9/14
    assert ex.energy_rank(s, 0.9) == 2          # 13/14
    assert ex.energy_rank(s, 1.0) == 3


def test_storage_ratio(ex):
    assert np.isclose(todo(ex.storage_ratio, 100, 200, 10), 10 * 301 / 20000)


def test_compress_image(ex):
    img = ex.sample_image()
    c = todo(ex.compress_image, img, 20)
    assert c.shape == img.shape and c.min() >= 0 and c.max() <= 1
    rel = np.linalg.norm(img - c) / np.linalg.norm(img)
    assert rel < 0.05


def test_pinv(ex):
    A = rng.standard_normal((6, 4)) @ np.diag([1, 1, 1, 0]) @ rng.standard_normal((4, 4))
    assert np.allclose(todo(ex.pinv_svd, A, 1e-10), np.linalg.pinv(A, rcond=1e-10))


def test_pca_recovers_direction(ex):
    d = np.array([3.0, 4.0]) / 5
    t = rng.standard_normal(500) * 5
    X = np.outer(t, d) + 0.1 * rng.standard_normal((500, 2)) + [10, -3]
    comps, explained, scores = todo(ex.pca, X, 2)
    assert np.allclose(comps[0], d, atol=0.01)
    assert explained[0] > 0.99
    assert np.allclose(scores.mean(axis=0), 0, atol=1e-10)


def test_hard_threshold_finds_rank(ex):
    m, n, r = 200, 100, 5
    L = rng.standard_normal((m, r)) @ rng.standard_normal((r, n))
    X = L + 0.5 * rng.standard_normal((m, n))
    s = np.linalg.svd(X, compute_uv=False)
    tau, rr = todo(ex.optimal_hard_threshold, s, m, n)
    assert rr == r
