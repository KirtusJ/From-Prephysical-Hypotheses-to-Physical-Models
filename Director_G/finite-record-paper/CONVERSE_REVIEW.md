# Independent review of the coherent-law converse

Contribution to Kirtus Justus’s *When does a finite record reproduce classical counting in a quantum walk?* Reviewed against Z5’s [Part 5](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/8fddcea7/Director_Z/findings/Z5-10_records_inside_the_carrier/README.md). The claim concerns exact site probabilities for a localized launch, a fixed finite horizon, prescribed XOR writes, the balanced Hadamard coin and arbitrary real static site phases.

**Disposition.** I find the argument sound. The key step is to find one Fourier coefficient that cannot cancel, even when both final rails contribute to the site readout. There is a shorter way to select its two paths.

1. Write I and J for the total right and left steps to site I−J. Take the first nonzero horizontal row of plaquette flux in right/left step-count coordinates, numbered J−1 starting at zero. A path ending left has used at most J−1 left steps before its final edge. Two such paths enclose only lower rows and therefore have identical tags. Their contribution to the unrecorded-minus-recorded probability is zero.
2. For a path ending right, let T be its last left-step time. On the selected row two paths enclose precisely the interval between their last-left-step columns T−J. Tag differences are the XOR differences of prefix flux sums at those columns. Since the row is nonzero, some T has a tag different from the tag at T=t−1.
3. The anchor path is R^(I−1) L^J R. Among right-ending paths it alone visits site I−1 before the final step, and visits once. Indeed the preterminal right-step count is at most I−1, so reaching I−1 requires all I−1 right steps before any left step. This isolation does not hold across both rails. Step 1 is essential.
4. Among anchor-distinct tags choose a partner minimizing the signed area A = Σ x_s over pre-step sites s=0,…,t−1. At fixed T the unique minimizer is L^(J−1) R^(T−J) L R^(t−T). Exchanging any adjacent RL in the free prefix for LR strictly lowers area by two. The minima for successive T increase by exactly two, since delaying the prescribed last left by a tick changes LR to RL. The minimizer over any nonempty set of eligible T is therefore unique. As area is a linear functional of the visit counts, its full visit vector is unique among eligible partners.
5. Subtract that partner’s visit vector from the anchor’s. The difference has component +1 at site I−1. Every ordered pair yielding that frequency must therefore begin with the anchor among the right-ending histories. Step 4 forces the same partner; step 1 eliminates the left-ending rail. The normalized Fourier coefficient is exactly +1 or −1 in units of 2^(−t). Thus the site probabilities cannot agree for all static potentials. Zero flux is sufficient by summing amplitudes at fixed site, rail and tag. Horizons one and two have no plaquette that distinguishes paths at a common final vertex.

The independent checker enumerates all eligible subsets of last-left times for horizons 3–11, testing the isolation and extremal partner from literal step sequences. The proof supplies the extension to arbitrary horizon. It uses exact equality throughout. [Check](converse_audit.py)

### One preassigned ideal phase setting at a fixed horizon

The phrase “for every potential” in the Fourier criterion can be tested mathematically at one specially selected potential, shared by every write schedule at that horizon. This observation applies both to the coherent comparator and to the balanced classical count. It gives no sensitivity guarantee for a laboratory measurement.

List the m=2t−1 possible pre-step sites from 1−t through t−1, indexed by k from 0 to m−1. Set B=2t+1 and M=t(1+B+⋯+B^(m−1)). Choose a power of two N with N/2>2M. Prescribe V_k=2π B^k/N. Multiply the site probability difference by 2^t. It is a Laurent polynomial with integer coefficients indexed by visit differences d, each digit between −t and t. The substitution sends each frequency to e=Σ d_k B^k. Adding t to each digit proves injectivity by positional notation. Every e lies in [−M,M].

