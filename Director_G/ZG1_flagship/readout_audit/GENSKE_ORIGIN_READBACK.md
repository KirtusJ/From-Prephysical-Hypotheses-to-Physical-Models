# Origin markers in the published electric-walk figure

This comparison uses the measured square markers in Genske et al., Fig. 2(a), and the archived predictions for the localized first-rail source at Φ=π/4. The authors describe a single atom initially localized with spin up. Their figure distinguishes the measured markers, an idealized theory shown as bars, and a decoherence-corrected theory shown as dashed lines. Only the marker centers were extracted. [Authors’ copy of the published paper](https://quantum-technologies.iap.uni-bonn.de/assets/pdf/SDT/genske-2013.pdf) · [Frozen simulation results](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/3ee025181e70c71bd3b92d006ba9c4a10b57636b/Director_G/ZG1_flagship/results/result.json)

| Tick | Measured origin marker, approximate | Ideal square | Count |
|---:|---:|---:|---:|
| 0 | 0.875 | 1.000 | 1.000 |
| 4 | 0.434 | 0.375 | 0.375 |
| 8 | 0.589 | 0.883 | 0.273 |
| 12 | 0.193 | 0.287 | 0.226 |
| 16 | 0.225 | 0.593 | 0.196 |

The tick-8 marker lies between the two ideal predictions. At tick 16 its distance to count is much smaller than its distance to ideal square. The tick-0 marker already differs from both initial model laws. These observations caution against a direct ideal-model fit; the article reports site retrieval around 90% and spin dephasing. No detector matrix, loss correction or effective source parameter has been inferred from these five points.

**Extraction.** The [reader](genske_origin_readback.py) checks the SHA-256 digest of the authors’ PDF, renders page 3 with Poppler at 420, 630 and 840 dpi, finds the centers of the 0 and 1 axis ticks in each subplot and reads the vertical midpoint of the colored fill of the origin marker. Across rasterizations the largest spread is 0.0028 at tick 16. This measures rasterization sensitivity only. The published error bars describe sampling uncertainty; the reader does not recover their counts, denominators or raw shot records. This is a figure-level comparison for the existing simulation. It establishes neither empirical adequacy nor a qualifying ZG2 T4 run.

## What the published sampling intervals permit

Figure 2(a) labels its error bars as marginal 68% Clopper–Pearson intervals. The PDF stores the marker and the two caps as separate vector paths, even where their strokes overlap. The [interval reader](genske_origin_intervals.py) uses the labeled 0, 0.5 and 1 tick marks of each individual panel and reads the centers of the horizontal cap strokes. The values below are rounded graphical readings. [Genske et al., Fig. 2(a)](https://quantum-technologies.iap.uni-bonn.de/assets/pdf/SDT/genske-2013.pdf)

| Tick | Lower cap | Marker | Upper cap |
|---:|---:|---:|---:|
| 0 | 0.8141 | 0.8750 | 0.9200 |
| 4 | 0.3808 | 0.4343 | 0.4894 |
| 8 | 0.5450 | 0.5882 | 0.6303 |
| 12 | 0.1513 | 0.1936 | 0.2432 |
| 16 | 0.1808 | 0.2245 | 0.2744 |

For the existing four-time check, the marker centers give 2.6576. Allowing each probability to range between its two printed caps gives a weighted sum from 2.1689 to 3.0745. The interval crosses the [ideal common-preparation ceiling](four_time_spectrum.py) of about 2.4659. Thus the center discrepancy survives the earlier graphical reading tolerance but loses a uniform separation when the published sampling bars are used. This calculation assigns no joint confidence level and does not establish that one common state fits all four intervals. The tick-eight marginal interval nevertheless lies entirely between the two predictions for the specified localized launch (70/256 and 226/256). An experimental test of T4 still needs independent preparation, readout and operation calibration.

To reproduce, run `python genske_origin_intervals.py PATH_TO_PDF` with PyMuPDF. The input digest is checked against the authors' PDF.

### A common preparation inside all five sampling bars

A single pure state propagated by the existing ideal step can reach the **five** printed marginal intervals simultaneously. Its origin probabilities at ticks 0, 4, 8, 12 and 16 are 64/77, 477/1232, 5637/9856, 69547/315392 and 681837/2523136, respectively. The [exact witness](genske_common_state.py) specifies seven nonzero amplitudes on five even sites, checks normalization after every tick and verifies strict inclusion even after rounding both endpoints inward to thousandths. Run `python genske_common_state.py` with standard Python.

The preparation was chosen using the plotted intervals. It has coherent tails and origin weight 64/77 before propagation. The film uses a sharp launch with origin weight one. This construction settles only simultaneous mathematical feasibility for the five origin reads under an ideal detector and fresh repetitions of the same input. The actual preparation, fit to the other measured sites, joint statistical coverage and experimental correspondence remain unresolved. ZG2's abandonment follows from its separate memory counterexample.
