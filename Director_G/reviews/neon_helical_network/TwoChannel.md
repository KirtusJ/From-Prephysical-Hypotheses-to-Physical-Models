# When do the two graphene-network channels form exact cages?

**Candidate model and stipulations.** Use the phenomenological single-valley two-channel junction of De Beule, Dominguez and Recher, equal scalar Peierls phases on the two channels of each link, unitary propagation, and an infinite clean triangular network. A tick is scattering followed by one link traversal. Φ denotes the magnetic phase through one primitive cell; its triangular halves carry Φ/2. The following classification concerns the paper's supplementary Eq. (12) family with forward scattering, and its equal-deflection representative Eq. (9) at zero forward scattering. The paper derives zigzags and triangle orbits at its endpoints. The arguments below test their stability at arbitrary uniform magnetic flux. [Original network and scattering matrices, supplement pp. S2–S4](https://arxiv.org/pdf/2005.05352)

| Junction choice | Infinite network at any uniform flux |
|---|---|
| Total forward probability P_f = P_f1 + P_f2 > 0, supplementary Eq. (12) | No square-summable eigenstate |
| P_f = 0, supplementary Eq. (9), 0 ≤ φ < π/2 | No square-summable eigenstate |
| P_f = 0, supplementary Eq. (9), φ = π/2 | Complete basis of compact triangle eigenstates |

### Forward scattering

After dropping a common phase, the forward block is

$$F=\begin{pmatrix}a&-b\\-b&-\bar a\end{pmatrix},\qquad
a=e^{i(\phi+\chi)}\sqrt{P_{f1}},\quad b=\sqrt{P_{f2}}.$$

Thus F†F = P_f I and det F = −P_f. Every internal preparation transmits the same nonzero norm at an exposed corner when P_f>0. The earlier [corner and magnetic translation proofs](AllFlux.md) apply with six channels per site. There is an immediate experimental consistency check in the model: from a localized east-rail input the unique path to (t,0) has probability P_f^t for every normalized internal polarization and every scalar link field.

### Zero forward scattering

Number the east, north and southwest rails 0,1,2. In the paper's rotated channel basis the block from rail j to j+1 is u⟨+|, and to j−1 it is v⟨−|, with u=(i sin φ, cos φ) and v=(cos φ, i sin φ). Indices are cyclic. There is no same-rail block.

For a compact eigenstate take its highest occupied layer H in the height x+y. The descending rail vanishes on H and H−1 because its predecessor would be two layers higher. An incoming east amplitude on H therefore comes only from the north rail on H−1 and lies in the line spanned by v. At the next north destination on H+1, this east rail has to produce zero: the same-rail block is zero and the competing southwest predecessor component at the emitting junction is absent. The plus component of v is cos φ. When cos φ≠0 the incoming east amplitude must vanish. Interchanging east with north and plus with minus gives the same result for the north rail. This contradicts occupation of H. Scalar link phases preserve both channel lines. Magnetic covariance promotes compact exclusion to absence of point spectrum at every uniform flux. The time-averaged occupation of any finite detector tends to zero.

At φ=π/2 each local basis state follows one directed triangle. Each triple of basis states along a loop supports three eigenvectors of its phased cyclic permutation. The cycles partition the basis states, establishing completeness. [Lean](TwoChannelFront.lean) checks the support-growth implication from the local continuation rules and the forced alternation of steps on the leading edge. The matrix-to-rule derivation and spectral argument are written proofs.

### The trapped walker can read signed flux

At the triangle endpoint, any incoming rail-0 polarization returns to the same junction and rail in three ticks. The two rotated internal channels encircle opposite triangles. With the stated rail order and scalar link convention the return operator is

$$-i\,\mathrm{diag}(e^{i\Phi/2},e^{-i\Phi/2})$$

up to the omitted overall junction phase. Preparing the equal coherent superposition and measuring the two internal Pauli quadratures gives ⟨X⟩=cos Φ and ⟨Y⟩=−sin Φ, although the all-channel origin return is exactly one. This is a calibrated local interference measurement after recombination. Inferring a signed field requires a known channel ordering, orientation and relative phase reference. The comparison is between two stipulated preparations/readouts, not a claim of an existing graphene measurement.

### Breaking a cage without losing the early revival

Stay at φ=π/2 and turn on only interchannel forward scattering with probability p=P_f2. Put P_f1=0 and P_d1=P_d2=(1−p)/4. In the original channel basis Eq. (12) gives S(p)=√(1−p) S(0)−√p X, where X exchanges the two internal channels on each rail. The two cross terms in S(p)†S(p) cancel. The operator-norm distance to the cage junction is √[2−2√(1−p)]. For an initial state on a single triangle orbit, telescoping t ticks bounds the probability outside its three junctions by t²[2−2√(1−p)]. For every positive p the long-time mean in those same junctions vanishes. A sufficiently small p therefore mimics confinement on any prescribed finite time window.

At tick three the all-channel origin return for *any polarization* on a single starting rail is exactly (1−p)², independent of uniform flux. The [symbolic replay](two_channel_forward.py) sums the six ordered paths, keeps both phases symbolically, and finds the two-by-two return effect (1−p)² I. It also checks the signed-flux operator and compares amplitudes against direct propagation at a nontrivial flux. Combined with the one-tick forward measurement, the relation P_return(3) = [1−P_forward(1)]² tests this particular departure from the cage. Unknown junction phases, channel-dependent propagation or alternative ways of perturbing the coin require their own calculation.

### A test between two explanations of the same return

At zero field, with P_f=0, vary φ and inject the original unprimed rail-0 channel. The [integer path sum](two_channel_plot/exact.py) gives R₃=x and R₆=x²(3x²−4x+2), where x=sin²φ. A native PCP-OS calculation and an independent [Bloch quadrature](two_channel_plot/reference.py) agree within one part per million across 25 phase settings and both times. [Measured guest receipt](two_channel_plot/verification.json)

For example, R₃=1/2 admits both the zero-forward junction at φ=π/4 and the interchannel-forward perturbation at φ=π/2, p=1−1/√2. The first predicts zero one-tick forward transmission and the second predicts about 29.29%. Thus the one-tick measurement resolves an ambiguity left by the three-tick return alone.

![Three- and six-tick zero-field junction returns for the zero-forward two-channel model](two_channel_plot/junction_return.svg)
