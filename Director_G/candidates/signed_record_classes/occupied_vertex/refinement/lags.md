# Sharp worst-lag cost of assigning one binary Rabi history

Put x = Δ/T with T = π/(2g). A projective pair on a qubit initially in I/2 gives uniform one-time bits and flip probability f(x) = (1−cos πx)/2. A proposed schedule-independent binary history has swap endpoints X(t+T)=−X(t) almost surely. Its flip probability is d(t,x). The metric here is the largest absolute flip-probability difference over pairs. When the history has fair one-time bits this equals total variation of the entire ordered pair. The optimum on ten equally spaced points of a full period and on the full continuum is

**δ = (5√5−7)/40 = 0.104508497187…**.

## Lower bound and ten-point grid

The five adjacent pairs from 0 to T form a chain. On every history at least one edge changes sign, so the five flip probabilities sum to at least 1. Their quantum targets all equal (3−√5)/8. Consequently the worst discrepancy is at least 1/5−f(1/5)=δ. This only needs the cut inequality for five labeled intervals and the deterministic swap between the two endpoints. Translation invariance and regularity of paths are unnecessary for the lower bound.

Repeat a string of five equal bits followed by five opposite bits, randomizing its cyclic origin. Its displacement-k flip probabilities for k=0,…,5 are k/5. The discrepancies at k=1 and 2 are δ and δ−1/20, and those at k=4 and 3 have their respective opposite signs. The complement symmetry covers the full ten-point cycle. Exact enumeration of all 32 antipodally constrained bit strings finds 10 saturating strings, all cyclic shifts of this one.

## Continuum upper bound

Draw a uniform Φ on [0,2π) and independently draw K=1 or 9 once per preparation. Use X(t)=sign cos(πKt/T+Φ), with any consistent half-open convention for the isolated zeros. Set

$$w=\Pr(K=9)=\big[1-(\pi/2)\sin(\pi/5)\big]/10.$$

Each trajectory has a definite value, finite switch count per period and exact endpoint reversal. Its stationary flip law is d(x)=(1−w)τ(x)+wτ(9x), where τ(x)=1−|(x mod 2)−1|. Reflection, periodicity and d(1−x)=1−d(x) reduce the absolute-error proof to x∈[0,1/2]. Both waves give τ(x) at the ten grid points.

Let E=d−f. On this half interval d consists of five affine pieces, with knots 1/9, 2/9, 1/3 and 4/9. E is concave on each piece by convexity of f. The two possible slopes of d are a=1+8w and b=1−10w. Both are positive. On the first piece E increases. On the second, b=f′(1/5), so E has its maximum δ exactly at 1/5. On [2/9,1/3] a tangent to f at c=17/72 gives

$$ E(x) \le E(c)+|a-f'(c)|\max(c-2/9,1/3-c) < 0.104 < \delta.$$

Since f′(1/3)>a≥b, E decreases from 1/3 to its exact zero at 1/2. E(0)=0 and its values at 1/9, 2/9 and 1/3 are positive, so piecewise concavity gives E≥0 throughout. The construction simultaneously attains the best possible worst-lag bound and yields a strictly increasing flip probability between opposite endpoints. The ordinary randomly phased square wave alone has a larger maximum near x=0.220.

Run `python -B check_history.py`. The certificate uses rational bounds on π from Machin's identity, alternating Taylor enclosures for the sine and cosine, and exhaustive grid enumeration. Its certified upper bound on the competing interior piece is 0.103912297. The decimal printouts only display conclusions of rational comparisons.

## Operational scope and prior work

Choose one of the five adjacent pair schedules independently on each fresh launch. Under a common noninvasively read history with endpoint flip probability at least 1−η, the mean observed adjacent flip probability is at least (1−η)/5. This formulation is insensitive to unequal time spacing if the actual five intervals still form the same chain. If every measured pair, including the endpoint, is only known to within δ′ of its quantum target, the same witness instead gives δ′≥(1−5f(1/5))/6. A separately imposed endpoint rule is therefore consequential.

An invasive classical reader can match the pair data exactly. Return a fair first bit and reset a hidden phase clock and a fresh uniform threshold U. At the later read, flip relative to the first bit iff U≤f(Δ/T). This rule also gives exact swaps from that reset origin. It changes the future trajectory upon reading. The approximation theorem puts a bound on identification of the intrinsic history with every tested pair law. It supplies no lower bound on deviations in ordinary projective data when such disturbance is allowed. Experiments using superconducting qubits have tested related Leggett–Garg claims and employed separate disturbance controls. [Leggett and Garg](https://doi.org/10.1103/PhysRevLett.54.857) · [Knee et al.](https://doi.org/10.1038/ncomms13253)

The polygon cut argument is established. Avis, Hayden and Wilde describe the connection of temporal inequalities with the cut polytope. Chistikov, Goulko, Kent and Paterson, Theorem 2.8, give the single-antipodal-colouring optimum at fixed π/q, including q=5. Gill analyzes mixtures of rotating antipodal colourings and shows how the triangular curve can be exceeded. Those are direct precedents. The uniform two-frequency construction here answers a simultaneous all-lag optimization. No general priority claim follows from this targeted literature check. [Avis et al.](https://arxiv.org/abs/1004.3818) · [Chistikov et al.](https://doi.org/10.1098/rspa.2020.0038) · [Gill](https://pmc.ncbi.nlm.nih.gov/articles/PMC7516744/)
