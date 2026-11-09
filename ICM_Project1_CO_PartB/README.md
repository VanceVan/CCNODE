# ICM Project 1 – Part B (Problem 1) for team repo `icm-physiome-project1`

Drop-in changes for the team repository (Part A by Gabby):

- `src/plot_abp_beats.m` – replaces the Problem 1 outline. Sun et al. (2009) Fig. 1-style plot of
  20 complete ABP pulses starting at the first onset at/after the requested time (10 h, 11 h), with
  onset (*), systolic peak, diastolic trough, end of systole by 0.3·√RR (x, feat col 9) and by
  minimum slope (o, feat col 11), jSQI-flagged pulses shaded, axis labels, legend and a title giving
  requested vs. actual start. Never bridges a gap; warns if it had to move to a later segment.
  Returns `[fig, info]`; also writes a vector PDF to `figure_folder` (PNG/FIG come from the run log).
- `tests/check_part_a.m` – replaces the "not implemented" assertion for Problem 1 with real checks,
  and uses Problem 3 (still an outline) for the failure-path test.
- `partB.patch` – the same changes (plus a README update) as a unified diff against the repo zip.

Tested in Octave 8.4 on synthetic ABP only (not patient data). Run in MATLAB with
`RUN_PROBLEM_1 = true` in `main_patient20.m` to produce the patient #20 figures.
