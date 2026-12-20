# M02 · Least squares, conditioning and first system ID (Days 3–4)

**Goal:** solve least-squares problems three ways, know when each one breaks, and fit a dynamic model (ARX) from input–output data. Every identification method this winter (SINDy, DMD, Koopman) is a least-squares problem underneath.

## Notes

**The problem.** Find x minimizing ‖Ax − b‖². The answer makes the residual r = b − Ax orthogonal to Col A, i.e. Aᵀr = 0 (Lay 6.5). That gives the normal equations AᵀA x = Aᵀb.

**Three solvers.**

| Method | How | Cost | When it breaks |
| --- | --- | --- | --- |
| Normal equations | solve AᵀA x = Aᵀb | cheapest | κ(AᵀA) = κ(A)²: loses twice as many digits |
| QR | A = QR, solve R x = Qᵀb | ~2× normal eq. | rank-deficient A (R singular) |
| SVD | x = V Σ⁺ Uᵀ b | most expensive | never; gives the minimum-norm solution |

In practice: `np.linalg.lstsq` uses the SVD (LAPACK `gelsd`), and `scipy.linalg.lstsq` lets you pick `gelsd`, `gelsy` (QR with column pivoting, faster) or `gelss`.

**Condition number.** κ(A) = σ_max/σ_min. Rule of thumb: you lose about log₁₀ κ digits of accuracy. A degree-8 polynomial fitted on [0, 1] has κ ≈ 10⁸–10⁹ already. Fixes: rescale the data to [−1, 1], use an orthogonal basis (Chebyshev, Legendre), or regularize.

**Ridge regression.** Minimize ‖Ax − b‖² + λ‖x‖². Equivalent to ordinary least squares on [A; √λ I] x ≈ [b; 0], which you can hand to QR. λ trades bias for variance; it also turns a rank-deficient problem into a well-posed one.

**ARX models.** A discrete-time model y[k] = a₁y[k−1] + … + a_na y[k−na] + b₁u[k−1] + … + b_nb u[k−nb] + e[k] is linear in its parameters θ = [a; b]. Stack one row per time step into a regressor matrix Φ and solve Φθ ≈ y. This is the simplest system identification there is, and the template for SINDy (where the regressors become nonlinear functions of the state).

**Recursive least squares (RLS).** Update θ one sample at a time without refitting. Each step is a rank-1 update of (ΦᵀΦ)⁻¹ via the Sherman–Morrison/Woodbury identity (review notes R12). A forgetting factor < 1 weights recent data more, which tracks slowly changing systems.

## Exercises

- **Day 3 (≈3 h):** `lstsq_normal`, `lstsq_qr`, `lstsq_svd`, `residual_is_orthogonal`, `vandermonde`, `fit_poly`, `condition_number`, `ridge`.
- **Day 4 (≈3 h):** `arx_regressors`, `fit_arx`, `rls_update` (`simulate_arx` is given).

## Explore

1. Fit polynomials of degree 1–15 to 30 noisy samples of sin(2πt). Plot training error and error on fresh test points against degree. Where does overfitting start? Repeat with `ridge` and a few λ.
2. Compare the three solvers on `vandermonde(linspace(0,1,40), deg)` for deg = 5…20: plot the error ‖x − x_true‖ against κ. Which solver fails first, and at what κ?
3. Simulate ARX with `noise_std` = 0, 0.1, 0.5 and N = 100, 1000, 10000. How does the parameter error scale with N? (Expect ∝ 1/√N.)
4. Run RLS with forgetting 0.99 on a system whose `a₁` jumps halfway through. Plot θ over time.

## Check yourself

- Why is the least-squares residual orthogonal to Col A? Draw it for A with 1 column in ℝ².
- If κ(A) = 10⁶ and you use double precision (≈16 digits), how many digits can you trust from the normal equations? From QR?
- ARX with noise e[k] added to y gives unbiased estimates. What changes if the noise is added to the *measurement* of y instead (output-error)? (Look up "errors-in-variables"; you will meet it with SINDy.)
