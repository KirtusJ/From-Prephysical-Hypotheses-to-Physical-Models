# G6 candidate ontology — givens and stipulations · a shared phase reference

**Partial candidate v0.1, 11 December 2026.** A signed pair of records can supply the orientation needed to compare two phase-sensitive systems using only real local gates. How the apparatus reads the records decides whether that orientation survives the first comparison. The [preceding OP-22 review](../../../reviews/gemini_neon_321/README.md) found that two uncalibrated science pairs admit an exact rival throughout part of the entangled temperature interval. Here we determine what a separately calibrated reference buys, and how many matched science pairs can replace it when none is available.

### Givens and stipulations for this extension

| Role | Assumption used |
|---|---|
| Given to the comparison | Two named stations, matched source slots, a menu chosen independently of a common ensemble, and recorded outcomes including the declared treatment of missing reads. |
| Stipulated carrier and gates | Matched routes can be combined coherently with a relative sign, copied into two output slots by reversible routing, or distinguished by a retained mark. Each station has calibrated real splitters and reversible local two-slot operations. |
| Stipulated bridge to the laboratory | The qubit tensor factors, squaring and normalization of real path sums, sharp projectors, and common ensemble across measurement settings. Thermal parameters refer to the stated two-qubit Hamiltonian. The mathematical null allows ordinary complex-qubit separable marginals. |
| Open physical question | Which elementary carriers realize the slots and reversible sign, which apparatus degrees of freedom retain a fine mark, and how one observed outcome occurs in a trial. The existing time-of-record stipulation remains separate. |

