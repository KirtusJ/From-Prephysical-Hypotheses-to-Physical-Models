# Reproducible checks

From this directory run the following with Python 3.11 or later. No network, repository state, random seed or private input enters the calculations.

~~~sh
python -IBO exact.py
~~~

Compare the decoded output with [exact.json](exact.json). The explicit checks remain active in optimized Python. The rational program checks matrix moments and interpolation derivatives on nine node sets, the alternative reproducing identity, the Green recurrence at four strip widths, every near-neighbor patch coefficient for six different sizes, a vacuum control, a time calibration, a reflection failure and a spectrally invisible extension. These finite checks are separate from the [proofs](../Visibility.md).

## Exact ambiguity at finitely many times

For observations at times $0,1,\ldots,n$ take nodes $x_i=2^{-i}$ for $i=1,\ldots,n+2$ and weights $a_i=1/\prod_{j\ne i}(x_i-x_j)$. The top coefficient in Lagrange interpolation of $x^m$ gives $\sum_i a_i x_i^m=0$ for $m\le n$ and 1 for $m=n+1$. Positive and negative parts have equal mass. Normalize them as two laws on energies $i\log 2$. The positive part has a level at $\log 2$, the negative part starts at $2\log 2$, and the first $n+1$ readings are exactly equal. For $n=3$ the hidden weight is $1/135$ and the next reading differs by $7/49152$.

This tests exact observations at a fixed finite set of times. The all-time-window lower bound in Theorem 1 has different quantifiers. In particular, a finite number of exact samples cannot be substituted for a whole interval at zero error.

## Switching check

Run the following with NumPy and SciPy available.

~~~sh
python -IBO switch.py
~~~

The output [switch.json](switch.json) records a deterministic floating-point cross-check. The reference run used NumPy 2.5.5 and SciPy 1.18.1. Each row diagonalizes the transition matrices and integrates the posterior against independent conditional standard normals. The integration truncates at 12 standard deviations and checks the midpoint against its independent transition formula. The largest parameter makes the raw smallest probabilities underflow in binary64. Log normalization preserves the order-one transitions and the conditioned posterior calculation avoids dividing by the rare mass. Printed values of 1 or 0 may involve rounding. Compare numerical rows to absolute tolerance $10^{-8}$. This is a diagnostic, with no rigorous quadrature enclosure. The [analytical argument](../Switch.md) establishes the exponential loss independently.
