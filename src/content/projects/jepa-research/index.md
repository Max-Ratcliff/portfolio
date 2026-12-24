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

The implementation raised a second question. What if the two signals also differ in time? This [synthetic experiment](/projects/delay/) isolates that effect. It is a separate demonstration. The original project did not establish biological alignment.

### Credits

This research is a collaborative effort by:

- **Max Ratcliff**
- **Yul Hui Han**
- **Jacob Poschl**
