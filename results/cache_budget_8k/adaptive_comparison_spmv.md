| Matrix | Configuration | Vector bytes | Budget bytes | Median (ms) | Std dev (ms) | Rule candidate | Selected pd | Actual -pd | Cache skipped | L2 misses | L3 misses | nnz/ms | Speedup |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|
| bcspwr10 | no-prefetch | 5300 | 8192 | 0.024000 | 0.003518 | - | - | - | - | unavailable | unavailable | 910083.33 | 1.000x |
| bcspwr10 | pd45 | 5300 | 8192 | 0.038500 | 0.004964 | - | - | - | - | unavailable | unavailable | 567324.68 | 0.623x |
| bcspwr10 | adaptive | 5300 | 8192 | 0.024000 | 0.003443 | 16 | - | no -pd | True | unavailable | unavailable | 910083.33 | 1.000x |
| ca-GrQc | no-prefetch | 4158 | 8192 | 0.056500 | 0.005613 | - | - | - | - | unavailable | unavailable | 475115.04 | 1.000x |
| ca-GrQc | pd45 | 4158 | 8192 | 0.067000 | 0.006156 | - | - | - | - | unavailable | unavailable | 400656.72 | 0.843x |
| ca-GrQc | adaptive | 4158 | 8192 | 0.058000 | 0.002481 | 16 | - | no -pd | True | unavailable | unavailable | 462827.59 | 0.974x |
| ex15 | no-prefetch | 6867 | 8192 | 0.060500 | 0.003347 | - | - | - | - | unavailable | unavailable | 1630925.62 | 1.000x |
| ex15 | pd45 | 6867 | 8192 | 0.071000 | 0.003613 | - | - | - | - | unavailable | unavailable | 1389732.39 | 0.852x |
| ex15 | adaptive | 6867 | 8192 | 0.058000 | 0.002703 | 45 | - | no -pd | True | unavailable | unavailable | 1701224.14 | 1.043x |
| n4c6-b13 | no-prefetch | 25605 | 8192 | 0.049000 | 0.004947 | - | - | - | - | unavailable | unavailable | 1800000.00 | 1.000x |
| n4c6-b13 | pd45 | 25605 | 8192 | 0.061000 | 0.002183 | - | - | - | - | unavailable | unavailable | 1445901.64 | 0.803x |
| n4c6-b13 | adaptive | 25605 | 8192 | 0.061500 | 0.029141 | 45 | 45 | 45 | False | unavailable | unavailable | 1434146.34 | 0.797x |
| ca-AstroPh | no-prefetch | 17903 | 8192 | 0.415500 | 0.068809 | - | - | - | - | unavailable | unavailable | 948120.34 | 1.000x |
| ca-AstroPh | pd45 | 17903 | 8192 | 0.413000 | 0.067175 | - | - | - | - | unavailable | unavailable | 953859.56 | 1.006x |
| ca-AstroPh | adaptive | 17903 | 8192 | 0.420500 | 0.036704 | 45 | 45 | 45 | False | unavailable | unavailable | 936846.61 | 0.988x |
| poisson3Da | no-prefetch | 13514 | 8192 | 0.231500 | 0.006053 | - | - | - | - | unavailable | unavailable | 1523809.94 | 1.000x |
| poisson3Da | pd45 | 13514 | 8192 | 0.291500 | 0.016804 | - | - | - | - | unavailable | unavailable | 1210161.23 | 0.794x |
| poisson3Da | adaptive | 13514 | 8192 | 0.290000 | 0.055801 | 64 | 64 | 64 | False | unavailable | unavailable | 1216420.69 | 0.798x |
| p2p-Gnutella31 | no-prefetch | 62586 | 8192 | 0.272500 | 0.012241 | - | - | - | - | unavailable | unavailable | 542722.94 | 1.000x |
| p2p-Gnutella31 | pd45 | 62586 | 8192 | 0.319500 | 0.013354 | - | - | - | - | unavailable | unavailable | 462885.76 | 0.853x |
| p2p-Gnutella31 | adaptive | 62586 | 8192 | 0.320500 | 0.195228 | 16 | 16 | 16 | False | unavailable | unavailable | 461441.50 | 0.850x |
| ex5 | no-prefetch | 6545 | 8192 | 0.173500 | 0.030454 | - | - | - | - | unavailable | unavailable | 1704207.49 | 1.000x |
| ex5 | pd45 | 6545 | 8192 | 0.197500 | 0.061830 | - | - | - | - | unavailable | unavailable | 1497113.92 | 0.878x |
| ex5 | adaptive | 6545 | 8192 | 0.170000 | 0.010984 | 64 | - | no -pd | True | unavailable | unavailable | 1739294.12 | 1.021x |

Speedup is no-prefetch median divided by the configuration median; values above 1 are faster.
Cache miss counts are blank in the source CSV when kernel-scoped performance counters were unavailable; they are not inferred.
