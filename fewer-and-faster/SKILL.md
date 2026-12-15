---
name: fewer-and-faster
description: Improve application performance by measuring operation counts and durations, reducing unnecessary work, and speeding up what remains. Use for slow requests, background jobs, database access, or service calls, or when asked to apply John Nunemaker's Fewer and Faster method.
metadata:
  version: "0.1.0"
---

# Fewer and Faster

Measure the work, change the work, and measure again. Choose a specific request, job, or workflow whose performance matters to the user.

## Measure

Establish the current baseline and an explicit improvement target before optimizing. Measure both the volume and duration of requests or jobs, then the count and duration of their SQL queries, Redis commands, HTTP requests, RPCs, and other expensive operations. Attribute those operations to their caller and resource: which job writes which table, for example.

Use existing traces, profilers, and benchmarks. If evidence is missing, instrument the selected path or prepare a reproducible measurement; code inspection alone gives hypotheses, not measured gains. Do not start production load tests merely because optimization was requested.

## Improve

Choose the change with the strongest measured case. It may reduce frequency, duration, or both:

- **Fewer:** remove redundant calls, batch lookups, fix N+1 access, deduplicate work, or reuse a result where its lifetime permits.
- **Faster:** inspect the slow operation's query plan, algorithm, payload, serialization, or I/O. Optimize the demonstrated cost rather than rewriting the system around a guess.

Keep required behavior intact. For caching or batching, check freshness, authorization boundaries, ordering, and failure semantics. Skipping required work is not a performance improvement.

## Verify and repeat

Rerun the same workload and relevant correctness checks. Keep dataset, concurrency, environment, and cache state comparable; report sample size and variability. Compare end-to-end latency, including the relevant tail percentile, alongside operation counts and durations. Summed overlapping spans are not elapsed request time; parallelism may lower latency while increasing resource pressure. Check errors and resource use before accepting the change.

Report the baseline, intervention, after-measurement, correctness result, and remaining gap. Distinguish measured improvements from untested proposals. Stop optimizing when the agreed goal is met. Keep measurement in place and revisit when performance misses the target. If measurement is blocked, state what is missing rather than claiming success.

Adapted from John Nunemaker's [Fewer and Faster](https://www.johnnunemaker.com/fewer-and-faster/). The measurement-comparability and correctness checks are implementation guidance added for agent use.
