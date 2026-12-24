---
title: "MEDIDA for Epidemiology"
description: "First-author research paper extending interpretable model-error discovery to epidemic models and COVID-19 data."
date: "December 14 2026"
demoURL: ""
repoURL: "https://github.com/Max-Ratcliff/AM170B-Medida-Epidemiology"
---

![Global one-step prediction improvement across training countries](./global_nearly_universal_choropleth.png)

I am first author on this paper, with Alexander Spetzler, Matteo Tasso, Alejandro Munoz, and Anirudh Raja as coauthors. All five of us contributed to the project during my AM 170B mathematical modeling course. The other coauthors stopped working on it in April 2026, and I have led the continued analysis, writing, and revisions since then to prepare the manuscript for submission.

We applied MEDIDA, which stands for Model Error Discovery with Interpretability and Data Assimilation, to synthetic epidemic models and historical COVID-19 data.

The original MEDIDA paper validated the method on a chaotic physics system. Our question was whether sparse, interpretable model-error discovery could transfer to epidemiological compartment models.

### Research Question

Can MEDIDA recover missing or inaccurate terms in epidemiological models and improve prediction?

We built an imperfect model, estimated one-step model error, regressed that error against a sparse feature library, and added the discovered correction back into the model. The COVID-19 case study uses historical Our World in Data records and converts reported cases into approximate SIR compartments.

### Validation Work

We reproduced MEDIDA on the Kuramoto-Sivashinsky PDE before moving to five synthetic epidemic benchmarks: SIR with missing recovery structure, SEIR, SIRS with waning immunity, SIRD with disease-induced mortality, and saturating incidence.

![Kuramoto-Sivashinsky reconstruction](./ks_spacetime_triptych.png)

Under noise-free conditions MEDIDA recovered the missing terms, with tendency-error improvements of 170x to 1676x. Under 0.3% Gaussian observation noise, tendency-error gains remained 4.8x to 21.1x and coefficient-error gains 2.0x to 16.6x.

### COVID Case Study

The COVID analysis trained on 48 sovereign OWID countries and evaluated single-country fits for Italy, Sweden, and India. Pooled MEDIDA reduced one-step prediction residuals relative to an early-growth SIR baseline at 171 of 175 eligible held-out locations (97.7%). The global model also removed the negative overshoot produced by rolling forward India's single-country fit.

![Italy epidemic curve and prediction residuals](./italy_epidemic_curve_residuals.png)

Free-running 1-, 7-, and 14-day rollout benchmarks show the main limitation. Enforcing RK4 integration, mass-conserving fluxes, and boundary constraints cut 14-day median RMSE from 804.1 to 412.3 per 100k and eliminated negative compartments, but the resulting autonomous global polynomial showed no statistically significant difference from a constant fitted SIR model at 14 days and trailed a recent-transmission baseline. Real COVID-19 data is driven by policy and variant forcing that an autonomous correction does not capture, so the paper frames the COVID results as a diagnostic of where one-step residual fitting stops working, not as a forecasting claim.

### Draft

You can read the current draft here (last updated December 14, 2026): [MEDIDA for Epidemics](/projects/medida-epidemiology/MEDIDA_for_Epidemics.pdf).

### Technical Notes

- Implemented in Python with reusable MEDIDA modules and command-line analysis scripts.
- Generated synthetic recovery experiments, country-level COVID analyses, cross-country transfer sweeps, and 5-fold rollout benchmarks.
- Used Matplotlib's headless backend so experiments run from terminal sessions and write outputs reproducibly.
