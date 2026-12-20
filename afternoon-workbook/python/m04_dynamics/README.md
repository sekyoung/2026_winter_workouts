# M04 · Simulating, linearizing and discretizing dynamics (Days 7–8)

**Goal:** generate trajectory data from nonlinear ODEs, verify an integrator, linearize a model at an operating point, and convert it to discrete time. This is the toolkit you will use on the F-16 model (AeroBenchVVPython) from week 3.

## Notes

**Integrators.** For ẋ = f(t, x), explicit Euler has global error O(dt); classical RK4 has O(dt⁴). Halving dt should cut the RK4 error by 2⁴ = 16. Measuring that ratio is how you test an integrator: `convergence_order` does it. In real work use `scipy.integrate.solve_ivp` (adaptive RK45, or `LSODA`/`Radau` for stiff systems) and set `rtol`, `atol`, `t_eval` explicitly.

**Linearization.** Near an equilibrium (x₀, u₀) with f(x₀, u₀) = 0, δẋ ≈ A δx + B δu with A = ∂f/∂x, B = ∂f/∂u. If you do not have analytic derivatives (an F-16 table lookup model, for example), use central differences: error O(ε²), and ε ≈ 1e-6 balances truncation against rounding for O(1) states. Scale ε to each state if the units differ a lot (radians vs feet).

**Discretization (ZOH).** If u is held constant over each sample interval, x[k+1] = A_d x[k] + B_d u[k] exactly, with A_d = e^{A dt} and B_d = ∫₀^dt e^{As} ds B. Both come from one matrix exponential: expm([[A, B], [0, 0]]·dt) = [[A_d, B_d], [0, I]] (review notes R9). MPC (week 8) needs this discrete model.

**Eigenvalues across the map.** Continuous λ maps to discrete μ = e^{λ dt}. Stable continuous (Re λ < 0) ↔ stable discrete (|μ| < 1). You will use the inverse map λ = log(μ)/dt in DMD.

**Excitation.** To identify a model, the input must excite all the dynamics. Multisines (sum of sinusoids with random phases) put energy exactly at chosen frequencies with a small peak value. Other options: chirps, pseudo-random binary sequences (PRBS), doublets (common in flight testing).

## Exercises

- **Day 7 (≈2 h):** `rk4_step`, `simulate`, `convergence_order` (`pendulum` and `lorenz` are given).
- **Day 8 (≈2 h):** `jacobians_fd`, `c2d_zoh`, `multisine`.

## Explore

1. Plot pendulum phase portraits (θ vs ω) for 20 initial conditions, with and without damping. Mark the two equilibria and say which is stable from the eigenvalues of your `jacobians_fd`.
2. Simulate the pendulum near the bottom with a small multisine torque. Compare the nonlinear response with the linear model `c2d_zoh(A, B, dt)` simulated as x[k+1] = A_d x[k] + B_d u[k]. Increase the amplitude until they disagree by 10%. That amplitude is the edge of your linear model's validity.
3. Lorenz: plot x(t) for two initial conditions 1e-8 apart. Estimate how long until they separate to O(1). (That is why you validate SINDy models on short horizons.)
4. **Week-3 prep:** install AeroBenchVVPython (`git clone https://github.com/stanleybak/AeroBenchVVPython`), run one of its example scripts, and find the function that computes ẋ. Write down its state vector (13 aircraft states, plus extra integrator states used by the autopilot) and units.

## Check yourself

- Why does a central difference have O(ε²) error and a forward difference O(ε)?
- Why is the block-exponential trick exact for ZOH, and what changes if u varies linearly over the interval (first-order hold)?
- What dt would make a continuous eigenvalue λ = −100 hard to see in discrete data?
