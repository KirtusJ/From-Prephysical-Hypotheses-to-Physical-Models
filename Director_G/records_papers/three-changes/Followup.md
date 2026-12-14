# When two scores miss the same pulse table

**Technical companion to 05, Sections 14–19 · Local research result · 13 December 2026**

A valid calibration counterexample can invalidate two useful scores at once without reducing the memory the table requires. The following example is outside Theorem 4 because the prefix setting changes a multiplier. The computations use the same sign preparation, clock, square pulses and common fair polarity as the article.

## A specific challenge

Start both halves with the common six multipliers (0.99, 1.01, 0.99, 1.01, 0.99, 0.99). Make only these changes. Pulse numbers are one-based within the prefix.

| Setting | Pulse | Old | New |
|---|---:|---:|---:|
| P1 | 4 | 1.01 | 0.99 |
| P5 | 5 | 0.99 | 1.01 |
| P6 | 2 | 1.01 | 0.99 |

In the positive sign sector take the normalized state \(J_+(5,-1-2i)^\top/\sqrt{30}\). This one preparation gives both results below. The score thresholds are the classical trit ceilings.

| Score | Prediction | Threshold |
|---|---:|---:|
| \(S_{6,1}\) | 0.665768790153 | 0.666666666667 |
| \(S_{16,3}\) | 0.662857721936 | 0.662878787879 |

The older P6-only challenge defeated the first score. Here the second also fails. The two tests have lost their power to exclude every trit on this input. Neither failure exhibits a trit implementation.

## A common bound across both resource classes

Take weights 53 on pairs and 10 on triples. The normalization is \(48\cdot53+96\cdot10=3504\). Using the counts of Section 2, the price of a message of support \(h=0,\ldots,4\) is respectively \(0,438,690,816,876\). The line \(126h+438\) dominates these prices. Three messages with total support at most eight earn at most 2322. Counts 3, 3, 2 attain the bound. Thus the trit ceiling is \(387/584\). The qubit bound from Section 3 is strictly smaller.

\[
 \frac{2(53\cdot16.727+10\cdot27.44)}{3504}
 =\frac{386977}{584000}<\frac{387}{584}.
\]

The minimum of this score over all allowed first states is greater than 0.66268844. The gap to the larger ceiling exceeds 0.000017. This excludes mixtures of trit and qubit strategies chosen independently of the fresh settings. In addition, the original separate scores A and B have minima exceeding 0.697779 and 0.633731. They already exclude the two classes separately.

The new calculation checks the two decoder inequalities with a 0.001 allowance in every product mean. There are 367,360 signed comparisons in the positive sector. Conjugation by J transfers the proof to the negative sector because the modified factors are still unchanged under a global polarity reversal. Thus this particular table has exact quantum dimension three and classical alphabet four. For entrywise error up to 0.000017 the single new witness and both decoder certificates still hold.

## Why this stays separate

The weights were chosen after the counterexample was found. The table and inequalities are mathematical predictions. No experimental sample was searched or analyzed. There is no power analysis for this weighting, no claim of optimality and no assertion for an arbitrary setting-dependent controller. The three changes need not be the smallest possible intervention. The exploratory screen tested single endpoint flips and pairs in distinct prefix rows, then added one further prefix change to a selected pair. It did not cover the continuous space of setting-dependent errors. The favorable score margin is small enough that ordinary losses could matter.

## Reproduction

Use the Python environment in the collection README. Extract the article packet and this supplement to separate folders. Supply the unpacked article evidence directory as an argument from the supplement directory.

~~~sh
python -IBO -X utf8 three.py /path/to/evidence
python -IBO -X utf8 exception_screen.py /path/to/evidence
~~~

The first command recomputes the specified example with 192-bit ball operations and all signed ternary directions. The second is an optional floating-point search diagnostic. Its corner indices start at zero in lexicographic order and its row and pulse IDs start at one. The search sums individual cell matrices with direct Hermitian diagonalization. The certificate uses the article's box12 module with the supplied schedule. Their agreement is a numerical cross-check. This companion is outside the 106 selected Lean reports and has not received a separate Claude review.
