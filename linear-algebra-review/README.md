# Linear algebra review

Review material for linear algebra, built on Lay, *Linear Algebra and Its Applications*, chapters 1–7 (through the SVD),
and aimed at what the winter plan uses: control and MPC, system identification (SINDy, DMD, Koopman, subspace methods) and physical AI.

- `problems.pdf` / `problems.tex`: problem sheets, no solutions. Sheets 1–7 follow Lay ch. 1–7; Sheet 8 covers topics outside Lay ch. 1–7.
  Problems are tagged [core], [control], [sys-id], [proof], [numeric]. Answers get sent in for correction.
- `review-notes.pdf` / `review-notes.tex` (+ `part1.tex`): review notes, 44 pages with 25 TikZ figures (`figures.tex` for Part I, `figures2.tex` for Part II). Part I (R1–R7) covers every concept of Lay ch. 1–7 in detail, with proofs; Part II (R8–R21) explains the topics
  Lay does not cover (Jordan form, matrix exponential and discretization, Cayley–Hamilton, controllability/observability/Gramians,
  Kronecker products and Lyapunov equations, norms and conditioning, Woodbury and RLS, Schur complements, eigenvalue perturbation,
  matrix calculus and QPs, Eckart–Young/POD/DMD, Hankel realization, numerical factorizations, Riccati/LQR).
- `preamble.tex`: shared LaTeX preamble.

Build: `latexmk -pdf problems.tex review-notes.tex` (needs a TeX Live with amsmath, tcolorbox, enumitem, tocloft).

Printing: both PDFs are laid out for double-sided, 2 pages per side (landscape A4). Every problem sheet, every Part I chapter and Part II start on an odd page, i.e. the left half of a fresh printed side (blank pages fill the gaps), and each PDF ends on a whole sheet (page count a multiple of 4). Print with "2 pages per sheet, duplex, flip on short edge".
