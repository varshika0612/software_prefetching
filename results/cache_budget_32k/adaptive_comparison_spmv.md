| Matrix | Configuration | Vector bytes | Budget bytes | Median (ms) | Std dev (ms) | Rule candidate | Selected pd | Actual -pd | Cache skipped | L2 misses | L3 misses | nnz/ms | Speedup |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|
| bcspwr10 | no-prefetch | 5300 | 32768 | 0.030000 | 0.006270 | - | - | - | - | unavailable | unavailable | 728066.67 | 1.000x |
| bcspwr10 | pd45 | 5300 | 32768 | 0.037000 | 0.002149 | - | - | - | - | unavailable | unavailable | 590324.32 | 0.811x |
| bcspwr10 | adaptive | 5300 | 32768 | 0.024000 | 0.002936 | 16 | - | no -pd | True | unavailable | unavailable | 910083.33 | 1.250x |
| ca-GrQc | no-prefetch | 4158 | 32768 | 0.056500 | 0.003477 | - | - | - | - | unavailable | unavailable | 475115.04 | 1.000x |
| ca-GrQc | pd45 | 4158 | 32768 | 0.065500 | 0.003154 | - | - | - | - | unavailable | unavailable | 409835.19 | 0.863x |
| ca-GrQc | adaptive | 4158 | 32768 | 0.056000 | 0.002645 | 16 | - | no -pd | True | unavailable | unavailable | 479357.14 | 1.009x |
| ex15 | no-prefetch | 6867 | 32768 | 0.057000 | 0.002023 | - | - | - | - | unavailable | unavailable | 1731070.18 | 1.000x |
| ex15 | pd45 | 6867 | 32768 | 0.075000 | 0.004582 | - | - | - | - | unavailable | unavailable | 1315613.33 | 0.760x |
| ex15 | adaptive | 6867 | 32768 | 0.057000 | 0.003592 | 45 | - | no -pd | True | unavailable | unavailable | 1731070.18 | 1.000x |
| n4c6-b13 | no-prefetch | 25605 | 32768 | 0.047000 | 0.002417 | - | - | - | - | unavailable | unavailable | 1876595.74 | 1.000x |
| n4c6-b13 | pd45 | 25605 | 32768 | 0.063000 | 0.207364 | - | - | - | - | unavailable | unavailable | 1400000.00 | 0.746x |
| n4c6-b13 | adaptive | 25605 | 32768 | 0.045500 | 0.002007 | 45 | - | no -pd | True | unavailable | unavailable | 1938461.54 | 1.033x |
| ca-AstroPh | no-prefetch | 17903 | 32768 | 0.417000 | 0.035949 | - | - | - | - | unavailable | unavailable | 944709.83 | 1.000x |
| ca-AstroPh | pd45 | 17903 | 32768 | 0.412500 | 0.071615 | - | - | - | - | unavailable | unavailable | 955015.76 | 1.011x |
| ca-AstroPh | adaptive | 17903 | 32768 | 0.418000 | 0.032567 | 45 | - | no -pd | True | unavailable | unavailable | 942449.76 | 0.998x |
| poisson3Da | no-prefetch | 13514 | 32768 | 0.228500 | 0.007946 | - | - | - | - | unavailable | unavailable | 1543816.19 | 1.000x |
| poisson3Da | pd45 | 13514 | 32768 | 0.293000 | 0.011654 | - | - | - | - | unavailable | unavailable | 1203965.87 | 0.780x |
| poisson3Da | adaptive | 13514 | 32768 | 0.225500 | 0.019903 | 64 | - | no -pd | True | unavailable | unavailable | 1564354.77 | 1.013x |
| p2p-Gnutella31 | no-prefetch | 62586 | 32768 | 0.274500 | 0.010932 | - | - | - | - | unavailable | unavailable | 538768.67 | 1.000x |
| p2p-Gnutella31 | pd45 | 62586 | 32768 | 0.313500 | 0.010110 | - | - | - | - | unavailable | unavailable | 471744.82 | 0.876x |
| p2p-Gnutella31 | adaptive | 62586 | 32768 | 0.317000 | 0.012458 | 16 | 16 | 16 | False | unavailable | unavailable | 466536.28 | 0.866x |
| ex5 | no-prefetch | 6545 | 32768 | 0.179500 | 0.042434 | - | - | - | - | unavailable | unavailable | 1647242.34 | 1.000x |
| ex5 | pd45 | 6545 | 32768 | 0.211000 | 0.075523 | - | - | - | - | unavailable | unavailable | 1401327.01 | 0.851x |
| ex5 | adaptive | 6545 | 32768 | 0.169000 | 0.019047 | 64 | - | no -pd | True | unavailable | unavailable | 1749585.80 | 1.062x |

Speedup is no-prefetch median divided by the configuration median; values above 1 are faster.
Cache miss counts are blank in the source CSV when kernel-scoped performance counters were unavailable; they are not inferred.
