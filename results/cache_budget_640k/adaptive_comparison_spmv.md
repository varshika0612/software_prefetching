| Matrix | Configuration | Vector bytes | Budget bytes | Median (ms) | Std dev (ms) | Rule candidate | Selected pd | Actual -pd | Cache skipped | L2 misses | L3 misses | nnz/ms | Speedup |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---:|
| bcspwr10 | no-prefetch | 5300 | 655360 | 0.025000 | 0.003395 | - | - | - | - | unavailable | unavailable | 873680.00 | 1.000x |
| bcspwr10 | pd45 | 5300 | 655360 | 0.030000 | 0.004717 | - | - | - | - | unavailable | unavailable | 728066.67 | 0.833x |
| bcspwr10 | adaptive | 5300 | 655360 | 0.024000 | 0.002277 | 16 | - | no -pd | True | unavailable | unavailable | 910083.33 | 1.042x |
| ca-GrQc | no-prefetch | 4158 | 655360 | 0.062000 | 0.014707 | - | - | - | - | unavailable | unavailable | 432967.74 | 1.000x |
| ca-GrQc | pd45 | 4158 | 655360 | 0.070500 | 0.031897 | - | - | - | - | unavailable | unavailable | 380765.96 | 0.879x |
| ca-GrQc | adaptive | 4158 | 655360 | 0.045000 | 0.005486 | 16 | - | no -pd | True | unavailable | unavailable | 596533.33 | 1.378x |
| ex15 | no-prefetch | 6867 | 655360 | 0.059500 | 0.006368 | - | - | - | - | unavailable | unavailable | 1658336.13 | 1.000x |
| ex15 | pd45 | 6867 | 655360 | 0.077000 | 0.009741 | - | - | - | - | unavailable | unavailable | 1281441.56 | 0.773x |
| ex15 | adaptive | 6867 | 655360 | 0.072500 | 0.021565 | 45 | - | no -pd | True | unavailable | unavailable | 1360979.31 | 0.821x |
| n4c6-b13 | no-prefetch | 25605 | 655360 | 0.050000 | 0.009731 | - | - | - | - | unavailable | unavailable | 1764000.00 | 1.000x |
| n4c6-b13 | pd45 | 25605 | 655360 | 0.067500 | 0.008035 | - | - | - | - | unavailable | unavailable | 1306666.67 | 0.741x |
| n4c6-b13 | adaptive | 25605 | 655360 | 0.051000 | 0.016834 | 45 | - | no -pd | True | unavailable | unavailable | 1729411.76 | 0.980x |
| ca-AstroPh | no-prefetch | 17903 | 655360 | 0.419500 | 0.016843 | - | - | - | - | unavailable | unavailable | 939079.86 | 1.000x |
| ca-AstroPh | pd45 | 17903 | 655360 | 0.421000 | 0.103566 | - | - | - | - | unavailable | unavailable | 935733.97 | 0.996x |
| ca-AstroPh | adaptive | 17903 | 655360 | 0.437000 | 0.089926 | 45 | - | no -pd | True | unavailable | unavailable | 901473.68 | 0.960x |
| poisson3Da | no-prefetch | 13514 | 655360 | 0.221500 | 0.010264 | - | - | - | - | unavailable | unavailable | 1592604.97 | 1.000x |
| poisson3Da | pd45 | 13514 | 655360 | 0.281000 | 0.041174 | - | - | - | - | unavailable | unavailable | 1255380.78 | 0.788x |
| poisson3Da | adaptive | 13514 | 655360 | 0.246000 | 0.051471 | 64 | - | no -pd | True | unavailable | unavailable | 1433991.87 | 0.900x |
| p2p-Gnutella31 | no-prefetch | 62586 | 655360 | 0.259499 | 0.010703 | - | - | - | - | unavailable | unavailable | 569912.47 | 1.000x |
| p2p-Gnutella31 | pd45 | 62586 | 655360 | 0.301500 | 0.021332 | - | - | - | - | unavailable | unavailable | 490520.73 | 0.861x |
| p2p-Gnutella31 | adaptive | 62586 | 655360 | 0.256000 | 0.010169 | 16 | - | no -pd | True | unavailable | unavailable | 577703.12 | 1.014x |
| ex5 | no-prefetch | 6545 | 655360 | 0.160000 | 0.006460 | - | - | - | - | unavailable | unavailable | 1848000.00 | 1.000x |
| ex5 | pd45 | 6545 | 655360 | 0.185000 | 0.006977 | - | - | - | - | unavailable | unavailable | 1598270.27 | 0.865x |
| ex5 | adaptive | 6545 | 655360 | 0.157500 | 0.005704 | 64 | - | no -pd | True | unavailable | unavailable | 1877333.33 | 1.016x |

Speedup is no-prefetch median divided by the configuration median; values above 1 are faster.
Cache miss counts are blank in the source CSV when kernel-scoped performance counters were unavailable; they are not inferred.
