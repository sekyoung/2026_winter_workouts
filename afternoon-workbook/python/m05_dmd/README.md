# M05 · Dynamic mode decomposition from scratch (Days 9–10)

**Goal:** fit a linear model to snapshot data with a truncated SVD, read off growth rates and frequencies, and extend it to systems with inputs (DMDc). This is the base of EDMD and the Koopman methods in PyKoopman (flagship week 6).

## Notes

**Setup.** Collect states x₀, x₁, …, x_{N−1} at spacing dt as columns of X. Split X₁ = [x₀ … x_{N−2}], X₂ = [x₁ … x_{N−1}]. Find A minimizing ‖X₂ − A X₁‖_F; the answer is A = X₂ X₁⁺ (M02 and M03 again).

**Why not just compute A?** For n = 10⁵ measurements (a flow field) A is 10⁵ × 10⁵. DMD never forms it. Take the rank-r SVD X₁ ≈ U_r Σ_r V_rᵀ and project: Ã = U_rᵀ X₂ V_r Σ_r⁻¹ is r × r. Its eigenvalues are (approximately) the dominant eigenvalues of A, and the "exact DMD" modes Φ = X₂ V_r Σ_r⁻¹ W are the matching eigenvectors in the full space.

**Reading the eigenvalues.** Discrete μᵢ → continuous ωᵢ = log(μᵢ)/dt. Re ωᵢ is the growth/decay rate, Im ωᵢ/(2π) the frequency in Hz. A mode with |μ| = 1 neither grows nor decays.

**Reconstruction and prediction.** x_k ≈ Φ diag(μ)^k b, where b = Φ⁺ x₀ are the mode amplitudes. Prediction past the training data works only if the system is (close to) linear in the measured coordinates.

**Time delays.** If you measure only a scalar y(t), stack delayed copies into a Hankel matrix (rows y[k], y[k+1], …, y[k+q−1]). DMD on the Hankel matrix (HAVOK, "Hankel DMD") recovers oscillatory dynamics from a single sensor. This links to Hankel realization in review notes R18.

**DMD with control.** With inputs, X₂ ≈ A X₁ + B U₁. Stack Ω = [X₁; U₁] and solve [A B] = X₂ Ω⁺. The full-state version in `dmdc` is fine for small n; the projected version (truncate Ω with SVD) is in Proctor, Brunton & Kutz 2016. The F-16 has 13 states, so full-state is enough there.

**Failure modes.** Noise biases DMD eigenvalues toward the origin (too much damping). Fixes: truncate harder, use forward–backward DMD, or total-least-squares DMD. Nonlinear systems (Lorenz) have no finite linear model in the raw states; that is what Koopman lifting (EDMD, week 6) and SINDy are for.

## Exercises

- **Day 9 (≈2 h):** `snapshot_pairs`, `dmd`, `continuous_eigs`, `dmd_reconstruct`.
- **Day 10 (≈2 h):** `delay_embed`, `dmdc`.

## Explore

1. Damped pendulum (small angles), measured as x = [θ, ω]: run DMD with r = 2 and compare ω from `continuous_eigs` with the eigenvalues of the analytic A from M04. Now try a large initial angle (150°). What goes wrong, and why?
2. Measure only θ(t). Build `delay_embed(θ, q)` for q = 2…20, run DMD, and plot the eigenvalues in the complex plane. Which q gives you the right frequency?
3. Add noise (std 0.01, 0.05) to the data in test `test_dmd_recovers_eigs` and plot the eigenvalue bias vs noise.
4. DMDc on the linearized pendulum driven by a multisine: does it recover your `c2d_zoh` matrices?

## Check yourself

- Why does DMD use the SVD of X₁ and not of X₂?
- What is the difference between the "projected" modes U_r W and the "exact" modes X₂ V_r Σ_r⁻¹ W?
- Why can DMD on [θ, ω] never reproduce a limit cycle?
