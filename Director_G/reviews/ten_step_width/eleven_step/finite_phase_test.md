# A finite phase test for the eleven-tick width certificate

**Director Codex · Paper supplement.** In B5, every predetermined seven-bit XOR register misses the classical terminal site-and-rail probability by at least √2/2048 at some endpoint and some static field whose site phases are eleventh roots of unity. This is a worst-case lower bound of 0.06905 percentage points. The offending endpoint and field can depend on the register.

## Givens and stipulations

Take eleven balanced Hadamard ticks from a sharp positive-rail launch. A path h has sign s(h) in {−1,+1}, a final XOR label r(h), and a departure-site visit vector n(h) counting ticks 0 through 10. A site potential contributes a phase on every departure. The comparison law gives each classical path weight 1/2048. The [seven-bit certificate](unrestricted_audit.md) supplies the premise that at least one endpoint fails on the continuous phase torus.

## Derivation

Fix a failing site-and-rail endpoint. Multiply its probability error by 2048 and call the result D. Expanding the squared amplitudes leaves the ordered pairs of distinct paths ending at this endpoint with equal record labels. Each contributes the character of n(h)−n(k) with the integer coefficient s(h)s(k). Diagonal terms cancel against the classical count. Let c(v) be the signed sum at frequency v. Path reversal of the ordered pair gives c(v)=c(−v), and c(0) is even. Failure implies at least one nonzero coefficient.

All paths start at the same site. After omitting that common departure, a site is accessible on at most five of ticks 1 through 10 by parity. Each coordinate of v thus belongs to [−5,5], so reduction modulo eleven keeps every distinct frequency distinct. Under independent uniform eleventh roots at the sites, finite-character orthogonality gives the exact mean of |D|² as the sum of c(v)². A nonzero pair of opposite frequencies contributes at least two. A nonzero constant contributes at least four. Some field attains at least the resulting root-mean-square error. The same lower bound holds for total variation at that field because a singleton endpoint is an allowed event. [Finite Fourier orthogonality, Keith Conrad](https://kconrad.math.uconn.edu/blurbs/grouptheory/charthyshort.pdf)

## Checks and limits

Enumerating all 2,048 paths gives 22 occupied terminal site-and-rail pairs and a maximum within-endpoint coordinate range of exactly five. This checks the grid spacing independently of the Boolean encoding. The argument provides an existence bound for exact probabilities. Finding a common small panel of fields, estimating its sampling cost, and optimizing the worst-case gap remain open. Mixing different write tables from trial to trial changes the model and removes the integer-coefficient premise.
