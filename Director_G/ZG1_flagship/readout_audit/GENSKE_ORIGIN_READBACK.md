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
