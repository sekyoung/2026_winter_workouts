# Open-source physics, control and physical AI — plan draft

Dec 11, 2026 · @kim

## Summary

Yes, this has merit, on one condition: depth in one or two places, not a scatter of small patches across many repos. An ME student who can turn physics into tested, reusable code is scarce in physical-AI and simulation teams, and open source is the most checkable proof of it.

- **Strategy:** one host project you contribute to repeatedly, plus one project of your own that uses it. Work runs on two tracks: theory in the morning, the project in the afternoon.
- **Theme that ties it together:** data-driven modelling and control of physical systems. That is your controls and aero background, the Data-Driven Science and Engineering book, and the tools the field is adopting.
- **Avoid:** typo PRs across ten repos, or reading Hands-On ML cover to cover before writing any code. Learn each chapter when a project needs it.
- **Window:** 12 weeks, Dec 26, 2026 to Mar 19, 2027, then a lighter pace during the semester.

## Positioning

By March, a developer who opens your GitHub should see an engineer who models physical systems from data and controls them, with merged code to show for it.

| What they should find | Evidence |
| --- | --- |
| You can contribute to a real codebase | 3–5 merged PRs in one host project: a feature, tests, an example or a fixed issue, not typo fixes |
| You can build something end to end | One own repo: installable, tested, documented, with a results notebook |
| You understand the physics, not just the API | Write-ups that explain why a model or controller works, with validation against ground truth |
| You communicate | 2–3 short technical posts (LinkedIn or a blog) linking the code |

## Open-source projects that fit

Two tiers. The big physics engines are where the field is moving, but contributing there is harder. The data-driven dynamics libraries match your book exactly and are small enough that one person's work is visible.

### Tier 1: physical-AI simulation (high visibility, steeper entry)

