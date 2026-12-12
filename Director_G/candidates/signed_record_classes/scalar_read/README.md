# G6 candidate ontology — givens and stipulations, partial v0.1

## When a local terminal read must give the square

The [finite-bank follow-up](protected_banks.md) establishes the required locality from protected-port comparisons with coherent padding. It also gives an eight-mode test on which both the five-mode and residue rivals fail, and a separate sufficient continuity condition on a fixed bank.

On the stipulated signed carrier, **six real modes** suffice to determine the probability of every resolved outcome from a sharp, normalized preparation. With quarter-turn phases, **four complex modes** suffice. Both results require the following operational premise. When two preparations give a specified port exactly the same amplitude, its absolute probability per launch agrees across those preparations. Each port may initially have its own response function. A normalized complete read with dark empty ports then gives $P_i=|z_i|^2$ on every admitted state.

With five real modes or three complex modes, explicit positive alternatives obey the same premise, normalize on every allowed state, and disagree at attained amplitudes. These are sharp thresholds for a menu that realizes the full individual amplitude alphabet. At very small mode counts the attainable alphabet itself collapses. The thresholds count resolved modes at the read, independent of the number of gates needed to prepare a state. [Proof and counterexamples](proof.md)

### What changes for S3

The candidate's original S3 stipulates a sum of squares over distinct record classes. Within this carrier, if each pair (port, mark) is a resolved coordinate, the signed sum of coherent route amplitudes supplies its $z_i$. The theorem fixes its absolute probability. Ignoring the mark in a complete read then gives the port probability by summing those mutually exclusive outcomes. This derives the **form of S3 on these normalized preparations** from the amended premises below. When individual marks are inaccessible, identifying the coarse detector with that marginal is an additional physical assumption. [Original candidate and stipulations](../README.md)

| Status in this conditional extension | What it contributes |
|---|---|
| Given | A sharp preparation, named resolved modes, a repeatable ensemble, and absolute frequencies with every original launch accounted for. |
| Stipulated coherent dynamics | Signed amplitudes combine under programmable balanced matchings and signed permutations. The complex variant adds the phase $i$. Orthogonality of the gates fixes which amplitude vectors are preparable without assigning probabilities to their components. |
| Stipulated read | One exhaustive terminal outcome per launch. Each port's absolute probability depends only on its own amplitude across the named preparations. A dark blank has zero response. |
| Derived | The port functions coincide and are insensitive to sign or native phase at fixed squared magnitude. Their unique values are squared amplitudes. Known nonzero dark baselines instead give an affine response with a common slope. |
| Open | Why nature implements this read, why one event occurs, whether inaccessible marks admit the same pooling, and how a physical system realizes the signed carrier and its clock. |

This is a kinematic result for two exact arithmetic sectors. The preparation menu already contains a norm-preserving dynamics. An ensemble of definite marks, a classical counting measure on paths, and a physical outcome process each require their own correspondence. Deriving the probability function here does not settle those choices.

## An operational distinction that survives every spectator test on six real modes

Consider real dyadic unit vectors at an even clock. Reduce each coordinate modulo three. Division by two is invertible there. Assign equal probability to the coordinates with nonzero residues and zero probability to the others. Since every nonzero square in this field is one, the number of surviving coordinates is either one or four. This defines a normalized, dark, signed-permutation-covariant read. Mixing it with a positive fraction of the ordinary square gives a strictly positive probability at every nonzero amplitude.

Every dyadic orthogonal operation acting separately within a fixed block of modes and its complement preserves the block probability under this alternative. Each of the two residue blocks preserves its squared norm modulo three and whether it is zero. If both are nonzero there are four occupied residues altogether. Each side contains one, two or three of them, so its residue count modulo three determines its count exactly. If either block is zero the block probability is already zero or one. In particular every late operation confined to the other five modes leaves the target probability unchanged. One can use the ordinary square on the odd-clock sector as a separate read. The block statement above concerns dyadic operations in the even-clock sector.

Yet the two preparable states
$$
 (1,6,3,3,3,0)/8,\qquad (1,7,3,2,1,0)/8
$$
have the same first coordinate and give first-port probabilities **1 and 1/4** under the residue read. Squaring gives **1/64 in both**. The first spectator vector reduces to zero modulo three and the second has nonzero residue, so an invertible dyadic spectator operation cannot connect them. Comparing absolute first-port counts in these two preparations tests an assumption that same-preparation spectator interventions alone cannot establish. On mixtures the rule can be extended by averaging over specified preparations. Equating all ensemble decompositions of a density matrix would impose a further requirement. The replay checks all 252 finite-field unit vectors and all 64 block partitions. [Arithmetic replay](check_scalar.py)

The residue read has a separate, sharp experimental weakness. For $D=2^k$ with $k\ge3$, the state $(D-1,1,a,b,c,0)/D$ exists because $a^2+b^2+c^2=2D-2$ is 6 modulo 8. These states approach the first basis state. For odd $k$ the first numerator and the second are both nonzero modulo three, hence four residues survive and the first port gets $1/4$. For even $k$ its numerator is divisible by three and it gets zero. At the basis state it gets one. Even continuity at this single sharp preparation would exclude the residue law. Applying it to a laboratory circuit consequently requires a word-level correspondence precise enough to fix the residue. An amplitude interval alone gives no stable prediction for this sequence.

