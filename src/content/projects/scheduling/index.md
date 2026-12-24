---
title: "When eight threads finish at different times"
description: "Comparing static scheduling, a shared queue and two work-stealing strategies on the same C++ workload."
date: "December 10 2026"
---

The eight-thread static scheduler took 6.39 seconds. With the same eight threads, batched work stealing finished in 3.58 seconds. That comparison isolates the scheduling change from the benefit of adding cores.

### Where time went

In my parallel programming course at UC Santa Cruz, I implemented schedulers for 1,048,576 elements with uneven processing costs. Static scheduling gives each thread a fixed share of the indices. Equal shares can take different amounts of time.

A shared queue lets idle threads claim more work, but all threads compete for access. I tried a separate queue for each thread. When a worker ran out of work, it could take indices from another queue. In the batched version, one successful atomic compare-and-swap claimed up to 32 indices.

### Five runs per configuration

Each column gives elapsed seconds. The last column is the median.

| Schedule | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Median |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Static, 1 thread | 26.68 | 27.08 | 29.62 | 28.42 | 26.67 | 27.08 |
| Static, 8 threads | 6.01 | 6.56 | 6.53 | 6.39 | 5.97 | 6.39 |
| Shared queue, 8 threads | 17.37 | 14.34 | 19.02 | 17.93 | 15.19 | 17.37 |
| Work stealing, 8 threads | 5.42 | 6.44 | 5.91 | 5.49 | 5.68 | 5.68 |
| Batches of 32, 8 threads | 3.57 | 3.35 | 4.13 | 3.58 | 4.37 | 3.58 |

The shared queue was slower than static scheduling. The timings alone cannot separate contention from the cost of claiming each index. Comparing the two work-stealing variants suggests that the number of queue operations mattered for this workload.

The fastest configuration gave a 7.57-fold speedup over a single thread. That comparison combines parallelism and scheduling. Relative to static scheduling on eight threads, the median time fell by 44%.

[Download the recorded timings](/research/scheduling.csv). These are course measurements. I have omitted the assignment code.
