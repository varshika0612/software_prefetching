| Budget (bytes) | Matrix | Avg nnz/row | Vector bytes | Candidate | Skipped | Actual -pd | Adaptive vs no-prefetch | Adaptive vs pd45 |
|---:|---|---:|---:|---:|---|---|---:|---:|
| 655360 | bcspwr10 | 4.1211 | 5300 | 16 | true | no -pd | 1.042x | 1.250x |
| 655360 | ca-GrQc | 6.4560 | 4158 | 16 | true | no -pd | 1.378x | 1.567x |
| 655360 | ex15 | 14.3689 | 6867 | 45 | true | no -pd | 0.821x | 1.062x |
| 655360 | n4c6-b13 | 14.0000 | 25605 | 45 | true | no -pd | 0.980x | 1.324x |
| 655360 | ca-AstroPh | 22.0044 | 17903 | 45 | true | no -pd | 0.960x | 0.963x |
| 655360 | poisson3Da | 26.1034 | 13514 | 64 | true | no -pd | 0.900x | 1.142x |
| 655360 | p2p-Gnutella31 | 2.3630 | 62586 | 16 | true | no -pd | 1.014x | 1.178x |
| 655360 | ex5 | 45.1765 | 6545 | 64 | true | no -pd | 1.016x | 1.175x |
| 32768 | bcspwr10 | 4.1211 | 5300 | 16 | true | no -pd | 1.250x | 1.542x |
| 32768 | ca-GrQc | 6.4560 | 4158 | 16 | true | no -pd | 1.009x | 1.170x |
| 32768 | ex15 | 14.3689 | 6867 | 45 | true | no -pd | 1.000x | 1.316x |
| 32768 | n4c6-b13 | 14.0000 | 25605 | 45 | true | no -pd | 1.033x | 1.385x |
| 32768 | ca-AstroPh | 22.0044 | 17903 | 45 | true | no -pd | 0.998x | 0.987x |
| 32768 | poisson3Da | 26.1034 | 13514 | 64 | true | no -pd | 1.013x | 1.299x |
| 32768 | p2p-Gnutella31 | 2.3630 | 62586 | 16 | false | 16 | 0.866x | 0.989x |
| 32768 | ex5 | 45.1765 | 6545 | 64 | true | no -pd | 1.062x | 1.249x |
| 8192 | bcspwr10 | 4.1211 | 5300 | 16 | true | no -pd | 1.000x | 1.604x |
| 8192 | ca-GrQc | 6.4560 | 4158 | 16 | true | no -pd | 0.974x | 1.155x |
| 8192 | ex15 | 14.3689 | 6867 | 45 | true | no -pd | 1.043x | 1.224x |
| 8192 | n4c6-b13 | 14.0000 | 25605 | 45 | false | 45 | 0.797x | 0.992x |
| 8192 | ca-AstroPh | 22.0044 | 17903 | 45 | false | 45 | 0.988x | 0.982x |
| 8192 | poisson3Da | 26.1034 | 13514 | 64 | false | 64 | 0.798x | 1.005x |
| 8192 | p2p-Gnutella31 | 2.3630 | 62586 | 16 | false | 16 | 0.850x | 0.997x |
| 8192 | ex5 | 45.1765 | 6545 | 64 | true | no -pd | 1.021x | 1.162x |

Adaptive vs no-prefetch is no-prefetch median / adaptive median. Adaptive vs pd45 is pd45 median / adaptive median; values above 1 are faster.
