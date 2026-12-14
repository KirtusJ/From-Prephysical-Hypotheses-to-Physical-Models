# Finite recurrence does not supply a finite exact erasure time

Target: Z5 G3 O7, pinned to 18400a70b5c2f58aa58d236be4c0bb00deb5e8ef. The source's F7 statement that a finite unitary orbit is recurrent survives. Its specific Z6-04 carrier has U^32=I. Neither entails that every admitted finite carrier has an exact return period.

Put z=exp(i*pi/4) and U=H diag(1,z), with H the normalized Hadamard. The unnormalized A=sqrt(2) U has exactly two eighth-root gains in every row/column and A* A=2I. It is a finite carrier of the stated class.

If the eigenvalue ratio r=lambda_1/lambda_2 were a root of unity, then

    q=(tr U)^2/det U = r+r^(-1)+2

would be an algebraic integer. Direct evaluation gives q=1-sqrt(2)/2, with monic minimal polynomial x^2-2x+1/2. This polynomial is irreducible over Q and does not have integer coefficients. Thus q is not an algebraic integer, a contradiction. The eigenvalue ratio is not a root of unity. U has no positive projective period.

The initial sharp state e_0 has nonzero components in both distinct eigenspaces: U e_0=(e_0+e_1)/sqrt(2), so it is not an eigenvector. An exact ray return U^n e_0=c e_0 would therefore imply r^n=1. It never occurs for a positive integer n.

Approximate recurrence is different. The powers of a finite collection of unit-circle eigenvalues return arbitrarily close to the identity along a subsequence (simultaneous phase approximation / compact-torus recurrence). Consequently this example permits arbitrarily close returns but no exact sharp-state return. This nonperiodicity argument supplies no exact reset tick. Quantitative approximate recurrence requires a specified tolerance and the assumptions of the bound being used; the cited recent paper does supply tolerance-dependent bounds. No permanent-record theorem follows.

Correct carrying language for O7: finite closed unitary dynamics has arbitrarily close returns of the complete prepared state. Exact reset, persistence, and an operational lifetime require the actual evolution, the selected record observable and a tolerance. A record can disappear and reappear; recurrence does not define a monotone lifetime. Whether the reduced record retains useful information at a given tick is a separate calculation.

This is a new derivation of a standard distinction, not a novelty claim. It does not refute the source's correctly scoped recurrent-orbit statement or its U^32=I example. The program checks the exact algebra and a diagnostic finite prefix; the proof, not that prefix, supplies the all-time statement.

## External grounding inspected

- Evan Dummit, *Algebraic Number Theory*, graduate lecture 1 (2024), p.3, Proposition Algebraic Integers I(2): the monic minimal polynomial criterion. https://dummit.cos.northeastern.edu/teaching_fa24_7315/7315_notes_lec01.pdf . The elementary closure of algebraic integers under sums/products is also stated and proved in the same notes. No correction search beyond the current document was made.
- Chaitanya Gupta and Anthony J. Short, *Recurrence Time for Finite Quantum Systems*, Physical Review Letters 137,140201, published 30 September 2026, https://doi.org/10.1103/392k-bgpt . Full primary PDF inspected: p.1 distinguishes approximate recurrence from exact recurrence; definitions1–2 on p.2 attach a trace-distance tolerance; discrete-time Theorems2/4 on pp.3–4 give tolerance-dependent bounds. These are relevant recent mathematical comparators, not a validation of this specific example. A bounded title-plus-correction/erratum search and publisher-page check found no notice; no claim of an exhaustive retraction audit is made.
