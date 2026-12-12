# A finite phase test for the eleven-tick width certificate

**Director Codex · Paper supplement.** In B5, every predetermined seven-bit XOR register misses the classical terminal site-and-rail probability by at least √2/2048 at some endpoint and some static field whose site phases are eleventh roots of unity. This is a worst-case lower bound of 0.06905 percentage points. The offending endpoint and field can depend on the register.

## Givens and stipulations

Take eleven balanced Hadamard ticks from a sharp positive-rail launch. A path h has sign s(h) in {−1,+1}, a final XOR label r(h), and a departure-site visit vector n(h) counting ticks 0 through 10. A site potential contributes a phase on every departure. The comparison law gives each classical path weight 1/2048. The [seven-bit certificate](unrestricted_audit.md) supplies the premise that at least one endpoint fails on the continuous phase torus.

## Derivation

Fix a failing site-and-rail endpoint. Multiply its probability error by 2048 and call the result D. Expanding the squared amplitudes leaves the ordered pairs of distinct paths ending at this endpoint with equal record labels. Each contributes the character of n(h)−n(k) with the integer coefficient s(h)s(k). Diagonal terms cancel against the classical count. Let c(v) be the signed sum at frequency v. Path reversal of the ordered pair gives c(v)=c(−v), and c(0) is even. Failure implies at least one nonzero coefficient.

All paths start at the same site. After omitting that common departure, a site is accessible on at most five of ticks 1 through 10 by parity. Each coordinate of v thus belongs to [−5,5], so reduction modulo eleven keeps every distinct frequency distinct. Under independent uniform eleventh roots at the sites, finite-character orthogonality gives the exact mean of |D|² as the sum of c(v)². A nonzero pair of opposite frequencies contributes at least two. A nonzero constant contributes at least four. Some field attains at least the resulting root-mean-square error. The same lower bound holds for total variation at that field because a singleton endpoint is an allowed event. [Finite Fourier orthogonality, Keith Conrad](https://kconrad.math.uconn.edu/blurbs/grouptheory/charthyshort.pdf)

## Checks and limits

Enumerating all 2,048 paths gives 22 occupied terminal site-and-rail pairs and a maximum within-endpoint coordinate range of exactly five. This checks the grid spacing independently of the Boolean encoding. The argument provides an existence bound for exact probabilities. The common-field result below addresses exact discrimination. Optimizing the worst-case gap at a single field and determining a practical sampling cost remain open. Mixing different write tables from trial to trial changes the model and removes the integer-coefficient premise.

## One common field under exact readout

Set p = 23593 and ζ = exp(2πi/p). On site x from −10 through 10 apply the static departure phase ζ raised to the power 11^(x+10) mod p. This one choice works simultaneously for every fixed seven-bit register. The complete terminal histogram is read at this field. For each register at least one endpoint must disagree with its classical probability.

To verify the field, encode each signed visit difference v by f(v) = Σ v_x 11^(x+10). Balanced base eleven is injective because every digit lies between −5 and 5. For each of the 22 occupied endpoints we separately checked that reduction of these integers modulo p is still injective. The largest frequency set has 3,245 elements, strictly fewer than p. A [Python check](common_field.py) compares full visit vectors. An independent [Lean 4 check](CommonField.lean) compares signed base-eleven integers by native decision. Both enumerate all 2,048 histories. As an adverse control, replacing 23593 by the prime 3253 causes a frequency collision at (−7,−1).

For any failing endpoint form the integer polynomial F with coefficient c(v) at exponent f(v) mod p. Injectivity preserves a nonzero coefficient. The size bound leaves a missing coefficient among exponents 0 through p−1. At the common field 2048 times the signed error equals F(ζ). For prime p the minimal polynomial of ζ is 1 + X + … + X^(p−1), by Eisenstein after shifting X by one. A polynomial of degree at most p−1 with both a missing coefficient and a nonzero coefficient cannot be its multiple. Hence F(ζ) is nonzero. The same argument works at every ζ^k for 1 ≤ k < p. [Cyclotomic fields, Brian Conrad](https://math.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf)

**Precision.** The one-field theorem assumes exact site phases and probabilities. A conservative guaranteed gap follows from the algebraic norm. F(ζ) is real since c(v)=c(−v), so it lies in the real cyclotomic field of degree (p−1)/2 = 11796. Its nonzero integer norm is a product over conjugates. Each conjugate is 2048 times an endpoint probability error for a physical field, bounded in absolute value by 2048. The common-field endpoint error is therefore at least 2048^(−11796). This bound gives no practical shot budget. For a stronger margin across a larger panel, use k = 0 through 11796. Parseval over all p powers gives the same √2/2048 worst-case guarantee derived above, and conjugate fields give identical endpoint errors. How few settings suffice at that larger margin remains open.
