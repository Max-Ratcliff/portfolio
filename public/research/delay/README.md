# Measuring alignment under a known delay

[Read the experiment](https://ratcliff.cc/projects/delay/)

Run `uv run --python 3.12 experiment.py` in a scratch directory containing the script. It writes `trials.csv` and `delay.png` in the current directory. The script specifies the package versions and seeds. Floating-point results can vary slightly across platforms.

Each row records a seed, injected delay, independent-process flag, validation-selected lag, winning validation correlation, and test correlations at zero and selected lag. Split IDs 0, 1 and 2 generate independent train, validation and test trajectories. At delay d, observation Y at t+d measures the same latent state as X at t. No sequence wraps.

The script uses a thin QR decomposition and a singular value decomposition to solve for one canonical pair per lag. The raw observations have three channels per sensor and full-rank noise. Singular designs would need separate treatment.

OpenAI Codex generated and ran this synthetic demonstration. No private data or model weights are needed.
