---
title: "What a time delay hides in two noisy signals"
description: "A reproducible test of canonical correlation with delayed measurements, a limited search window and an independent control."
date: "December 23 2026"
repoURL: "https://github.com/Max-Ratcliff/portfolio/tree/main/public/research/delay"
---

At a delay of eight samples, two sensors measuring the same process had a median test correlation of **0.061** when paired by timestamp. Selecting a time offset on separate validation data raised it to **0.766**.

This synthetic experiment asks a narrow question about representation learning. If two instruments record a process at different times, how much shared structure can a linear comparison recover?

![At zero delay the two methods agree. With a delay of 16 samples the selected offset gives a median correlation of 0.763. At 20 samples it drops to 0.275.](/research/delay/delay.png)

Each point summarizes 40 seeds. Vertical lines span the 10th to 90th percentiles across seeds. The small horizontal offsets separate overlapping symbols.

### What the two sensors see

A hidden scalar follows a stationary autoregressive process with coefficient 0.8 and unit variance. Each sensor records three different linear measurements of that process, plus independent Gaussian noise with standard deviation 0.65. The second sensor observes an earlier state. Even a perfect algorithm cannot remove all the measurement noise.

### Keep the test sequence out of the search

For each seed, generate independent training, validation and test sequences of 512 samples each. Use the same random draws across delays for paired comparisons.

1. Fit canonical correlation analysis separately for each candidate lag from 0 through 16. Each fit uses 496 pairs and learns one linear projection per sensor.
2. Choose the lag whose projections give the highest Pearson correlation on the validation sequence.
3. Freeze the lag and both projections. Measure their correlation on the test sequence and compare it with the zero-lag fit.

| True delay in samples | Same-time test correlation | Selected-lag test correlation |
| ---: | ---: | ---: |
| 0 | 0.760 | 0.760 |
| 2 | 0.463 | 0.764 |
| 4 | 0.279 | 0.765 |
| 6 | 0.158 | 0.766 |
| 8 | 0.061 | 0.766 |
| 10 | 0.025 | 0.765 |
| 12 | 0.001 | 0.762 |
| 14 | 0.001 | 0.764 |
| 16 | 0.013 | 0.763 |
| 20 | 0.024 | 0.275 |

### Two ways to misread the result

**The delay can exceed the search window.** The procedure recovered the true lag for every tested delay inside the window across all 40 seeds. At 20 samples it could only find a partial match. Temporal autocorrelation leaves some similarity even when the lag is wrong.

**Searching can reward noise.** When each sensor observed an independent process, the median winning validation correlation was 0.079. On fresh test sequences the median fell to 0.004.

This example assumes a constant delay and a shared linear signal. It cannot establish a biological delay, validate a neural network or show that searching over lags helps on real data.

### Reproduce the figure

Download the [Python script](/research/delay/experiment.py) and run `uv run --python 3.12 experiment.py` in a fresh directory. The script specifies its NumPy and Matplotlib versions and writes the figure and 440 trial records. Compare with the [published results](/research/delay/trials.csv).

OpenAI Codex generated and ran this synthetic demonstration for the portfolio. It uses no lab or mission data.
