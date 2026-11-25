# Adaptive wrapper

This folder contains the CS683 adaptive policy and its ASaP launchers. It does
not include ASaP or the benchmark/plot-generation helpers. The wrappers use a
local ASaP checkout, defaulting to `../asap`; set `ASAP_ROOT` to use another
path. They use the matrix inputs already available to that checkout.

## Run

From the project root, for example:

```sh
ASAP_ROOT="$PWD/asap" \
PYTHONPATH=/opt/llvm/python_packages/mlir_core LLVM_PATH=/opt/llvm \
taskset -c 4 ./venv314/bin/python adaptive-wrapper/adaptive_spmv.py \
--cache-budget-bytes 32768 --check-output --matrix-format csr \
benchmark --repetitions 20 SuiteSparse p2p-Gnutella31
```

ASaP's huge-page buffer setup may require `sudo -A`. For SpMM, run
`adaptive_spmm.py` and pass the desired dense width with `-k` (for example,
`-k 4`). The wrapper prints the decision and final ASaP argument vector.

## Decision rule

SpMV uses these unchanged candidate thresholds:

| Average nnz per row | Distance |
|---:|---:|
| ≤ 10.23 | 16 |
| > 10.23 and ≤ 24.05 | 45 |
| > 24.05 | 64 |

Prefetching is skipped when the estimated dense operand size is less than or
equal to the cache budget. Otherwise the selected candidate is passed to ASaP
with `-pd`. The default budget is 50% of detected L2; set
`--cache-budget-bytes` to override it. SpMM currently reuses the SpMV-derived
rule and is experimental.