Z6's separate instrument theorem concerns a controlled register write. Exact controls there show why a phase kick can change the walker's state while writing no distinguishable mark, and why a perfect copy of a diagonal mixture can leave that state unchanged. [Instrument readback and corrected operational criterion](instruments.md)

## A six-mode comparison using only two four-mode mixers

Prepare the integer numerator vector $F=(7,3,1,1,2,0)$ at common denominator eight. Keep the fifth coordinate $2/8$ fixed. A four-mode Walsh on the first four entries gives $(6,2,4,2)$. A second Walsh on the resulting entries $(6,2,2,0)$ gives $(5,3,3,1)$. Up to a permutation of the unprotected outputs the second terminal frame is $G=(5,3,3,1,2,4)$. The two composite gates are identity on the protected coordinate. A literal physical bypass at intermediate times would need separate hardware verification. Interleave the two settings and compare the protected count per independent launch at a matched terminal time. Preserve a miss as a counted outcome if the read is inefficient.

| Candidate read at the protected output | F | G |
|---|---:|---:|
| Square | 1/16 | 1/16 |
| Normalize the fourth powers across outputs | 4/625 | 4/265 |
| Normalize the five-mode denominator rule across six outputs | 3/16 | 3/20 |

For this experiment, normalization of each histogram by its detected total can conceal setting-dependent losses. The first-column equality tests a particular operational premise about the response. The predictions in the second and third rows specify two concrete alternatives. The preceding modulo-three example gives a distinct reason to compare preparations beyond a single late intervention. [Gate and probability checks](check_synthesis.py)

### A finite calibration with a sharp error bound

Suppose a common dark scalar score is independently transferable between these preparations. Let $S_{abcdef}$ denote the sum of six such scores at numerators $a,b,c,d,e,f$ over eight. Five preparable rows give the identity
$$
16 f(1/4)=-3S_{004444}-4S_{012355}-4S_{013336}
             +4S_{022246}+8S_{123345}.
$$
If every row sum differs from one by at most $\epsilon$, then $|f(1/4)-1/16|\le 23\epsilon/16$. The factor is optimal even using all nine unordered normalized rows of the six-mode eighth grid. An attaining perturbation in units of $\epsilon/64$, ordered by numerator zero through eight, is $(0,87,92,15,-16,-129,-196,-217,0)$. Every row residual has magnitude at most $\epsilon$, while the quarter-amplitude error is $92\epsilon/64$. A sufficiently small positive $\epsilon$ preserves nonnegativity. The bound concerns a shared score with controlled errors. A data table made by normalizing every row to one does not establish transferability. [Exact coefficient and perturbation checks](check_scalar.py)

## Physical comparison and limits

In the ETH Zürich trapped-ion archive, keeping the fluorescence analyzer fixed and selecting three preceding bright preparations gives **35,356/104,807**, **35,409/104,984** and **35,578/105,184** bright outcomes. The nominal pulses give the bright state squared amplitude $1/3$ in all three settings. A read that normalizes fourth powers over the three level amplitudes predicts $2/7,2/7,1/5$. The observed three fractions are close to one another. The detector combines a coherent two-level dark subspace, and ideal pulse probabilities differ measurably from the data in a second panel. Relating this experiment to the six-mode protocol requires a calibrated preparation and measurement model. [Count audit, selection rules and second panel](ion_counts/README.md) · [Leupold et al.](https://doi.org/10.1103/PhysRevLett.120.180401) · [Author archive](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html)

The program's earlier protected-record proof compares preparations and tracks the persistence of a record marginal with clean padding. Its four-port experiment uses continuity and an addressed mixer that generates a dense orbit. Its site detector starts with a common function of summed site mass. The present proof uses a fixed finite arithmetic carrier and absolute resolved-port probabilities. Gleason's theorem instead fixes a preparation and asks for consistent measures across projection bases. Mushtari already identified six as a distinguished dimension for a different question concerning two-valued measures on rational projectors. [Protected-record theorem](../../../Protected_records_and_coordinate_weights.md) · [Four-port experiment](../../../A_protected_fourth_port_and_balanced_pair_mixers.md) · [Dyadic site scores](../../../Local_writes_and_dyadic_site_scores.md) · [Gleason](https://doi.org/10.1512/iumj.1957.6.56050) · [Mushtari](https://www.mathnet.ru/eng/ljm128)

## Verification

Run `python -IB check_scalar.py` and `python -B check_synthesis.py`. The Lean 4.19.0 replay `lake env lean SixModeFrame.lean` uses mathlib revision `c44e0c8`. It checks the decreasing odd triples and induction given the three-square completions. The base calibration, arithmetic representation theorems, all-clock assembly and physical correspondence have the distinct evidentiary scope described in the [proof](proof.md). Separate same-family challengers derived a five-mode rival, alternate six-mode arguments and a finite row-rank test, and challenged the complex extension. The count comparison was extracted separately and replayed on the original data.
