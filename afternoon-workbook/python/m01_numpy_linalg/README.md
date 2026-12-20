# M01 · NumPy as a linear-algebra language (Days 1–2)

**Goal:** write the algorithms you did by hand in Lay ch. 1–6 as short, loop-free NumPy, and learn to check numerical code with tests.

## Notes

**Arrays, not lists.** An `ndarray` has a `shape` and a `dtype`. `A @ B` is the matrix product, `A * B` is element-wise. A 1-D array of shape `(n,)` is neither a row nor a column; `x[:, None]` makes it `(n, 1)` and `x[None, :]` makes it `(1, n)`.

**Broadcasting.** When shapes differ, NumPy stretches axes of length 1 to match. `x[:, None] + y[None, :]` is the "outer sum" matrix. This replaces most double loops and is 10–100× faster. Rule: align shapes from the right; each pair of axis lengths must be equal or one of them 1.

**Views vs copies.** Slices (`A[1:3]`) are views: writing into them changes `A`. Fancy indexing (`A[[0, 2]]`) returns a copy. Use `np.array(A, dtype=float)` at the top of a function that modifies its input.

**Floating point.** Never test `x == 0` on computed values. Use a tolerance (`abs(x) < tol`) or `np.allclose`. Row reduction with partial pivoting (pick the largest available pivot) keeps multipliers ≤ 1 and errors small; without it, `[[1e-20, 1], [1, 1]]` gives garbage.

**Map from Lay to code:**

| Lay | Function |
| --- | --- |
| 1.2 Row reduction, pivots, rank | `rref` |
| 4.2 Null space basis from free variables | `null_space_basis` |
| 2.5 LU factorization | `lu_partial_pivot`, `forward_sub`, `back_sub`, `solve_lu` |
| 6.4 Gram–Schmidt, QR | `modified_gram_schmidt` |
| 5.8 Power method | `power_iteration` |

**Classical vs modified Gram–Schmidt.** Classical GS computes all projections of column *k* against the original columns; rounding errors make the later `q`s drift away from orthogonal. Modified GS subtracts each new `q_k` from all remaining columns immediately. Same math in exact arithmetic, very different in floating point. `test_mgs_is_stable` checks this.

## Exercises

Fill in `exercises.py`. Run `pytest python/m01_numpy_linalg` from the `afternoon-workbook/` folder.

- **Day 1 (≈2 h):** `outer_sum`, `pairwise_distances`, `rotation`, `is_orthogonal`, `rref`, `null_space_basis`.
- **Day 2 (≈2 h):** `lu_partial_pivot`, `forward_sub`, `back_sub`, `solve_lu`, `modified_gram_schmidt`, `power_iteration`.

## Explore (no tests, put results in a notebook)

1. Time `pairwise_distances` against a double Python loop for N = 100, 1000 (`%timeit`). How much faster is it?
2. Write classical Gram–Schmidt too and plot `max|QᵀQ − I|` against `eps` in the stability test for eps from 1e-1 to 1e-10 (log–log). Explain the slope.
3. For a 2×2 matrix with eigenvalues 1 and 0.99, how many power iterations do you need for 6 correct digits? Relate it to the ratio |λ₂/λ₁|.

## Check yourself

- Why does `rref` swap rows instead of just skipping a zero pivot?
- What does `P` do in `P A = L U`, and why must `solve_lu` apply it to `b`?
- What is the cost (in flops, to leading order) of LU vs one back substitution? Why factor once and solve many times?