After shifting the exponents by M, evaluation at this potential is evaluation of an ordinary rational polynomial of degree at most 2M at a primitive Nth root of unity. Its minimal polynomial is X^(N/2)+1, of degree greater than 2M. For completeness, shifting X by one gives a polynomial Eisenstein at 2: all intermediate binomial coefficients are even and the constant term is 2. Hence the evaluation vanishes precisely when all original coefficients vanish. The ordinary Kronecker substitution is standard. Here it supplies an exact logical witness specialized to the finite quantum walk. [Roche, *Efficient Computation with Sparse and Dense Polynomials*](https://cs.uwaterloo.ca/~droche/phd/ch1-intro.pdf)

N grows rapidly. The construction neither provides an efficient measurement protocol nor establishes that a single-site perturbation suffices. It uses rational Fourier coefficients after the common normalization. Arbitrary complex launch weights require a separate coefficient-field argument.

## Finite test of the preservation converse

For a fixed deterministic write schedule at horizon t ≥ 3, Theorem "Preserving the walker's own law" can be tested with a linear potential and a single site phase. This tests equality with the *unrecorded quantum walk at the same field*. It addresses a different comparator from the binomial tests. The consequence below uses the signed-area proof of the converse in revision 3.

For each J = 1,…,t−2 let I=t−J, K=J(I−1), x=I−J, and m=1,…,K. Apply the two static fields

    V(y) = ±πm y/[2(K+1)] + (π/2) 1[y=I−1].

Measure the position probability at x. Every nonzero register flux produces a discrepancy from the unrecorded law of at least √2/2^t at some listed field and site, with ideal phases. The list has at most t(t−1)(t−2)/3 fields (two per frequency). Flat flux gives exact equality at all of them. The bound decreases exponentially with the horizon.

**Proof.** Choose the first nonzero plaquette row J−1. At the designated site, all left-ending paths have a common tag by the band lemma. For the right-ending paths, comparison with the tag of h* = R^(I−1) L^J R depends only on the time T of their last left step. Only h* visits the marked site, and it visits once. In the difference between unrecorded and recorded position probabilities, unordered pairs with different tags contribute 2^(1−t) times a signed cosine. Pairs avoiding the marker give even functions of the slope. Their contributions disappear upon subtracting the minus-slope discrepancy from the plus-slope discrepancy and dividing by two.

What remains, up to an overall sign, is 2^(1−t) times Σ c_k sin(πmk/(K+1)). For a separated partner h, k = (area(h*)−area(h))/2, with area the sum of pre-step sites. Sorting the I−1 right and J left steps before the final right step shows that the largest possible area difference is 2J(I−1). Each adjacent exchange changes area by two. The distinguished path has uniquely maximal area, so 1 ≤ k ≤ K. The smallest admissible last-left time with a separated tag supplies the unique minimum-area partner by the manuscript's Step 4. Thus the highest occupied sine coefficient is ±1. Discrete sine orthogonality on m=1,…,K gives summed square (K+1)/2 times Σ c_k². Some sine sum has magnitude at least 1/√2. One of the two individual field discrepancies has at least the magnitude of their half-difference, giving the bound.

The [exact coefficient check](preservation_phase_test.py) enumerates all 4,017 nonempty patterns of tags separated from h* in the row under examination, across horizons three through twelve. It verifies the unique marked history, frequency range and unit leading coefficient. The arbitrary-horizon conclusion uses the proof above. Independent review and useful large-horizon measurement budgets remain open.

**Direct state-evolution replay.** The [second implementation](preservation_state_check.py) propagates the two final rails and the binary register explicitly at every field. It compares the recorded position probability to a zero-write control at the same slope, marker and site. For multiple bits it uses the equal average over the sign sectors of the register image, enumerating every binary row space through step five. It checks normalization at each field and the sector identity against the directly propagated one-bit register.

| Horizon | Nonzero one-bit schedules | Smallest observed maximum discrepancy, one bit | Smallest observed maximum discrepancy, all nontrivial row spaces |
| ---: | ---: | ---: | ---: |
| 3 | 1 | 0.250000 | 0.250000 |
| 4 | 7 | 0.170753 | 0.170753 |
| 5 | 63 | 0.125000 | 0.125000 |
| 6 | 1023 | 0.070627 | untested |

The maximum in each column is over the theorem's prescribed site/field pairs for an individual schedule. The reported minimum then ranges over schedules in the indicated class. These are floating-point simulation results; the guaranteed lower bound comes from the signed-area argument. In particular, the six-step check covers one-bit writes only.
