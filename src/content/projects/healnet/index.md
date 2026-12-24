---
title: "HealNet Wound Stage Classification"
description: "Comparing wound stage predictions from photographs and RNA measurements in the ARO Lab."
date: "May 12 2026"
demoURL: ""
repoURL: ""
---

![HealNet confusion matrix](./confusion_matrix.png)

I trained a ResNet-50 to classify wound healing stages from photographs in the ARO Lab. I trained on images from four animals and evaluated on two held-out animals. The image classifier reached 90.2% test accuracy and 0.88 macro F1. These scores describe the image model alone. The project is paused.

![HealNet training metrics](./metrics.png)

### Comparing predictions

I compared the image classifier’s predictions with those of a separate classifier trained on RNA measurements. I matched multiple photographs to each RNA sample.

### Technical Notes

- Built in Python with PyTorch and torchvision.
- Uses modular datasets, augmentation, logging, checkpointing, and analysis scripts.
- Supports local training and GPU training through Google Colab.
- Produces experiment artifacts including `history.json`, metrics plots, confusion matrices, and healing-day error distributions.
