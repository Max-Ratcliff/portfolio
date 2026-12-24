---
title: "Classwork"
description: "Selected coursework in computer engineering and applied mathematics at UC Santa Cruz."
date: "September 20 2023"
demoURL: ""
repoURL: "https://github.com/max-ratcliff/Classes"
---

Selected assignments and research projects from my courses at UC Santa Cruz, organized by quarter.

## Fall 2026

### CSE 113 · Parallel programming

For one of our C++ assignments I split an array evenly among eight threads. Some elements took much longer to process than others, so some threads finished while others still had a lot of work left. I gave each thread its own queue and let it steal 32 indices at a time when it ran out.

I ran each version five times. With eight threads, taking 32 indices at a time cut the median runtime from 6.39 seconds to 3.58 seconds.

| Scheduling method | Median runtime |
| :--- | ---: |
| Static assignment | 6.39 s |
| One shared queue | 17.37 s |
| Work stealing, one index at a time | 5.68 s |
| Work stealing, 32 indices at a time | 3.58 s |

## Spring 2026

### CSE 100
Logic design and introductory Verilog.

### AM 170B
Research-project-based mathematical modeling course. I first-authored the [MEDIDA for Epidemiology](/projects/medida-epidemiology) paper, applying interpretable model-error discovery to synthetic epidemic models and historical COVID-19 data.

### CSE 150
Introduction to computer networks.

## Winter 2026

### CMPM 118-02

In my [neuromorphic computing research](/projects/jepa-research/), I implemented a canonical correlation loss to compare representations in two neural networks.

### CSE 120 (no projects)

Computer Architecture. Study of the hardware-software interface, focusing on CPU design, pipelining, and memory hierarchy.

### AM 170A

Mathematical Modeling 1. Building and solving models for real-world problems in physics, biology, and engineering using Matlab and Python. For my final project, I developed a [Physics-Based Drone Routing](/projects/dronerouting) optimization engine that models aerodynamics and wind to solve an Asymmetric Traveling Salesman Problem.

### AM 147

Computational Methods and Applications. Modeling complex natural systems using dynamical systems theory.

## Fall 2025

### AM114 (no projects)

Study of discrete dynamical systems, including chaos, limit cycles, and bifurcations.

### CSE140

Introduction to Artificial Intelligence. Focused on search algorithms and basic ML principles. (projects pushed to git soon)

### CMPM 118

Intro to Undergraduate Research in Artificial Intelligence. Developed an end-to-end [hybrid neural network chess engine](/projects/chessbot) using Minimax search and a ResNet-based evaluator.

### PHYS5C (no projects)

Intro to electricity and magnetism.

## Spring 2025

### CSE 130

Principles of Computer Systems Design, learning about computer systems design, including operating systems, networking, and distributed systems. Currently building a multithreaded HTTP server in C

### CSE 107 (no projects)

Intro to Statistics and Probability, learning about probability theory, random variables, and statistical inference.

### AM 198F

Independent study with Dr Marcella Gomez on ML fundamentals. In following quarters, I dropped the formal course due to credit limit requirements but am continuing to work with the lab.

## Winter 2025

### CSE 101

Intro to Data Structures and Algorithms, learned about basic algorithms and data structures, including sorting algorithms, searching algorithms, and graph algorithms. Implemented a variety of algorithms in C and C++.

### AM 112 (no projects)

Intro to PDEs, learned about the heat equation, wave equation, and Laplace equation. Learned about Fourier series and Fourier transforms.

### AM 160

Intro to Scientific Machine Learning, learned about machine learning principles and how to apply them to scientific problems. Implemented a variety of ML algorithms and model architectures in Python. Explored the use of ML in scientific computing and data analysis, and practices real world applications of ML in scientific fields, including hybrid physics engines, and ML for chaotic systems like weather forecasting.

### AM 198F (no projects yet)

Independent study with Dr Marcella Gomez on ML fundamentals for undergraduate research

## Fall 2024

### PHYS 5A (no projects)

Intro to Physics, mechanics.

### AM 129

Intro to Scientific Computing, learned about numerical methods for solving ODEs and PDEs, including finite difference methods, Runge-Kutta methods, and spectral methods. Learned how to apply Scientific comupting principles in Fortran, Python and C, to a variety of disciplines including physics, and biology.

### AM 100 (no projects)

More Vector Calculus, Complex Analysis, and Fourier Analysis.

### AM 198F (no projects)

Independent study with Dr Marcella Gomez on ML fundamentals for undergraduate research

## Spring 2024

### CSE 13s

Intro to C programming, learned about basic C syntax and data structures, including arrays, structs, linked lists, hashmaps, and graphs.

### AM 20 (no projects)

Intro to ODEs, learned about first and second order ODEs, Laplace transforms, and systems of ODEs.

### MUSC 11A (no projects)

Gen Ed class, Intro to Western Classical Music

### AM 30 (no projects)

Calculus 3, learned about multivariable calculus, including partial derivatives, multiple integrals, and vector calculus.

## Winter 2024

### CSE 30 (no projects)

Intro to python

### CSE 16 (no projects)

Discrete Mathematics, learned about logic, set theory, counting principles, and graph theory.

### ECON 1 (no projects)

Gen Ed class on microeconomics

## Fall 2023

### Crown 1A (no projects)

college 101 class to get acclimated to UC and the style of college classes, Focused on Ethical questions regarding technology

### AM 10 (no projects)

Intro to Linear Algebra, focused on matrix operations and applications of linear algebra to computer science.

### CSE 12

Intro to Computer Architecture and Assembly, learned about basic computer architecture in digital wires, then learned how to program in RISCV assembly.
