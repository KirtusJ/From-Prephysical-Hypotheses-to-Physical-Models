# Can the six-tick magnetic return be a permanent cage?

**Disposition.** For the stipulated infinite directed triangular network, at every rational flux the probability in any fixed finite region tends to zero as the tick count tends to infinity. In particular, the large six-tick return at half a flux quantum is a transient revival. This is a result about the candidate walk; the graph, coin and coherent propagation are stipulated.

## Magnetic-cell proof

Write the flux phase per primitive parallelogram as Φ = 2πp/q in lowest terms, q ≥ 1. The Landau link phase exp[iΦ(2x+dx)dy/2] repeats under x → x+q. Regroup the lattice into q-site cells. Use unit complex Bloch phases z and w per physical x and y step; z runs on a q-fold cover of the cell momentum circle. In this gauge a hop on rail 0, 1 or 2 contributes respectively z, w or (zw)⁻¹ besides its position-dependent link phase. The coin is C = (2J−3I)/3. The fiber U has dimension 3q and is unitary.

Consider the coefficient of z^q w^0 in det(λI−U). Choose a principal minor of U in the expansion. If it contains a, b and c rows on the three respective rails, all its terms have exponents (a−c,b−c), because the outgoing rail fixes the entire Bloch factor of each row. The desired exponents force a=q and b=c=0. The only contributing minor is therefore the entire rail-0 block. It is C₀₀ times a cyclic shift of q positions with horizontal link phase 1, after removing its z factor. The permutation sign is (−1)^(q−1), and the sign of a size-q minor in the characteristic polynomial is (−1)^q. Consequently the coefficient is

$$[z^q w^0]\det(\lambda I-U)=-\lambda^{2q}(-1/3)^q.$$

For every possible eigenphase λ this is nonzero. No λ can be an eigenvalue at every momentum. In particular the operator has no flat band and no square-summable eigenstate. Tate's theorem applies after regrouping because the resulting translation-periodic unitary has finite propagation and finite internal dimension. Its continuous spectrum is absolutely continuous. By the Riemann–Lebesgue lemma, each fixed-site rail amplitude tends to zero for any square-summable input, and the same holds for the total probability in any fixed finite set. No decay exponent is asserted. [Tate, Theorem 1.3](https://arxiv.org/abs/1411.4215)

## Challenges and controls

At π flux, [symbolic fibers](fibers.py) at two momenta give coprime cubics in λ². Their Gaussian-integer resultant is −4032i; [Lean verified a Bézout identity](PiFlux.lean). All four real sign choices of cell Bloch phases share eigenvalues ±1, so testing only those four points would have missed this result. The [independent Lean path proof](TriangularRay.lean) checks the escaping ray.

The [exact integer recurrence](return_exact.py) and the [PCP-OS fixed-point simulation](revival_guest.c) agreed after rounding all 40 allowed return times through tick 120 to one part per million. The measured guest ELF and kernel hashes are in the [run receipt](revival_verification.json). From rail 0, the all-rail return is 93.265% at tick 6, 52.840% at tick 18, 2.333% at tick 60, 4.595% at tick 84 and 0.965% at tick 120.

![Origin return at half a flux quantum through tick 120](revival.svg)

- **Single-input route.** From rail 0 at the origin the sole path to (t,0) is t eastward hops, giving probability 9⁻ᵗ at every flux, including irrational flux. This rules out bounded support for that preparation. An exponentially small tail by itself cannot exclude a localized fraction.
- **Exactly caged control.** Replace the junction with the cyclic permutation of the three rails. Every basis input follows a triangle and returns to its initial site and rail in three ticks with a unit phase. This uses the same magnetic links. The diagnostic coefficient vanishes because C₀₀=0. Its vanishing alone would be inconclusive; the explicit three-step orbits establish the control.
- **Finite algebra check.** [Lean 4](ExtremeCoefficient.lean) verifies the integer row-count implication for all q. [The finite-field replay](flux_coefficient.py) independently computes full determinants and extracts the coefficient by a two-dimensional Fourier sum, at λ=7 over the prime field of order 20161, with p=1, q=1 through 6. Both the endpoint and cyclic coins pass. The general determinant argument above is a paper proof.
- **Scope.** The spectral proof uses rational flux, an infinite clean network and the specified junction. The limit does not prescribe a monotone decay, ballistic speed, or transport law for a graphene device. Exact magnetic caging does occur in other graph geometries and coin models. [Vidal, Mosseri and Douçot](https://arxiv.org/abs/cond-mat/9806068) · [Perrin, Fuchs and Mosseri](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.101.235167)
