# Can a fragment erase a record it cannot read?

**Candidate model.** Use three loop labels permuted by the root S₃ action, and M≥2 qutrit fragments with the same permutation action. Compare two label-preserving isometries on the same system, with the same fragment tensor factors. The operational tests distinguish (i) guessing the prepared basis label from accessible fragments, relative to a shared label frame, and (ii) restoring an unknown system state by acting on the system and accessible fragments. The second test uses an untouched dual qutrit at the root. The maximally entangled input and its final projection are invariant under the simultaneous gauge action. [Earlier one-marker test](record_access.md) · [Environment-assisted correction](https://arxiv.org/abs/quant-ph/0209025)

## Matched dephasing, opposite uses for one fragment

Write |Kₖ⟩=|k⟩⊗ᴹ. Both isometries send |j⟩ to |j⟩|τⱼ⟩, with

$$|\tau_j\rangle=\sum_{k=0}^{2}U_{kj}|K_k\rangle.$$

For a **copy** use U=I. For a **phase record** use Uₖⱼ=ω^[k=j]/√3, where ω=exp(2πi/3) and the exponent is 1 when k=j and 0 otherwise. The three columns are orthonormal because 1+ω+ω²=0. Both constructions commute with simultaneous relabeling. The equality phase avoids the orientation convention of an ordinary cyclic Fourier transform. One realization starts the phase-record fragments in the shared invariant state Σₖ|Kₖ⟩/√3, then compares j to the first fragment through a controlled phase. Preparing and distributing that coherent resource is an additional premise.

Discarding all fragments gives complete dephasing in both cases, for every input and every untouched reference. The encodings differ by a unitary on the three-dimensional environment code space, extendible by identity to its complement. This unitary is nonlocal across the fragments: it sends each product copy to a state of Schmidt rank three across every nontrivial fragment partition. The following distinction depends on **which fragments can actually be accessed**.

| One or more accessible fragments, at least one inaccessible | Copy | Phase record |
|---|---:|---:|
| Best label guess from those fragments alone | 1 | ⅓ |
| Best entanglement fidelity after deterministic system recovery using those fragments | ⅓ | 1 |

For the phase record, tracing out any one fragment leaves the accessible fragments identifying k and the system acted on by Dₖ=diag(ω^[j=k]). Each k occurs with probability ⅓ independent of the input. A single accessible fragment can control Dₖ† coherently by an equality comparison. This restores **every matrix element** of the original input, including correlations with the untouched reference. The correction exports no raw gauge label. It requires the fragment and system to interact in a common frame.

For the copy, the inaccessible fragment already distinguishes j perfectly. The residual system–reference state, even with all remaining fragments retained, is separable across the reference cut. Deterministic local recovery cannot create entanglement across that cut. Its overlap with a maximally entangled qutrit state is at most ⅓, attained by simply retaining the system. If all fragments and the system are coherently accessible, either complete isometry can be inverted on its image.

## Exact recovery bound for intermediate tags

For any unitary U in this code, a nonempty proper fragment subset leaves a classical flag k and an unnormalized diagonal filter Aₖ=diag(Uₖⱼ) on the system. With a uniform label prior the optimal guess is

$$G=\frac13\sum_k\max_j |U_{kj}|^2.$$

The optimal deterministic entanglement fidelity is

$$F_e=\frac19\sum_k\left(\sum_j |U_{kj}|\right)^2.$$

Indeed the contribution at k for recovery Kraus operators Bₗ is Σₗ|tr(BₗAₖ)|²/9. The triangle inequality for the vector of diagonal elements indexed by l, together with Σₗ Bₗ†Bₗ=I, bounds this by (Σⱼ|Uₖⱼ|)²/9. A diagonal rotation canceling the phases in the row attains it. This is the optimum for unrestricted flag-conditioned recovery; for the invariant examples the joint phase correction also respects the gauge action. Perfect recovery requires all entries of U to have modulus 1/√3. Perfect guessing requires a permutation with phases. The [independent state-vector replay](fragment_filters.py) tests both limits and intermediate covariant tags.

## What redundancy measures here

For an initially uniform system superposition, the reduced system and any nonempty proper set of fragments have state Σₖ |vₖ⟩⟨vₖ| ⊗ |k…k⟩⟨k…k| /3, where |vₖ⟩=ΣⱼUₖⱼ|j⟩. The three vₖ are orthonormal. In **both** encodings the system–fragment mutual information is log₂3 bits. For the copy, the redundant record concerns the original label. For the phase record it concerns a complementary system basis and supplies a correctable phase instruction. Specifying the measured observable and the allowable interventions is essential before using redundancy to infer what was recorded. [Record objectivity and spectrum broadcast structure](https://pubmed.ncbi.nlm.nih.gov/31012639/)

For independent probability q of regaining coherent access to each of M already-prepared fragments, with the access mask known, average optimal entanglement fidelities are ⅓+(⅔)qᴹ for the copy and ⅓+(⅔)[1−(1−q)ᴹ] for the phase record. Label-guessing probabilities have these expressions interchanged. For M=4 and q=½ the recovery probabilities are 3/8 and 23/24. The comparison assumes ideal control on the surviving registers and the same chance of access for both encodings.

**Ontological scope.** The same loop channel and the same amount of system–fragment mutual information coexist with different recoverability and different records of a specified observable. These are distinctions between physical measurement models that interventions can test. They do not decide whether one outcome is occupied in an interpretation that reproduces all the joint probabilities.

**Checks.** [Lean 4.19](fragment_test/FragmentRecovery.lean) verifies the triangle-root cancellation, the loss of copy coherence, and the phase correction on all nine system matrix units. PCP-OS evaluated the four-fragment access model. Independent Bell-state contractions covered both encodings and all 16 access masks; all 164 values in the four plotted curves agree within one part per million. The reference is excluded during recovery and reunited with the system for the final neutral binary measurement. [Guest, independent replay and receipt](fragment_test)

![Recovery of the unknown qutrit and guessing the original label versus fragment access](fragment_test/fragment_recovery.svg)
