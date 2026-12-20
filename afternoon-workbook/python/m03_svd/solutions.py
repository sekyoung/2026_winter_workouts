"""M03: The SVD at work: low rank, compression, PCA, and choosing the rank (reference solutions).

Lay ch. 7.3-7.5 plus Brunton & Kutz ch. 1. The rank-truncation ideas here are exactly what
DMD (M05) and POD use, so do not skip the hard-threshold exercise.
"""
import numpy as np

GIVEN = ["sample_image"]


# ---------- Day 5: truncation and compression ----------

def low_rank(A, r):
    """Best rank-r approximation A_r = U_r S_r V_r^T (Eckart-Young)."""
    U, s, Vt = np.linalg.svd(np.asarray(A, float), full_matrices=False)
    return (U[:, :r] * s[:r]) @ Vt[:r]


def truncation_errors(A, r):
    """Return (err_2, err_F): spectral and Frobenius norm of A - A_r, computed from the singular values only.

    Eckart-Young: err_2 = s_{r+1}, err_F = sqrt(s_{r+1}^2 + s_{r+2}^2 + ...). (0-indexed: s[r], s[r:].)
    """
    s = np.linalg.svd(np.asarray(A, float), compute_uv=False)
    e2 = float(s[r]) if r < len(s) else 0.0
    return e2, float(np.sqrt(np.sum(s[r:] ** 2)))


def energy_rank(s, frac):
    """Smallest r such that sum(s[:r]^2) / sum(s^2) >= frac."""
    s = np.asarray(s, float)
    e = np.cumsum(s**2) / np.sum(s**2)
    return int(np.searchsorted(e, frac - 1e-15) + 1)


def storage_ratio(m, n, r):
    """Numbers stored by a rank-r factorization (U_r, s_r, V_r) divided by m*n."""
    return r * (m + n + 1) / (m * n)


def sample_image(m=128, n=160):
    """GIVEN. A synthetic grayscale 'image' in [0, 1]: smooth blobs, stripes and a square."""
    y, x = np.mgrid[0:m, 0:n] / max(m, n)
    img = 0.5 + 0.3 * np.sin(12 * x) * np.cos(7 * y) + 0.4 * np.exp(-((x - 0.3) ** 2 + (y - 0.4) ** 2) / 0.01)
    img[m // 2: m // 2 + 20, n // 2: n // 2 + 30] = 1.0
    return np.clip(img, 0, 1)


def compress_image(img, r):
    """Rank-r approximation of a grayscale image, clipped back into [0, 1]."""
    return np.clip(low_rank(img, r), 0.0, 1.0)


def pinv_svd(A, rtol=1e-12):
    """Moore-Penrose pseudoinverse via the SVD, ignoring s < rtol * s_max."""
    U, s, Vt = np.linalg.svd(np.asarray(A, float), full_matrices=False)
    keep = s > rtol * s[0]
    return (Vt[keep].T / s[keep]) @ U[:, keep].T


# ---------- Day 6: PCA and choosing r from noisy data ----------

def pca(X, k):
    """PCA of data X (rows = samples, columns = features).

    Center the columns, take the SVD of the centered data, and return
        components: (k, d) principal directions (rows of V^T),
        explained:  (k,)   explained-variance ratio of each component,
        scores:     (N, k) coordinates of each sample in the components.
    Fix signs so the largest-magnitude entry of each component is positive (makes results reproducible).
    """
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    comps = Vt[:k].copy()
    idx = np.argmax(np.abs(comps), axis=1)
    signs = np.sign(comps[np.arange(k), idx])
    comps *= signs[:, None]
    explained = s[:k] ** 2 / np.sum(s**2)
    scores = Xc @ comps.T
    return comps, explained, scores


def optimal_hard_threshold(s, m, n):
    """Gavish-Donoho optimal hard threshold for unknown noise level (Brunton & Kutz sec. 1.7).

    With beta = min(m,n)/max(m,n), omega(beta) ~= 0.56 beta^3 - 0.95 beta^2 + 1.82 beta + 1.43,
    the threshold is tau = omega(beta) * median(s). Return (tau, r) where r = number of s > tau.
    """
    beta = min(m, n) / max(m, n)
    omega = 0.56 * beta**3 - 0.95 * beta**2 + 1.82 * beta + 1.43
    tau = omega * float(np.median(s))
    return tau, int(np.sum(np.asarray(s) > tau))
