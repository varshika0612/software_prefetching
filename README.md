# Adaptive Software Prefetching for Sparse Matrix Kernels

**CS683 Course Project – Checkpoint 2**

The report for this checkpoint is available here: [683_report (1).pdf](./683_report%20(1).pdf).

## Overview

In this checkpoint, I worked on making ASaP's software prefetching approach more adaptive for sparse matrix operations.

The project focuses on SpMV (sparse matrix-vector multiplication) and SpMM (sparse matrix-matrix multiplication), both using CSR format.

The main idea is to avoid using the same prefetch distance for every matrix.

I implemented an adaptive wrapper on top of the existing ASaP SpMV and SpMM drivers. The wrapper makes two decisions:

- **Whether to prefetch:** It checks whether the dense operand fits within a given cache budget. If it fits, prefetching is skipped.
- **How far ahead to prefetch:** If the operand does not fit, the wrapper selects a prefetch distance based on the average number of non-zeros per row.

The goal was to see whether these simple rules could improve performance compared to no-prefetching and ASaP's default fixed distance of 45.

## Repository Contents

- [`adaptive-wrapper/`](adaptive-wrapper/): Contains the adaptive policy, SpMV and SpMM launchers, and the default cache configuration.
- [`results/`](results/): Contains the benchmark measurements, summaries, comparison tables and plots, including results for all three cache-budget settings.

The benchmark and plotting helper scripts are not included in this submission.

ASaP and LLVM/MLIR are separate dependencies and are not included in this repository. By default, the wrappers look for the ASaP checkout in `asap/`. If it is located somewhere else, you can set `ASAP_ROOT` to its path.

The project uses the SuiteSparse inputs that are already available locally. It does not download matrices automatically.

## Adaptive Policy

The wrapper first checks the average number of non-zeros per row to choose a candidate prefetch distance for SpMV.

| Average non-zeros per row | Prefetch distance |
|---:|---:|
| ≤ 10.23 | 16 |
| > 10.23 and ≤ 24.05 | 45 |
| > 24.05 | 64 |

It then checks the size of the dense operand.

- For SpMV, the estimated size is `columns * element_size`.
- For SpMM, the estimated size is `columns * width * element_size`.

If the estimated size is less than or equal to the configured cache budget, the wrapper skips prefetching and runs ASaP without `-pd`.

Otherwise, it passes the selected distance using `-pd`.

For SpMM, I reused the distance-selection rule developed for SpMV. This is still experimental because I did not perform a separate prefetch-distance sweep to find the best SpMM distances.

### Cache Configuration

By default, the wrapper uses 50% of the L2 cache detected for the current CPU affinity.

The cache budget can be changed using `--cache-budget-bytes` or by editing [`adaptive-wrapper/adaptive_prefetch_config.json`](adaptive-wrapper/adaptive_prefetch_config.json).

## Requirements and Running

The project was tested on Ubuntu/Linux with the ASaP checkout and its patched LLVM/MLIR build.

The experimental setup used:

