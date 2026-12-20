# M03 · The SVD at work (Days 5–6)

**Goal:** use the SVD for compression, pseudoinverses and PCA, and choose a rank from noisy data. Truncated SVD is the first step of DMD (M05), POD and most Koopman methods.

## Notes

**Two views of A = UΣVᵀ.** (1) Geometric: Vᵀ rotates, Σ stretches along axes, U rotates again. (2) Additive: A = Σᵢ σᵢ uᵢ vᵢᵀ, a sum of rank-1 pieces in decreasing importance. Use `np.linalg.svd(A, full_matrices=False)` (the economy SVD) unless you need the full U.

**Eckart–Young.** The best rank-r approximation in both the 2-norm and the Frobenius norm is the first r terms, A_r. The error is ‖A − A_r‖₂ = σ_{r+1} and ‖A − A_r‖_F = √(σ_{r+1}² + …). You never need to form A − A_r to know how good the truncation is.

**Compression.** Storing A_r takes r(m + n + 1) numbers instead of mn. An image of 1000×1000 at r = 50 is 10% of the storage. Natural images have fast-decaying σᵢ; noise has a flat tail.

**Pseudoinverse.** A⁺ = V Σ⁺ Uᵀ, where Σ⁺ inverts only the nonzero (above-tolerance) σᵢ. A⁺b is the minimum-norm least-squares solution. The tolerance matters: dividing by a tiny σᵢ amplifies noise by 1/σᵢ.

**PCA.** Center the data (subtract the column means), take the SVD of the N×d data matrix X_c = UΣVᵀ. Rows of Vᵀ are the principal directions, σᵢ²/(N−1) are the variances along them, and X_c V are the scores. Without centering you get the direction of the mean, not of the spread.

**Choosing r.** Three common rules: (a) energy, the smallest r with Σᵢ≤r σᵢ² ≥ 99% of the total; (b) the elbow in a log plot of σᵢ; (c) the Gavish–Donoho optimal hard threshold τ = ω(β)·median(σ) for a matrix with unknown white noise, β = aspect ratio. Rule (c) is principled and works well for data matrices from simulations and experiments (Brunton & Kutz §1.7).

## Exercises

- **Day 5 (≈3 h):** `low_rank`, `truncation_errors`, `energy_rank`, `storage_ratio`, `compress_image`, `pinv_svd` (`sample_image` is given).
- **Day 6 (≈3 h):** `pca`, `optimal_hard_threshold`; then the Explore tasks.

## Explore

1. Load a photo of your own (`plt.imread`, convert to grayscale by averaging the channels, scale to [0, 1]). Show it at r = 5, 20, 50, 100 next to the singular-value plot. Put the figure in the repo.
2. Add Gaussian noise to a rank-5 matrix and plot σᵢ (log scale) with the three rank rules marked. Which one gets r = 5 at different noise levels?
3. PCA on trajectories: simulate the pendulum from 200 random initial conditions (you will write `simulate` in M04, or use `scipy.integrate.solve_ivp` now), stack the states at time 2 s, and run `pca`. What do the components mean physically?

## Check yourself

- Why is ‖A − A_r‖₂ = σ_{r+1} and not σ_r?
- PCA via SVD of X_c vs eigendecomposition of the covariance X_cᵀX_c/(N−1): same answer, but which is numerically better and why? (Hint: M02, κ squared.)
- What happens to `pinv_svd` on noisy data if `rtol` is too small?
