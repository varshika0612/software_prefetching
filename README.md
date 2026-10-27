# Adaptive Software Prefetching for Sparse Matrix Kernels

CS683 course project — checkpoint 1.

Sparse kernels (SpMV/SpMM) in CSR format read the dense operand through an
index array (`x[col_idx[j]]`), so accesses are irregular and hardware
prefetchers track them poorly. The state-of-the-art software prefetching
approach, [ASaP](https://github.com/kromancer/asap) (SC Workshops 2025),
inserts prefetches across row boundaries inside MLIR's sparse tensor dialect —
but uses one **fixed prefetch distance (45)** for every matrix.

This checkpoint studies whether that fixed distance is the right choice:
we reproduce the ASaP baselines and sweep the prefetch distance across
matrices with very different structures.

## What was done

- Built the ASaP artifact: patched LLVM/MLIR from
  [llvm-project@7211bf48a62b](https://github.com/llvm/llvm-project/tree/7211bf48a62b)
  + the two patches in the ASaP repo's `llvm-patches/`.
- Collected 8 SuiteSparse matrices spanning avg nnz/row from 2.4 to 45.2
  (fetched from the [SuiteSparse collection](https://sparse.tamu.edu)).
- Benchmarked SpMV with: no prefetching, and ASaP software prefetching at
  distances {4, 8, 16, 32, 45, 64, 96, 128}.
- Methodology: pinned core (`taskset -c 4`), performance governor,
  hugepage-backed buffers, 20 repetitions per config, mean and CV reported.

## Results

See [results/table_baseline_vs_pd45.md](results/table_baseline_vs_pd45.md)
for the baseline vs fixed-distance-45 comparison, and the figures:

- `results/sweep_per_matrix.png` — per-matrix distance sweeps
- `results/best_distance_vs_structure.png` — best distance vs avg nnz/row,
  and the cost of the fixed distance 45 per matrix

Key observations:

- No single prefetch distance wins across matrices: the best distance
  varies from 4 to 96 depending on the matrix.
- The fixed distance 45 is slower than no prefetching on 6 of 8 matrices
  (up to +38%), and only wins on the largest low-miss inputs.
- This motivates a cheap, profile-free adaptive rule (checkpoint 2).
