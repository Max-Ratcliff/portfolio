---
title: "Conv VAE Weather Model"
description: "Reconstructing masked atmospheric fields and testing recursive forecasts."
date: "March 21 2025"
demoURL: ""
repoURL: "https://github.com/Max-Ratcliff/Classes/tree/main/25winter/am160"
---

My scientific machine learning project used geopotential height fields from 1979 through 1985. I held out 1985 for testing.

![visualization of geopotential height data](./visualized_data.png)

### Reconstruction

I trained a convolutional variational autoencoder to reconstruct a field after randomly masking grid points. I increased the masked fraction from 30% to 60% and then 90% before fine-tuning on complete fields. The encoder compressed each field into 128 dimensions.

![denoising example](./reconstruction_comparison20250320-223912.png)

### Forecasting

I used a conditional model to predict future states, then fed predictions back into the model for rollouts of up to 48 hours. Reconstruction and forecasting answer different questions. A reconstruction can use observations from the same time step. A forecast must predict a later field.

![autoregressive example](./SCR-20250428-nvzv.png)

![MSE Loss](./autoregressive_mse_20250321-061452.png)
