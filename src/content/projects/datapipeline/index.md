---
title: "ARO Lab Data Pipeline"
description: "Measuring spore morphology across roughly 4,000 microscopy frames with reusable Cellpose masks."
date: "May 30 2025"
demoURL: ""
repoURL: "https://github.com/Max-Ratcliff/AroProject"
---

![Data Extraction Pipeline](./image.png)

In the ARO Lab at UC Santa Cruz, I built a Python pipeline to measure spore area and eccentricity across roughly 4,000 time-lapse microscopy frames.

The pipeline reused a Cellpose mask to extract measurements across frames. That choice makes the position of each object important. If an object moves outside its original mask, the measurements can change even when its shape stays the same.
