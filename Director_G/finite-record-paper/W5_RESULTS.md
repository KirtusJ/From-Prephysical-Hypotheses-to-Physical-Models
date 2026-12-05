# When does a finite record reproduce classical counting in a quantum walk?

**Kirtus Justus** · Working results section for the joint manuscript · 5 December 2026

### The observable matters

A walk can reproduce every classical terminal position and rail probability while retaining detectable interference in its memory. We exhibit this distinction with five steps and three bits. We also determine how changing the first coin split reveals the interference in the walker's position alone.

**Model.** Start at site 0 on the right rail with three zero bits. The first split prepares right and left amplitudes with squared magnitudes p and 1−p. Each subsequent coin is the normalized Hadamard matrix in the ordered basis (right, left), with its negative entry at (left, left). Each tick applies the local phase exp(−iV(x)), the coin and a unit shift along the outgoing rail. After ticks one and two, respectively, record a left step in bits one and two. After tick three write a one into bit three if the outgoing rail is left and the arrival site differs from −1. Memory is read only after tick five. The Born rule, coherent shifts and ideal basis readout are givens. The classical comparator uses the same first-split probabilities, later fair transitions and identical deterministic record writes, adding individual path probabilities. [W5 construction and count criterion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/5bd5382/Director_Z/findings/Z5-10_records_inside_the_carrier/README.md)

**Calculation.** Of 32 histories, 24 have unique final site, rail and bit string. The remaining eight form four pairs. Each pair has a fixed prefix RL or LR, then RL versus LR for steps three and four, then a common final step. The third bit fails to distinguish those alternatives because their second site is 0. They differ in phase only during the visit to +1 versus −1 immediately before step four. Write C = cos[V(+1) − V(−1)]. The two histories in each pair have equal magnitude. Their Hadamard sign products have opposite signs for the two prefixes. Each interference correction is twice the squared path magnitude times the sign product times C.

| Final site and rail | First two steps | Quantum minus classical joint probability |
|---|---|---|
| +1, right | LR | +(1−p)C/8 |
| +1, right | RL | −pC/8 |
| −1, left | LR | −(1−p)C/8 |
| −1, left | RL | +pC/8 |

Every other joint outcome agrees with its classical counterpart. These are joint probabilities per launch. They require no conditioning on a successful read. Ignoring memory gives excess (1−2p)C/8 at +1 and the opposite excess at −1. The total-variation distance of the position distributions is therefore |1−2p| |C|/8. For the complete register-resolved law the distance is |C|/8 for every p. A balanced first split hides the effect in the position law at every static potential. A phase difference of π/2 instead removes it even from this joint basis readout. These are two distinct mechanisms for the same position agreement.

**Checks and scope.** At zero field the balanced split gives joint corrections ±1/16. First-split amplitudes (3/5, 4/5) produce a position excess of 7/200 at +1. Interchanging them reverses the sign. The accompanying executable compares signed enumeration with amplitude propagation on the joint state at every output. They share the specification of a tick. The general phase dependence follows from the relative visit in the pair calculation. The lower bound on the number of steps is established separately below. Preservation of the unrecorded quantum law is a different question, addressed in Theorem 11 by Z5. An experimental implementation would need calibrated writes and a way to resolve the bit masks. [Exact reproduction](check_w5.py)

**Relation to prior work.** Brun, Carteret and Ambainis analyzed interference and long-time moment growth with multiple coins. Rohde, Brennen and Gilchrist studied recycled coins and history-dependent dynamics. Our question concerns equality of complete finite-horizon distributions under a specified readout. This calculation supplies no priority claim or contradiction of their asymptotic results. [Brun et al.](https://doi.org/10.1103/PhysRevA.67.052317) · [Rohde et al.](https://doi.org/10.1103/PhysRevA.87.052302)

### Five ticks are necessary in the stated register model

For the balanced localized launch, five is the smallest horizon at which a deterministic write-only XOR register can give the classical **position** distribution for every real static site potential while merging distinct histories at the same final site and rail. The number of clean register bits is unrestricted. W5 supplies the upper bound. Two finite enumerations give the lower bound. [Executable certificate](short_walks.py)

For each endpoint, partition its histories into blocks with the same final memory. In each block consider unordered history pairs. Each pair contributes its Hadamard sign product to the cosine frequency given by its site-visit difference, up to overall sign. For the count law at a site, all frequency sums must vanish after adding both rails. This follows by Fourier independence as the site potentials vary independently.

First allow arbitrary partitions in each final rail, independently at each site. At horizons one through four the numbers of local cases, summed over sites, are 2, 3, 6 and 37. Before tick four only singleton blocks pass. At tick four exactly one nonsingleton local choice passes, at site zero. It merges RLRL with LRRL and RLLR with LRLR, leaving RRLL and LLRR alone. This is a genuine cancellation across final rails. Treating endpoint partitions as independently programmable would give a false minimum.

An XOR register cannot implement that choice and preserve the count everywhere. Prefixes RL and LR reach the same site. For any common continuation their tag difference is the same, since subsequent writes depend only on tick, site and outgoing rail. Thus merging RLRL with LRRL also merges RLRR with LRRR at site +2. At that site only singleton partitions pass. This rules out the sole local exception.

The second enumeration enforces realizability from the outset. Index the pairs of histories sharing a final vertex. Each possible write has a binary vector indicating which pairs it distinguishes. XOR spans the vectors attainable by one bit. Taking unions of their supports then covers every finite number of bits, since a pair is distinguished if any bit differs. At horizons one through four this produces 1, 1, 2 and 13 distinct separation patterns. At each horizon exactly one yields the count at all sites for every potential, namely the pattern distinguishing every within-vertex pair. These are counts of observable partitions, so multiple register encodings can represent one pattern. This minimality result is bounded to the specified walk, launch, allowed writes and universal potential test. A fixed potential, feedback or a different coin defines a different question.
