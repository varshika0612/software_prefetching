# Adaptive Software Prefetching for Sparse Matrix Kernels

**CS683 Course Project – Checkpoint 1**

## Overview

Sparse matrix operations like SpMV and SpMM use CSR format to store matrix data. One challenge with these operations is accessing the dense operand (vector or matrix).

The accesses are indirect, using column indices such as `x[col_idx[j]]`. Because these accesses are irregular, hardware prefetchers often struggle to predict which data will be needed next.

[ASaP](https://github.com/kromancer/asap), a software prefetching approach presented at SC Workshops 2025, addresses this by inserting prefetch instructions across row boundaries in MLIR's sparse tensor dialect.

However, ASaP uses the same prefetch distance (45) for every matrix, regardless of its structure.

In this checkpoint, I wanted to investigate whether this fixed distance is actually suitable for different matrices. I reproduced the ASaP baselines and experimented with different prefetch distances to see how the results change across matrices.

## What I Did

- Set up and built the ASaP artifact using patched LLVM/MLIR from [llvm-project](https://github.com/llvm/llvm-project/tree/7211bf48a62b), along with the two patches provided in the ASaP repository under `llvm-patches/`.
- Selected 8 matrices from the [SuiteSparse Matrix Collection](https://sparse.tamu.edu), covering different matrix structures and average non-zero elements per row (2.4 to 45.2).
- Ran SpMV benchmarks with the following configurations:
  - No prefetching (baseline).
  - ASaP software prefetching with distances: `4, 8, 16, 32, 45, 64, 96, 128`.
- Kept the benchmark setup consistent by pinning execution to core 4 (`taskset -c 4`), using the performance governor and hugepage-backed buffers.
- Ran each configuration 20 times and reported the mean execution time and coefficient of variation (CV).

## Results

The detailed results are available here:

- [Baseline vs. fixed distance 45](results/table_baseline_vs_pd45.md)
- `results/sweep_per_matrix.png` – Shows how different prefetch distances perform for each matrix.
- `results/best_distance_vs_structure.png` – Compares the best prefetch distance with average non-zeros per row and shows how fixed distance 45 performs across matrices.

### Key Observations

- There is no single prefetch distance that works best for every matrix. The best distance varied from 4 to 96 depending on the matrix.
- The default ASaP distance of 45 was slower than no prefetching on 6 out of 8 matrices, with slowdowns of up to 38%.
- Fixed distance 45 performed better only on the largest, low-miss inputs.

These results suggest that choosing a prefetch distance based on the matrix could be more useful than using the same fixed value everywhere.

## Next Step

This motivated the next checkpoint, where I worked on an adaptive prefetching approach.

The goal was to avoid unnecessary prefetching and select a suitable distance based on simple properties of the input matrix, without requiring a separate profiling run.
