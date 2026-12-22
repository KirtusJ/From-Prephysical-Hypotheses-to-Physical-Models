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

## Ball arithmetic

With python-flint 0.9.0 installed, run

~~~sh
python -IBO intervals.py
~~~

The [recorded balls](intervals.json) enclose the quantities evaluated by that script. All comparisons must be decidable at the stated precision. Use overlapping output balls for cross-platform comparisons. At each $L$ the grid computation uses $192+\lfloor3L/2\rfloor$ bits. The summands alternate and can be exponentially larger than their sum. Ordinary machine precision is insufficient at large $L$.

For [the window theorem](../Visibility.md) the evaluation uses $T=\Delta=1$ and $a=b=1/2$. Put $Q_m=\prod_{i=1}^m\coth(ih/2)$, with $Q_0=1$. The reflected grid gives $|c_j|=2t_j Q_{N-j} Q_{N+j-1}/\coth((2j-1)h/2)$. The sign is $(-1)^{j-1}$. Direct products check this shortcut at the three smallest settings. At every $0\le v\le\operatorname{arcosh}(L+1)$ the finite reflected grid has at least $m=N-\lceil\operatorname{arcosh}(L+1)/h+1/2\rceil$ points on either side, whose ordered distances are at most $h,2h,\ldots,mh$. Consequently $|B|\le Q_m^{-2}$ for the lower construction. The code adds the two upper bounds for the normalizer rather than evaluating a maximum with possible interval overlap. The reported lower and upper quantities bound the supremum, with the raw upper estimate recorded even if it exceeds the elementary probability bound of one. Their finite separation can be wide. No asymptotic claim is inferred from the finite rows.

The other rows check [Dirichlet thresholds and the SU(2) circle](../Calibration.md). The Gaussian test requires both $\rho<1/2$ and a positive formal margin. A positive fourth power by itself is unsafe. The wrong-single-link column is an intentional adverse control.

## Lattice and spectral tests

Run **python -IBO lattice.py**. [The output](lattice.json) includes four free boxes (side, plaquettes, rank, trace deficit), the number of faces touched and maximum repetition under dissemination, axial and smeared Gaussian covariances, and a one-link SU(2) check. Full column rank is witnessed by elimination modulo two. The three-dimensional Gauss–Legendre integral uses the positive octant with scaled coordinates up to 75 and orders 76 and 124. Axial values through 16 steps are compared with a separate Schwinger-parameter integral using scaled modified Bessel functions. This follows by inserting the Laplace integral of the inverse lattice Laplacian symbol and integrating each momentum component. The SU(2) rows give $\beta$, $I_2(6\beta)/I_1(6\beta)$ at aligned staples, and the one-link upper bound.

The numerical tests use Gaussian comparison fields and exactly specified small examples. They do not sample the interacting Wilson measure, certify quadrature errors or validate the weak-coupling asymptotics at any particular cutoff.

## Paths and adverse control

Run **python -IBO paths.py**. Each [tree row](paths.json) records side length, all positive edges, non-tree edges, total swaps, and largest number for one edge. The program checks the actual order of the coordinate paths and both corners of every square. Each graph row records coarse spacing and co-plaquette collisions for alternating and constant selection parity. Reusing the same interior links in successive slices must fail. The samples are finite checks of the arguments in [the mean action estimate](../Entropy.md) and [the graph bound](../Holonomy.md).

## Combined replay

The reference environment used CPython 3.14.7 and [these dependency versions](requirements.txt). In a compatible environment from this directory run

~~~sh
python -IBO replay.py
~~~

This runs all five programs as separate processes. Exact results use equality, floating-point comparisons use absolute and relative tolerances of $10^{-8}$, and reported intervals must overlap with bounded radius inflation. Eight deliberate corruptions test the comparator. This verifies the specified fixtures only. The local compiler checks have [separate instructions](../lean/README.md).

The [execution record](Record.md) includes the extracted replay output and Lean axiom reports.
