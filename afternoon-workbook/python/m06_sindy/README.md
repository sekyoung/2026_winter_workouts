# M06 · SINDy from scratch, then PySINDy (Days 11–12)

**Goal:** recover the Lorenz equations from data with your own sparse regression, then reproduce it with PySINDy, the candidate host project. After this module you know exactly what PySINDy does inside, which is what makes a useful contributor.

## Notes

**Idea.** Most physical systems have few terms: ẋ = σ(y − x) uses 2 out of 10 quadratic monomials. Build a library Θ(X) of candidate functions (polynomials, sines, …) evaluated on the data, and look for a *sparse* coefficient matrix Ξ with Ẋ ≈ Θ(X) Ξ. Each column of Ξ is one equation.

**STLSQ.** Sequentially thresholded least squares: solve least squares, zero coefficients with |ξ| < λ, refit on the survivors, repeat. Usually converges in a handful of iterations. λ is the key knob: too small keeps noise terms, too large deletes real physics. PySINDy's default `STLSQ` adds a ridge term `alpha` (M02) to each refit.

**Derivatives are the hard part.** Real data gives X, not Ẋ. Central differences (`central_diff`) amplify noise by about 1/dt. With noisy data use smoothed finite differences, total-variation regularized derivatives, or the weak (integral) formulation (`ps.WeakPDELibrary`). Expect most of your F-16 time to go here.

**Library scaling.** If x ~ 1 and z ~ 30 (Lorenz), then z² ~ 900 and its coefficient is small even if it matters. Normalize columns of Θ (PySINDy: `normalize_columns=True`) or choose λ per term, otherwise thresholding is unfair.

**Validation.** A good fit of Ẋ does not mean a good model. Always simulate the identified model from a held-out initial condition and compare trajectories, over a horizon short enough for chaos not to dominate (M04 Explore 3).

**PySINDy equivalent of your code** (checked against pysindy 2.1.0):

```python
import pysindy as ps
model = ps.SINDy(
    optimizer=ps.STLSQ(threshold=0.5),
    feature_library=ps.PolynomialLibrary(degree=2),
)
model.fit(X, t=dt, feature_names=["x", "y", "z"])   # X: (N, 3)
model.print()
Xi_ps = model.coefficients().T     # (n_features, n_states), same order as your poly_library
X_sim = model.simulate(X[0], t)
```

Note that in 2.x `feature_names` is an argument of `fit`, not of `SINDy(...)`.

## Exercises

- **Day 11 (≈2 h):** `poly_library`, `central_diff`.
- **Day 12 (≈2 h):** `stlsq`, `sindy_fit`, `equations`; then compare with PySINDy.

## Explore

1. Sweep the threshold λ from 0.01 to 5 and plot the number of nonzero terms and the derivative-fit error. Mark where the true model (7 terms) sits. (This is a Pareto front.)
2. Add measurement noise (std 0.01, 0.1, 1) to X before `sindy_fit`. At what level does central differencing fail? Try `ps.SmoothedFiniteDifference()` in PySINDy at the same levels.
3. Fit the damped pendulum with a library of polynomials plus sin(θ), cos(θ) (`ps.FourierLibrary` or your own columns). Does SINDy pick sin(θ) over θ − θ³/6?
4. Fit the forced pendulum with PySINDy's control input (`model.fit(X, t=dt, u=U)`). This is the form you will use for the F-16.
5. Read PySINDy's `CONTRIBUTING` guide and its open issues labelled "good first issue". Note two you could take (this feeds Gate 1 in week 2).

## Check yourself

- Why does STLSQ refit after thresholding instead of just zeroing coefficients?
- What happens to Θ's conditioning (M02) when you add degree-5 polynomials of z ~ 30?
- Why is the derivative error worse than the state error for noisy data?