The program already contains a distributed real simulation and a real Bell read. The use of a shared phase reference in real quantum models has prior constructions. This extension adds the sharp thermal comparison with possibly correlated sources, the copy thresholds and a test of coarse versus fine recording. [Partial candidate](../README.md) · [Earlier network phase record](../../../Network_phase_and_probability_records.md) · [McKague, Mosca and Gisin](https://arxiv.org/pdf/0810.1923) · [Shared real reference and local broadcasting in quantum networks](https://arxiv.org/pdf/2502.20102)

## Make a reference and check its sign

Split a blank route into two equal coherent paths, copy the path bit by a controlled XOR into a second blank slot, and reverse the sign of route 11. With a common remaining mark this prepares $\Phi^-=(|00\rangle-|11\rangle)/\sqrt2$. Sending one slot to each station gives $U=-X\otimes X$, $J=Z\otimes Z$ and their product $R=Y\otimes Y$ all equal to $+1$ on that state. These are conventional Pauli operators on a stipulated encoding. Every implemented gate in this construction has a real matrix.

An elementary mark test follows. If the two alternatives carry orthogonal, unread marks, the reduced state is the equal mixture of 00 and 11. Its $J$ mean stays one and its $U,R$ means fall to zero. If a fraction $v$ of otherwise equally weighted preparations retain coherent alternatives and the rest retain the distinguishing mark, the three means are $(v,1,v)$. This implements the record distinction on a named reference. Applying the construction to a physical source requires calibration of path balance, sign, matching and readout.

The observables $U,J$ commute. Their two means $u,j$ confine the relative orientation $k=\langle R\rangle$ to $[|u+j|-1,1-|u-j|]$. Each endpoint has a Bell-diagonal realization. Positive near-unit real settings genuinely restrict the unmeasured sign. Some sources instead admit either sign on all their real local records. In Fig. 7 of Altepeter, James and Kwiat the adjusted linear-polarization bins give $[0.971071,0.989642]$. The separately recorded circular correlation is $0.977615$. For two different optical preparations reported by Prasannan et al., explicit positive completions of the real-setting data allow both $+0.79$ and $-0.79$ at the printed central values. These experiments measured the reference properties only. [Data, conventions, calibration limits and replay](optics.md)

## Read the science phase without trusting source independence

On the science pair let $A=XZ,\ B=ZX,\ C=AB=YY,\ D=A+B$. Each station compares its science and reference rails using a real two-slot parity meter for $Y_sY_r$. Multiplying the two reported signs measures $CR$ on any joint four-qubit state. For the observed means $d=\langle D\rangle$, $u=\langle U\rangle$, $j=\langle J\rangle$, and $m=\langle CR\rangle$, a separable science marginal is compatible with the observations **exactly when**
$$
 |d|,|u|,|j|,|m|\le1,\qquad |d|+|u|+|j|+|m|\le3.
$$
The bound includes every correlation of the science source with the reference. Its sufficiency is constructive. At $t=0.45$, two reference readings of 0.95 and a positive parity product can all come from a separable science marginal. Dividing the parity product by an independently estimated reference mean would implicitly assume a factorization. [Sharp region, proof and explicit counterfeits](region.md)

For a science marginal $\rho(t)=[I+tD+t^2 C]/4$, let $h=|u|+|j|$. Even with the most adverse joint reference and science preparation compatible with the two reference means, a violation is guaranteed when $t>\min(1/2,\sqrt{6-2h}-1)$, with this endpoint sharp. The Altepeter adjusted means would give $t>0.434524$ **if** a new joint instrument reproduced those reference means on its own science ensemble. The perfect positive orientation gives $m=\langle C\rangle$ and reaches the actual entanglement boundary $t>\sqrt2-1$. These are predictions at the population level. The paper’s corrected coincidence counts do not calibrate an unbuilt joint instrument.

## The fate of a borrowed sign

At each station, a real CNOT and Hadamard decode the local Bell basis. Its two recorded $Z$ signs have negated product $Y_sY_r$. To carry the reference forward, coherently copy **only this parity** into a blank pointer, undo the decoding, and then read the pointer. The two local operations conditional on the sign have projectors $(I\pm Y_sY_r)/2$. They commute with $R$. A reference of definite grade $R=k=\pm1$ therefore keeps that grade on every branch. Here “grade” means the eigenvalue of the two-reference parity.

For a real initial reference density $Q$, average the pointer outcomes, discard the used science pair and retain both reference rails. Their new state is $(I+k YY)/4$ with $k=\operatorname{tr}(Q YY)$, even if the initial science and reference were correlated. The dual nonselective parity measurement averages each local reference observable with its $Y$ conjugate. This kills $X,Z$ and keeps $I,Y$. Reality eliminates the two single-$Y$ coefficients. If instead both local Bell bits are actually recorded at each station, each branch leaves each local reference half maximally mixed after its science partner is discarded. The new joint reference is $I/4$. Erasing those fine bits from a log after acquisition cannot recover the sign. These two implementations agree on the distribution of their first reported parity.

**A discriminating second read.** Supply a fresh known positive-grade probe to the two retained reference rails after the first read. With an initially perfect reference, the second product sign is always positive after the ideal coarse read, and has mean zero after the fine read. Repeating the entrance $XX,ZZ$ calibration on the used rails would miss this difference: both means vanish even for the surviving mixed positive-grade reference. A positive-grade mixed pair is separable over complex local states, as an equal mixture of $|y_+y_+\rangle$ and $|y_-y_-\rangle$. Its orientation remains a physical resource for observers restricted to real local operations. [Exact circuit and reference-state checks](check_reference.py) · [Optical realization of related mixed states](https://arxiv.org/pdf/2102.01450)

An ideal sign can also be distributed. At each station the real isometry
$$
 |0\rangle\mapsto(|00\rangle-|11\rangle)/\sqrt2,\qquad
 |1\rangle\mapsto(|10\rangle+|01\rangle)/\sqrt2
$$
sends each $Y$ eigenstate $|y_s\rangle$ to $|y_s y_s\rangle$. Two descendant reference pairs carry the same grade, including the same error if the original grade was uncertain. For example, if the initial reference is $I/4$, two separate known positive-grade probes can return identical fair product signs when read against its descendants. Treating those readings as two independent calibrations gives a false precision. The local record can be replicated while the number of independent preparations remains one. [Matrix verification](check_reference.py) · [Network reference literature](https://doi.org/10.1103/3fv7-p8cs)

## Replace the reference with more matched science pairs

For the stated independent thermal preparation, **every entangled thermal point can be distinguished using a finite number of matched science pairs and real local measurements**. The exclusion applies even to correlated competitors with separable individual marginals. Conversely **every fixed number of pairs misses some entangled temperatures** arbitrarily close to the boundary. No assumption about the microscopic reality of a complex phase follows from either quantifier.

| Science parameter | Smallest coherent block established here | What the measurement excludes |
|---:|---:|---|
| $t=0.49$ | 3 pairs | Every source with separable marginals on all three named pairs. A two-pair counterfeit matches all real measurements. |
| $t=0.48$ | 7 pairs | The corresponding six-pair counterfeit still matches every accessible outcome. |

A real meter can compare the hidden phase parities of two pairs at a station, giving all parities relative to one sign in a block. Direct settings separately read the two real spin correlations. Positivity of their common joint sign law fixes which aggregate sign is compatible with sufficiently concentrated measured records. The constructed opposite-sign rivals survive increasingly close to the entanglement boundary as the block grows. Swapping pair labels at one station can destroy every **named** pair correlation while concealing the change from a permutation-insensitive instrument. Matched slots and coherent contacts across slots are substantive apparatus requirements. [Exact cutoffs through seven pairs](copy_thresholds.md) · [Proof for arbitrary finite widths](many_copies.md)

**Disposition.** A finite signed reference and a coarse real meter implement a reusable relational phase under the declared mapping. The proposed second read tests whether an apparatus kept the coarse or fine record. The optical data ground the entrance calibration. Neither the retained-reference experiment nor the collective thermal experiment has been performed in this program. The square read, tensor composition, ability to match the slots and preparation of one actual outcome still enter as stipulations. All thirteen physical identification gates remain open.

OpenAI Codex contributed the proposed extension and executable checks. Three same-family challengers independently tested the correlated-source bound, the reference and many-copy constructions, and the optical evidence. An independent enumeration of literal Bell words checked the three- and seven-pair endpoints. The [Lean check](SharedPhaseRead.lean) verifies the three-copy string inequality and two elementary bounds. The [region](region.md), [data](optics.md) and [collective](copy_thresholds.md) notes give separate replay instructions and scopes.
