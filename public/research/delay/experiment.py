# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.2.6", "matplotlib==3.10.3"]
# ///
"""Synthetic lag recovery. Run with uv run experiment.py in an empty directory.
Generated with OpenAI Codex for Max Ratcliff's research portfolio.
"""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

N, MAX, REPEATS = 512, 16, 40
LAGS = np.arange(MAX + 1)
DELAYS = (0, 2, 4, 6, 8, 10, 12, 14, 16, 20)


def process(rng):
    # Stationary unit-variance AR(1).
    z = rng.normal(size=N + max(DELAYS))
    for i in range(1, len(z)):
        z[i] = .8 * z[i-1] + .6 * z[i]
    return z


def sample(seed, split, delay, independent):
    rng = np.random.default_rng([seed, split])
    z, unrelated = process(rng), process(rng)
    source = unrelated if independent else z
    # The same innovations and measurement noise are reused across delays.
    x = z[max(DELAYS):, None] * [1., -.5, .25] + .65 * rng.normal(size=(N, 3))
    y = source[max(DELAYS)-delay:max(DELAYS)-delay+N, None] * [.2, .75, -1.] + .65 * rng.normal(size=(N, 3))
    return x, y


def pair(data, lag):
    x, y = data
    return x[:N-MAX], y[lag:lag+N-MAX]


def fit(x, y):
    # Thin QR supplies orthonormal bases for each centered view.
    qx, rx = np.linalg.qr(x - x.mean(axis=0))
    qy, ry = np.linalg.qr(y - y.mean(axis=0))
    u, _, vt = np.linalg.svd(qx.T @ qy)
    return np.linalg.solve(rx, u[:, 0]), np.linalg.solve(ry, vt[0])


def score(pairing, weights):
    a, b = weights
    x, y = pairing
    return np.corrcoef(x @ a, y @ b)[0, 1]


def trial(seed, delay, null=False):
    # Generate enough history for the out-of-range delay without wrapping.
    train, valid, test = [sample(seed, i, delay, null) for i in range(3)]
    fits = [fit(*pair(train, k)) for k in LAGS]
    validation = [score(pair(valid, k), fits[k]) for k in LAGS]
    best = int(np.argmax(validation))
    return (seed, delay, int(null), best, validation[best],
            score(pair(test, 0), fits[0]), score(pair(test, best), fits[best]))


def run():
    rows = [trial(seed, d) for d in DELAYS for seed in range(REPEATS)]
    rows.extend(trial(seed, 0, True) for seed in range(REPEATS))
    with Path("trials.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow("seed,delay,independent,chosen_lag,validation_r,zero_r,selected_r".split(","))
        writer.writerows(rows)
    t = np.array(rows)
    fig, ax = plt.subplots(figsize=(8, 4.65), layout="constrained")
    for col, color, marker, label in [(5, "#ae4516", "s", "Same time"),
                                       (6, "#005e78", "o", "Lag selected on validation data")]:
        values = t[:len(DELAYS)*REPEATS, col].reshape(len(DELAYS), REPEATS)
        lo, med, hi = np.percentile(values, [10, 50, 90], axis=1)
        pos = np.array(DELAYS) + (-.11 if col == 5 else .11)
        ax.errorbar(pos, med, yerr=[med-lo, hi-med], color=color, fmt=marker,
                    markersize=6, capsize=3, label=label)
    ax.axhline(0, color="#777777", lw=1)
    ax.axvline(17, color="#546572", lw=1, linestyle="--")
    ax.text(17.3, .79, "Outside\nsearch", color="#485867")
    ax.set(xticks=DELAYS, ylim=(-.4, 1), xlim=(-1, 21), xlabel="True delay (samples)",
           ylabel="Test correlation")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower left", frameon=False, ncol=2, fontsize=9)
    ax.set_title("Median and 10th to 90th percentiles across 40 simulations", loc="left", pad=12)
    fig.savefig("delay.png", dpi=190)
    for d in DELAYS:
        a = t[(t[:, 1] == d) & (t[:, 2] == 0)]
        print(d, (a[:, 3] == d).sum(), np.median(a[:, 5:], axis=0).round(3))
    print("Independent control, validation and test", np.median(t[-REPEATS:, [4, 6]], axis=0).round(3))


if __name__ == "__main__":
    run()
