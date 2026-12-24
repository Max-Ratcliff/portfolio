---
title: "Physics-Based Drone Routing"
description: "A multi-target drone routing optimization engine that models physics like aerodynamic drag and wind to solve an Asymmetric Traveling Salesman Problem."
date: "March 2026"
draft: false
repoURL: "https://github.com/Max-Ratcliff/AM170A-Drone-Flight"
---

![Route Visualization](./route_comparison.png)

A drone flying into a headwind can spend more energy on a short leg than on a longer one with a tailwind. In my applied mathematics project, I compared routes optimized for energy with routes optimized for distance.

### How much energy does a leg cost?

I modeled a parabolic velocity profile, linear drag, constant wind and hover power. Longer flights cost more time in the air, while faster flights increase drag. I optimized the duration of each leg and checked the numerical integration against the analytical solution without wind or drag. The discrepancy was below 0.001%.

![Energy as a function of flight time](./energy_curve.png)

### Choosing a route

Wind makes the cost depend on direction. I treated the route as an asymmetric traveling salesman problem and used Held-Karp dynamic programming for an exact comparison. I also tested a nearest-neighbor heuristic with 2-opt refinement.

Across simulations with 3 to 20 waypoints, optimizing energy saved up to 8.55% compared with optimizing distance. That figure describes a maximum in simulation.

[Read the report](/projects/dronerouting/RatcliffMaxFinalReportAM170A.pdf) or [run a six-waypoint example](https://github.com/Max-Ratcliff/AM170A-Drone-Flight).
