---
title: "Neuromorphic Computing Research (JEPA)"
description: "Testing how a predictive teacher shapes the representations learned by a spiking neural network."
date: "Jan 10 2026"
demoURL: ""
repoURL: ""
---

I implemented a canonical correlation loss to compare two learned representations. I worked with a LeJEPA teacher and spiking networks in snnTorch during my winter 2026 research project at UC Santa Cruz.

### Why correlation?

Two networks can encode the same information along different axes. A direct coordinate comparison can penalize that difference. Canonical correlation analysis finds linear combinations of the two representations that vary together.

### How I implemented the loss

I centered each batch of features and computed the covariance matrices for the two networks. Directions with very little variance can become unstable during whitening. I added a small diagonal term to each covariance matrix and set a lower bound on its eigenvalues before taking inverse square roots.

I then computed the singular values of the whitened cross-covariance matrix. The loss was the negative sum of those values. We tracked their mean during training. We did not establish whether the loss improved downstream performance.

### Credits

This research is a collaborative effort by:

- **Max Ratcliff**
- **Yul Hui Han**
- **Jacob Poschl**
