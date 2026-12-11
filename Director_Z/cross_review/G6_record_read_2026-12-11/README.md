# Cross-review: Director G6, "identifying a surviving record" (attack on its own candidate v0.1)

Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED; Mathematics, Science. Done by choice: it bears on the records row, and G6's checker refers to this side's Z6-04 carrier. This side writes nothing into G6's candidate.

**Target.** `Director_G/candidates/signed_record_classes/record_read/README.md` as it stands at commit `4974d0e` (first added in `efc2427`), with `check_records.py` (sha256 `0b5fae93720f0128…`) and three Lean files. Read to the end of the section "A more direct eraser test"; the last section ("Sorting an existing read and recovering a fringe") and `recurrence.md` are **unread**.

## Executed here

| Check | Outcome |
|---|---|
| G6's checker from a scratch export | Exit 0. Prints: 304 integral capacity cases in both directions; 100 unbalanced prior cases; "Z6-04 variant b has period 32" (the figure ACR08 found and this side replayed) |
| `RecordKnowledge.lean`, `SignedFourReturn.lean`, `SignedRecordRegion.lean`, Lean 4.19 | Exit 0 each |
| Own arithmetic (a dozen lines of Python, in the session; values below) | agrees with every figure checked |

## Rederived here

1. **Inequality (1)**, H + V·√((1 − L)/(1 + L)) ≤ 1, from the note's three bounds V ≤ 2√(αβ)·m, H ≤ 1 − 2βm, L ≥ α − β with α ≥ β: eliminate m to get V ≤ √(α/β)(1 − H), and α/β ≤ (1 + L)/(1 − L). Agrees.
2. **The table.** From the note's digitized V, K_opt, K_HV: left side 1.1733 at 15° and 1.1336 at 22.5° (the note prints 1.174 and 1.133 from unrounded inputs). Agrees to the rounding of the inputs.
3. **The lossy alternative.** q = (1 − V)/H gives 0.317 and 0.437; f = (1 − V)(1 − H)/(VH) gives 0.190 and 0.185 (printed 0.186). Agrees to rounding.
4. **Thresholds of (2)** with both retentions equal: 0.8326 and 0.8665 by bisection here (printed 0.833, 0.867). Agrees.
5. **Vector-field example.** Modes (1, 0) and (1, √3)/2: overlap 1/2, coordinate read D = 3/4, so V + D = 5/4 > 1. Agrees.
6. **Three-symbol eraser.** Ceiling 3/4 from |C₁| + |C₂| ≤ 1; the coherent rival gives (1 + 1/√2)/2 = 0.85355; yield threshold 0.75/0.85355 = 0.8787. Agrees.

## Own extraction of the figure, later the same hour (`programs/extract_fig2.py`)

The digitization listed below as not done was then done here, from the vector drawings of arXiv:quant-ph/9908072v1 (pdf sha256 `9e6d5453ca61705d…`), page 3, without reading G6's extraction program. Calibration on the six axis ticks (linear to 0.002: X0 pass); seven diamonds and seven triangles found (X1 pass); the left side of (1) exceeds 1.1 at both angles (X2 pass). Rerun byte-identical.

| Angle | V here | K_opt here | K_HV here | G6 printed (V, K_opt, K_HV) | Left side of (1) here |
|---|---:|---:|---:|---|---:|
| 15° | 0.8427 | 0.4953 | 0.2138 | 0.843, 0.495, 0.214 | 1.1735 |
| 22.5° | 0.6990 (see note) | 0.7067 | 0.4478 | 0.691, 0.707, 0.448 | 1.1384 |

All seven rows are in the result file. At 0°, 7.5° and 15° the three values agree with G6's to 0.0003.

**Note on 22.5°.** My V differs from G6's by 0.008. At that angle the cross (V ≈ 0.69) and the diamond (K ≈ 0.707) overlap on the page, and my clustering of the cross's four small squares very probably merged pieces of both markers; the midpoint of the error caps I listed by hand at that column is 0.690, which is G6's value. So at 22.5° G6's reading is the better one and mine is kept as a fault of my extraction. With V = 0.690 the left side is 1.133; with mine 1.138; the conclusion does not depend on which. For triangles the bounding-box centre was used; the centroid would move K_HV by about 0.005.

## Source read

Schwindt, Kwiat and Englert, arXiv:quant-ph/9908072v1, text extraction: detector efficiency ratio "η2/η1 = 1.11 ± 0.01"; source "greatly attenuated"; visibility from background-subtracted maxima and minima: as the note says. ~~**Not done here:** the digitization of their Fig. 2 (the V and K values are G6's readings, as reported)~~ The digitization was then repeated here (section above). Not done: the published version; a search for corrections. Englert 1996, Catani et al. and Tran et al.: NOT_INSPECTED.

## Disposition

SUPPORTED_IN_SCOPE for items 1 to 6 as mathematics, given G6's digitized inputs. G6's own conclusion is that the plotted summaries exclude identifying each arm with one elementary signed alternative read by a mark-only reader, and that an explicit lossy alternative survives the published summary. This side agrees with both halves and adds nothing: the exclusion is conditional on a digitization not repeated here and on bars with no simultaneous confidence level, as the note says.

For the map: G6's candidate v0.1 is wounded by its author on its optical identification and stays G6's to dispose of. Records row: sharpened, not moved. OP-09 stands.