| Project | What it is | Why it is rising | Fit for you |
| --- | --- | --- | --- |
| [Newton](https://www.linuxfoundation.org/press/linux-foundation-announces-contribution-of-newton-by-disney-research-google-deepmind-and-nvidia-to-accelerate-open-robot-learning) | GPU physics engine on NVIDIA Warp, from NVIDIA, Google DeepMind and Disney Research | Linux Foundation project since Sep 2025; [1.0 GA at GTC 2026](https://developer.nvidia.com/blog/?p=113754), with TRI (Drake) partnering | Differentiable physics; multi-solver design suits a dynamics person. Entry: examples, solver validation tests |
| [MuJoCo Warp + Playground](https://github.com/google-deepmind/mujoco_playground) | GPU MuJoCo and a robot-learning environment suite | [MuJoCo Warp officially released Feb 2026](https://mujoco.readthedocs.io/en/3.5.0/_sources/changelog.rst.txt); [Playground 1.0](https://playground.mujoco.org/) ships sim-to-hardware robots including SO-101 | Control and RL on GPU; new environments (an aero or underactuated task) are a natural contribution |
| [Genesis World](https://github.com/Genesis-Embodied-AI/genesis-world) | Multi-physics platform: rigid, FEM, MPM, particles | [Genesis World 1.0 open-sourced May 2026](https://app.dealroom.co/news/note/genesis-ai-open-sources-world-1-0-simulation-platform-for-robotics) | Broad, fast-moving; good for issues and benchmarks, less for deep ownership |

### Tier 2: data-driven dynamics and modelling (best match to your book)

| Project | What it is | Why it matters | Fit for you |
| --- | --- | --- | --- |
| [PySINDy](https://pypi.org/project/PySINDy/) | Sparse identification of governing equations from data | From the Brunton lab, authors of your book; at version 2.1.0; listed in a [2026 survey of physics priors in robot learning](https://arxiv.org/pdf/2609.22319) | **Top pick for host project.** Your book's chapters map onto its code |
| [PyKoopman](https://github.com/dynamicslab/pykoopman/) | Data-driven Koopman operator approximation, including with control | Same lab; scikit-learn-style API | Koopman-based control examples on aero systems are thin; that is your opening |
| [AeroSandbox](https://pypi.org/project/aerosandbox) + [NeuralFoil](https://arxiv.org/abs/2503.16323v1) | Differentiable aircraft design optimisation; ML airfoil aerodynamics trained on \~8M XFoil runs | Physics-informed ML in aero; 8–1,000× faster than XFoil at equal accuracy | Aero plus optimisation; contributions in dynamics and stability models |
| [ModelingToolkit.jl / SciML](https://docs.sciml.ai/ModelingToolkit/dev/) | Julia symbolic-numeric modelling, universal differential equations | Very active; [v11 licensing split](https://sciml.ai/news/2026/07/27/ModelingToolkitv11/index.html) in 2026 | You already use Julia; component models and tutorials are welcome |

Also worth knowing, not re-checked for this draft: LeRobot (Hugging Face robot learning), python-control, CasADi / acados (optimal control), JSBSim (flight dynamics), Drake.

**Recommended pairing:** PySINDy or PyKoopman as host project, MuJoCo Playground as the sim you build on. Both are Python, both connect to your book, and maintainers in the smaller library will notice you.

## Flagship project

The flagship is a data-driven flight-dynamics benchmark built on an existing open F-16 model, not a new port. F-16 models already exist in [Python (AeroBenchVV)](https://github.com/stanleybak/AeroBenchVVPython), [C++ with Python bindings](https://github.imc.re/EthanJamesLew/f16-flight-dynamics) and [Julia (F16Model.jl)](https://www.github.com/isrlab/F16Model.jl), so porting your MATLAB version again would add little.

### Flagship: "Can data recover a fighter's dynamics?"

- **Question:** how well do SINDy, Koopman (EDMD with control) and a neural ODE recover the F-16's nonlinear dynamics from flight data, and which one gives the best model for MPC?
- **Build on:** F16Model.jl or AeroBenchVVPython as ground truth; PySINDy and PyKoopman for identification.
- **Contribute back:** each method's best notebook goes upstream as an example (aero examples in these libraries are thin). Bugs or missing features you hit become PRs.
- **Your edge:** you already converted the Stevens & Lewis F-16 to MATLAB, so you can check models against physics, not just fit curves.

### Optional stretch: a new MuJoCo Playground environment

An underactuated or aero-flavoured task (for example a tail-sitter or a glider with a simplified aerodynamic model). Only if the flagship is ahead of schedule in February.

## Learning track

Read each chapter the week a project needs it, and close every chapter with code in the repo. Data-Driven Science and Engineering (Brunton & Kutz) is the spine; Hands-On ML (PyTorch edition) fills in the deep-learning practice. Chapter numbers below follow the 2nd edition of Brunton & Kutz from memory; check them against your copy.

| Weeks | Data-Driven Science and Engineering | Hands-On ML (PyTorch) | Applied in |
| --- | --- | --- | --- |
| 1–2 | Ch 1 SVD, Ch 4 regression and model selection | Refresh ML fundamentals only where rusty | First PySINDy runs on F-16 data |
| 3–4 | Ch 7 data-driven dynamics: DMD, SINDy | — | SINDy on F-16 longitudinal dynamics; first upstream issue or PR |
| 5–6 | Ch 7 Koopman; skim Ch 8–9 (you know linear control) | PyTorch basics, building and training networks | EDMD with control; neural ODE baseline |
| 7–9 | Ch 10 data-driven control (MPC with identified models) | Training deep networks well: optimisers, regularisation | MPC on each identified model |
| 10–12 | Ch on physics-informed ML, as time allows | — | Write-up and upstream examples |

For deeper review of PyTorch, build the neural ODE yourself before reaching for a library; it is a small amount of code and teaches autograd properly.

## Theory track

Mornings, 2–3 hours: theory that the afternoon's project work uses within a week or two. Linear algebra comes first because SVD and least squares sit under SINDy, Koopman and regression. Chapter numbers are from memory; check them against your editions.

### Books

- **Math spine:** *Mathematics for Machine Learning* (Deisenroth, Faisal & Ong; free PDF). Linear algebra, probability and optimization at the level ML and system ID need.
- **Nonlinear dynamics:** *Nonlinear Dynamics and Chaos* (Strogatz), Ch 2–8. The structures SINDy and Koopman try to recover from data.
- **Rigid-body dynamics:** *Modern Robotics* (Lynch & Park; free, with videos), Ch 2–4 and 8. The language of MuJoCo and Newton.
- **Git:** *Pro Git*, Ch 1–3 and 5 (branching, fork-and-PR workflow).
- **Your statistics and probability textbook:** reference only, triaged below.

### Weekly plan

| Week | Morning theory | Feeds |
| --- | --- | --- |
| 1 (Dec 26) | *Pro Git* Ch 1–3, 5; practice rebase, squash, pre-commit, reading CI. MML Ch 2 linear algebra | First upstream issue |
| 2 (Jan 2) | MML Ch 3–4: projections, eigen, **SVD** | Brunton & Kutz Ch 1 |
| 3 (Jan 9) | MML Ch 6: probability rules, Bayes, random variables, covariance, **multivariate Gaussian** | Noise in F-16 data |
| 4 (Jan 16) | MML Ch 8–9: maximum likelihood, linear regression; Strogatz Ch 2–3 | SINDy fitting |
| 5 (Jan 23) | Strogatz Ch 5–6: linear systems, phase plane; MML Ch 7 optimization | Model validation |
| 6 (Jan 30) | Strogatz Ch 7–8: limit cycles, 2-D bifurcations; Lagrange multipliers and KKT | Koopman; MPC set-up |
| 7 (Feb 6) | *Modern Robotics* Ch 2–3: configuration space, SO(3)/SE(3) | Neural ODE week |
| 8 (Feb 13) | *Modern Robotics* Ch 4 plus a Lagrangian/Hamiltonian review | MPC formulation |
| 9 (Feb 20) | *Modern Robotics* Ch 8: dynamics of open chains | MuJoCo models |
| 10 (Feb 27) | Optional: Kalman filter (linear, extended, unscented) | Noisy F-16 state estimates |
| 11–12 | Light: re-derive what the write-up needs | Write-up |

### Statistics and probability textbook: keep vs skip

| Keep | Skim or skip |
| --- | --- |
| Probability rules, conditional probability, Bayes | Counting and combinatorics drills |
| Random variables, expectation, variance, covariance | Long catalogues of exotic distributions |
| Gaussian, especially multivariate | Hypothesis-test procedures and tables (t, χ², F) |
| Joint and marginal distributions | ANOVA, nonparametric tests |
| Law of large numbers, central limit theorem | Survey sampling, quality control, design of experiments |
| Maximum likelihood, linear regression, Bayesian estimation basics | — |

Open question: which statistics textbook. With its title, this table can become a chapter-by-chapter list.

## Roadmap

The flagship carries the afternoon track; the theory track runs alongside it every morning.

&#91;embedded content: 12-week roadmap · 5 phases, 2 gates\]

If no PR is merged by Gate 2, keep contributing to the same project anyway. Review cycles vary, and a stalled PR with good discussion still shows well. Do not switch host projects mid-winter.

### Weekly checklist

- [ ] Before Dec 26: install F16Model.jl or AeroBenchVVPython; run one trim and one simulation
- [ ] Wk 1 (Dec 26): PySINDy and PyKoopman tutorials; read both contributing guides and open issues
- [ ] Wk 2 (Jan 2): choose the host project; open a first issue or claim a good-first-issue (Gate 1)
- [ ] Wk 3 (Jan 9): generate F-16 flight data with excitation inputs; first SINDy fits
- [ ] Wk 4 (Jan 16): first PR submitted
- [ ] Wk 5 (Jan 23): SINDy validation on held-out manoeuvres
- [ ] Wk 6 (Jan 30): EDMD with control on the F-16
- [ ] Wk 7 (Feb 6): neural ODE baseline in PyTorch (Gate 2)
- [ ] Wk 8 (Feb 13): MPC on each identified model; compare against MPC on the true model
- [ ] Wk 9 (Feb 20): robustness tests of each MPC under noise and model error; PR 2
- [ ] Wk 10 (Feb 27): final F-16 benchmark; PR 3
- [ ] Wk 11 (Mar 6): write-up, plots, upstream example notebooks
- [ ] Wk 12 (Mar 13): posts, CONTRIBUTIONS.md, tidy repos

## Contributing so maintainers notice

Maintainers remember people who make their project better with little review effort. Start small and in their style, then go deeper in the same place.

1. **Week 1: be a user first.** Run the tutorials, read open issues and the contributing guide, join the project's discussion channel.
2. **First PR: something they already asked for.** A labelled good-first-issue, a broken example, a missing test. Small and merged beats large and stalled.
3. **Second and third PRs: your domain.** An aero or control example notebook, a validation test against a known analytic solution, a documented edge case you found while using it.
4. **Open an issue before any large change.** Describe the problem and a proposed approach; ask whether they want it.
5. **Write about it.** A short post per merged contribution: the problem, what you changed, a plot. Link the PR.

Keep a CONTRIBUTIONS.md in your profile repo that lists every merged PR with one line each. It is the page a recruiter or developer will actually read.

## Sources

- [Linux Foundation: Newton contributed by Disney Research, Google DeepMind and NVIDIA, Sep 2025](https://www.linuxfoundation.org/press/linux-foundation-announces-contribution-of-newton-by-disney-research-google-deepmind-and-nvidia-to-accelerate-open-robot-learning)
- [NVIDIA: Newton 1.0 GA](https://developer.nvidia.com/blog/?p=113754)
- [MuJoCo changelog 3.5.0: MuJoCo Warp released](https://mujoco.readthedocs.io/en/3.5.0/_sources/changelog.rst.txt)
- [MuJoCo Playground](https://playground.mujoco.org/) and [GitHub](https://github.com/google-deepmind/mujoco_playground)
- [Genesis World 1.0 open-sourced, May 2026](https://app.dealroom.co/news/note/genesis-ai-open-sources-world-1-0-simulation-platform-for-robotics) and [GitHub](https://github.com/Genesis-Embodied-AI/genesis-world)
- [PySINDy on PyPI](https://pypi.org/project/PySINDy/)
- [PyKoopman](https://github.com/dynamicslab/pykoopman/)
- [Embedding Physics Priors in Robot Learning: A Survey, 2026](https://arxiv.org/pdf/2609.22319)
- [NeuralFoil paper](https://arxiv.org/abs/2503.16323v1)
- [AeroSandbox](https://pypi.org/project/aerosandbox)
- [ModelingToolkit.jl docs](https://docs.sciml.ai/ModelingToolkit/dev/) and [v11 release post](https://sciml.ai/news/2026/07/27/ModelingToolkitv11/index.html)
- [AeroBenchVVPython](https://github.com/stanleybak/AeroBenchVVPython)
- [f16-flight-dynamics (C++/Python)](https://github.imc.re/EthanJamesLew/f16-flight-dynamics)
- [F16Model.jl](https://www.github.com/isrlab/F16Model.jl)