- Intel Core i7-1360P
- Benchmarks pinned to CPU 4
- 20 repetitions per configuration
- The ASaP artifact built using [llvm-project commit `7211bf48a62b`](https://github.com/llvm/llvm-project/tree/7211bf48a62b)
- The two patches available in ASaP's `llvm-patches/` directory

Follow the [ASaP build instructions](https://github.com/kromancer/asap) to prepare the required environment.

ASaP's huge-page buffer setup may require elevated privileges.

### Example: Running SpMV

From the project root, the following command runs SpMV with a 32 KiB cache budget and output correctness checking:

```sh
sudo -A env ASAP_ROOT="$PWD/asap" \
  PYTHONPATH=/opt/llvm/python_packages/mlir_core LLVM_PATH=/opt/llvm \
  taskset -c 4 ./venv314/bin/python adaptive-wrapper/adaptive_spmv.py \
  --cache-budget-bytes 32768 --check-output --matrix-format csr \
  benchmark --repetitions 20 SuiteSparse p2p-Gnutella31
```

### Running SpMM

The SpMM wrapper is available at [`adaptive-wrapper/adaptive_spmm.py`](adaptive-wrapper/adaptive_spmm.py).

For example, use `-k 4` to run with a dense width of four.

If ASaP is already located in the default `asap/` directory, you can omit `ASAP_ROOT`.

The wrapper prints its decision and the final ASaP command-line arguments. This makes it easier to check whether prefetching was skipped or whether `-pd` was passed.

## Cache-Budget Sensitivity Results

I evaluated the adaptive policy using 8 SuiteSparse matrices:

`bcspwr10`, `ca-GrQc`, `ex15`, `n4c6-b13`, `ca-AstroPh`, `poisson3Da`, `p2p-Gnutella31` and `ex5`.

The experiments compared three configurations:

- No prefetching
- Fixed prefetch distance 45
- Adaptive prefetching

All runs used CPU 4, 20 repetitions and correctness checking.

For these binary inputs, the dense vector uses one byte per column.

### Prefetching Decisions

The following table shows how the adaptive wrapper behaved under different cache budgets.

| Cache budget | Matrices skipped | Matrices using prefetching |
|---|---:|---|
| 640 KiB | 8 | None |
| 32 KiB | 7 | `p2p-Gnutella31` (`pd16`) |
| 8 KiB | 4 | `n4c6-b13` (`pd45`), `ca-AstroPh` (`pd45`), `poisson3Da` (`pd64`), `p2p-Gnutella31` (`pd16`) |

### Performance Results

Speedup is calculated as:

`No-prefetch median time / Configuration median time`

A value below 1 means the configuration was slower than no-prefetching.

| Budget | Matrix | Adaptive vs no-prefetch | Adaptive vs fixed `pd45` |
|---|---|---:|---:|
| 32 KiB | `p2p-Gnutella31` | 0.866x | 0.989x |
| 8 KiB | `n4c6-b13` | 0.797x | 0.992x |
| 8 KiB | `ca-AstroPh` | 0.988x | 0.982x |
| 8 KiB | `poisson3Da` | 0.798x | 1.005x |
| 8 KiB | `p2p-Gnutella31` | 0.850x | 0.997x |

### Observations

The results did not show a reliable performance improvement from adaptive prefetching.

- Every case where adaptive prefetching was enabled was slower than no-prefetching.
- The `1.005x` result for `poisson3Da` against fixed `pd45` is only a marginal improvement and does not indicate a consistent performance gain.
- At 640 KiB, all matrices skipped prefetching. Therefore, those runs show the effect of the skip rule, but do not really test the distance-selection policy.
- Reducing the cache budget enabled prefetching for more matrices, but this did not translate into better performance.

Overall, the wrapper makes decisions according to the implemented rules, but the current policy still needs improvement.

## Limitations and Future Work

There are a few limitations in the current implementation and evaluation:

- The evaluation covers only 8 matrices, so the results may not represent a wider range of sparse matrix structures.
- Average non-zeros per row alone may not capture the complete memory access pattern. Features such as column spread could also be useful.
- The cache-based skip rule only compares the estimated dense operand size with a configured budget. It does not account for all the other data competing for cache space.
- L2/L3 cache-miss counters were unavailable because of host permissions, so the evaluation mainly relies on execution time.
- The cache-budget values are sensitivity settings, not measurements of actual available cache capacity.
- The SpMM policy reuses the SpMV distance-selection rule and has not been independently calibrated.

For future work, I would like to test larger matrices, especially those with working sets bigger than the 18 MB LLC, explore column spread as an additional feature, and develop a separate adaptive policy for SpMM.

The main takeaway from this checkpoint is that implementing an adaptive decision is not enough by itself. The policy also needs to understand the memory access behaviour of the matrix well enough to make decisions that actually improve performance.
