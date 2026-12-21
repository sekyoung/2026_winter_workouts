# TCLab labs

Each lab names the workbook module it applies. Keep a short log in `data/notes.md`: date, room temperature, what you ran, what you saw.

## Weeks 1–2: 30-minute labs (16:00–16:30)

The thermal time constant is a few minutes, so a 20-minute test runs in the background while you read or answer questions. Start the run first, then think.

### L01 Sat Jan 2: first contact
- Set up (README). Run `tclab.diagnose()`.
- Blink the LED: `lab.LED(100)`. Read `lab.T1`, `lab.T2` ten times, 1 s apart: what is the noise and the quantization step?
- Heater 1 at 50 % for 5 minutes, watch T1 and T2. Switch it off.
- **Check yourself:** Why does T2 rise a little when only heater 1 is on? What does that mean for a one-heater model?

### L02 Mon Jan 4: step test
- Let the kit cool to room temperature (T1 within 1 °C of T2 and of its value 5 minutes ago).
- `python run_experiment.py step --q1 50 --minutes 20 --out data/step_q1_50.csv`
- Plot T1 and Q1. Read off by eye: gain K (ΔT / ΔQ), time to 63 % (≈ τ), dead time θ.
- **Check yourself:** Why must the kit start at steady state for a step test?

### L03 Tue Jan 5: FOPDT by least squares (M02, M04)
- In `t01_system_id/exercises.py`: `fopdt_step`, `arx1_regressors`, `fit_arx1`, `arx1_to_fopdt`, `simulate_arx1`. Run `pytest t01_system_id`.
- Fit `data/step_q1_50.csv` with delay fixed at your L02 estimate. Compare K, τ, θ with your by-eye values.
- **Check yourself:** Why does a = exp(−Δt/τ)? What breaks if you sample every 10 s instead of 1 s?

### L04 Wed Jan 6: dead-time scan and the simulator
- `nrmse_fit`, `fit_fopdt`. Fit the real step test, then run the same step on the simulator (`--sim --speedup 30`) and fit that.
- **Check yourself:** Why rank delays by free-run simulation fit and not by one-step residual?

### L05 Thu Jan 7: validation data with PRBS (M04 excitation)
- `python run_experiment.py prbs --minutes 20 --seed 1 --out data/prbs_q1.csv` (start at room temperature).
- While it runs: `central_diff`, `simulate_energy_balance`, `fit_energy_balance`.
- **Check yourself:** What does a PRBS excite that a single step does not?

### L06 Fri Jan 8: SINDy on logged data (M06)
- `moving_average`, then PySINDy on the step data with library [1, T1, Q1] (polynomial degree 1) and input `u=Q1`. Compare its coefficients with `fit_energy_balance`.
- Try degree 2: which extra terms survive thresholding? Is there physics behind them (radiation goes as T⁴)?
- **Check yourself:** Why smooth before differentiating, and what does too much smoothing do to τ?

### L07 Sat Jan 9: validate everything
- Use the models from the step test to predict `data/prbs_q1.csv` (free run). Report `nrmse_fit` for ARX/FOPDT, energy balance and SINDy in a small table in `data/notes.md`, with one plot.
- Commit the data, notes and plot through a PR (G07 flow).

## Weeks 3–12: one hour a day (15:30–16:30)

See the table in the [README](README.md). Each block gets its own module folder (T02–T05) with notes, exercises and tests before it starts. Until then, the first day of each block is: read the matching chapter of the [Notre Dame TCLab notes](https://ndcbe.github.io/controls/tclab/00.00-tclab.html) and write down three questions.
