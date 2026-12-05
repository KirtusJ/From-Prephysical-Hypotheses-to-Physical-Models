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

**Checks and scope.** At zero field the balanced split gives joint corrections ±1/16. First-split amplitudes (3/5, 4/5) produce a position excess of 7/200 at +1. Interchanging them reverses the sign. The accompanying executable compares signed enumeration with amplitude propagation on the joint state at every output. They share the specification of a tick. The general phase dependence follows from the relative visit in the pair calculation. The example neither establishes that five steps are minimal nor settles the converse for preservation of the unrecorded quantum position law. An experimental implementation would need calibrated writes and a way to resolve the bit masks. [Exact reproduction](check_w5.py)

**Relation to prior work.** Brun, Carteret and Ambainis analyzed interference and long-time moment growth with multiple coins. Rohde, Brennen and Gilchrist studied recycled coins and history-dependent dynamics. Our question concerns equality of complete finite-horizon distributions under a specified readout. This calculation supplies no priority claim or contradiction of their asymptotic results. [Brun et al.](https://doi.org/10.1103/PhysRevA.67.052317) · [Rohde et al.](https://doi.org/10.1103/PhysRevA.87.052302)
