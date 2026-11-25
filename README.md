# Adaptive Software Prefetching for Sparse Matrix Kernels

CS683 course project — Checkpoint 2.

The report PDF is available as [683_report (1).pdf](<./683_report (1).pdf>).

This project evaluates an adaptive wrapper for ASaP's sparse matrix-vector
(SpMV) and sparse matrix-matrix (SpMM) drivers. The wrapper skips software
prefetching when the dense operand fits within a configured cache budget; when
it does not fit, it selects a prefetch distance from the matrix's average
nonzeros per row.

## Repository contents

- [`adaptive-wrapper/`](adaptive-wrapper/): adaptive policy, SpMV and SpMM
  launchers, and the default cache configuration.
- [`results/`](results/): preserved measurements, summaries, comparison tables,
  and plots, including the three cache-budget sensitivity runs.

The benchmark and plot-generation helper scripts are intentionally not part of
this submission. ASaP and LLVM/MLIR are separate dependencies and are not
vendored in this repository. The wrappers use the local ASaP checkout at
`asap/` by default; set `ASAP_ROOT` if it is in another location. The project
uses the already available SuiteSparse inputs and does not download matrices.

## Adaptive policy

The SpMV candidate distance is selected by average nonzeros per row:

| Average nonzeros per row | Candidate distance |
|---:|---:|
| ≤ 10.23 | 16 |
| > 10.23 and ≤ 24.05 | 45 |
| > 24.05 | 64 |

The wrapper estimates the dense operand size as `columns * element_size` for
SpMV and `columns * width * element_size` for SpMM. If that size is less than
or equal to the cache budget, it invokes ASaP without `-pd`. Otherwise, it
passes the selected candidate using `-pd`. The SpMM distance uses the
SpMV-derived rule and remains experimental because no SpMM-specific distance
sweep was used to calibrate it.

The default configuration uses 50% of the L2 cache detected for the current
CPU affinity. It can be overridden with `--cache-budget-bytes` or by editing
[`adaptive-wrapper/adaptive_prefetch_config.json`](adaptive-wrapper/adaptive_prefetch_config.json).

## Requirements and running

Use Ubuntu/Linux with the ASaP checkout and its patched LLVM/MLIR build. The
reported environment was Ubuntu on an Intel Core i7-1360P, with runs pinned
to CPU 4. It used the ASaP artifact built against
[llvm-project commit `7211bf48a62b`](https://github.com/llvm/llvm-project/tree/7211bf48a62b)
and the two patches in ASaP's `llvm-patches/` directory. Follow the
[ASaP build instructions](https://github.com/kromancer/asap) to prepare that
checkout. ASaP's huge-page buffer setup may require elevated privileges.

From the project root, an example correctness-checked SpMV run at a 32-KiB
budget is:

```sh
sudo -A env ASAP_ROOT="$PWD/asap" \
  PYTHONPATH=/opt/llvm/python_packages/mlir_core LLVM_PATH=/opt/llvm \
  taskset -c 4 ./venv314/bin/python adaptive-wrapper/adaptive_spmv.py \
  --cache-budget-bytes 32768 --check-output --matrix-format csr \
  benchmark --repetitions 20 SuiteSparse p2p-Gnutella31
```

The SpMM wrapper is [`adaptive_spmm.py`](adaptive-wrapper/adaptive_spmm.py);
pass `-k 4` for width four. Omit `ASAP_ROOT` when the ASaP checkout is in the
default `asap/` directory. The wrapper prints the decision and final ASaP
invocation arguments, making it possible to verify whether `-pd` was actually
passed.

## Cache-budget sensitivity results

The experiment compared no-prefetch, fixed `pd45`, and adaptive prefetch on
`bcspwr10`, `ca-GrQc`, `ex15`, `n4c6-b13`, `ca-AstroPh`, `poisson3Da`,
`p2p-Gnutella31`, and `ex5`, with CPU 4, 20 repetitions, and correctness
checking. For these binary inputs, the dense vector uses one byte per column.

| Cache budget | Adaptive skipped | Adaptive enabled; actual distance passed |
|---|---:|---|
| 640 KiB | 8 matrices | none |
| 32 KiB | 7 matrices | `p2p-Gnutella31` (`pd16`) |
| 8 KiB | 4 matrices | `n4c6-b13` (`pd45`), `ca-AstroPh` (`pd45`), `poisson3Da` (`pd64`), `p2p-Gnutella31` (`pd16`) |

Speedup is the no-prefetch median divided by the configuration median; values
below 1 indicate slower execution.

| Budget | Matrix | Adaptive vs no-prefetch | Adaptive vs fixed `pd45` |
|---|---|---:|---:|
| 32 KiB | `p2p-Gnutella31` | 0.866x | 0.989x |
| 8 KiB | `n4c6-b13` | 0.797x | 0.992x |
| 8 KiB | `ca-AstroPh` | 0.988x | 0.982x |
| 8 KiB | `poisson3Da` | 0.798x | 1.005x |
| 8 KiB | `p2p-Gnutella31` | 0.850x | 0.997x |

Adaptive prefetching did not show a reliable performance improvement. Every
enabled case was slower than no-prefetch; the 1.005x comparison with `pd45` for
`poisson3Da` is marginal and not evidence of a consistent gain. At 640 KiB all
runs skipped prefetching, so those timings do not evaluate the distance policy.

Raw timings, summary CSVs, tables, and per-budget plots are in
[`results/cache_budget_640k/`](results/cache_budget_640k/),
[`results/cache_budget_32k/`](results/cache_budget_32k/), and
[`results/cache_budget_8k/`](results/cache_budget_8k/). The
[combined summary](results/cache_budget_combined_summary.md),
[combined CSV](results/cache_budget_combined_summary.csv), and
[combined plot](results/cache_budget_sensitivity_spmv.png) compare all three
budgets.

L2/L3 cache-miss counters were unavailable because of host permissions. The
budget values are sensitivity settings, not measured cache capacities. The
policy was evaluated on eight matrices, and the SpMM mapping is not calibrated
for SpMM workloads.
