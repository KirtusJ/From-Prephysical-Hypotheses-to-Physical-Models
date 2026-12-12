# What does a lost orbit return tell us about a record?

**Candidate measurement model.** Prepare the equal superposition of the n representative labels of a single conjugacy orbit. A controlled interaction preserves the basis labels. Let F be the probability of returning to the initial calibrated superposition after the interaction, with the marker discarded. Let G be the best probability of guessing the original representative from the accessible marker, given uniform prior odds. G with an unrestricted measurement presupposes a reference that gives meaning to the names of representatives. These are different experimental resources from an invariant orbit pointer. [Previous instrument test](native_orbit_detector.md) · [Multipath discrimination background](https://doi.org/10.1103/PhysRevLett.116.160406)

## A sharp upper bound, and when the return fixes the information

For a controlled label-preserving interaction,

$$G\;\leq\;\frac{(\sqrt F+\sqrt{(n-1)(1-F)})^2}{n}.$$

To see this, dilate the guessing measurement to orthogonal marker outcome projectors Πⱼ and purify any inaccessible subsystem for the proof. On the joint space let P project the label register onto the equal superposition, and let Q project onto the event that the marker guess equals the label. Then QPQ=Q/n, because different outcome projectors are orthogonal. The operator norms of QP and Q(I−P) are 1/√n and √(1−1/n). Applying the triangle inequality to QΨ gives the bound without optimizing the return phase. The symmetric tags with Gram eigenvalue nF on the uniform vector and n(1−F)/(n−1) on its orthogonal complement attain the bound at every F. Their positive Gram square root gives tag vectors; guessing in the coordinate basis attains the stated probability. [Projector uncertainty background](https://arxiv.org/abs/0707.4450)

For **pure, fully accessible covariant tags**, there is more information. Let M be the n-by-n tag Gram matrix. Transitivity makes the diagonal of √M constant, d=Tr(√M)/n. The optimal success is d². Indeed, if S is the sum of the tag projectors, measuring the normalized frame S^(−1/2)|tagⱼ⟩ on its support attains d². The positive operator d√S/n majorizes each prior-weighted tag projector and has trace d², proving optimality. The same argument covers singular Gram matrices using the inverse on the support. [Square-root measurements for symmetric ensembles](https://arxiv.org/abs/quant-ph/0211111)

The uniform direction has eigenvalue nF and the other eigenvalues sum to n(1−F). On the two- and three-member S₃ orbits the action is transitive on ordered pairs of distinct labels, so all off-diagonal Gram entries coincide and are real. Under these purity, covariance and access assumptions **the upper bound is an equality**. On the six-member free orbit the other eigenvalues can concentrate on the permutation-sign direction. The tight lower bound there is (√F+√(1−F))²/6, since the sum of square roots of the remaining eigenvalues is at least the square root of their sum. It is attained by tags √F |neutral⟩ + sgn(h)√(1−F) |sign⟩, with h the unique group element carrying a chosen base label to that representative.

For example, F=1/6 on the free orbit permits optimal guessing anywhere from about 0.290893 to 1 in this pure covariant family (interpolate the Gram matrices for intermediate values). The endpoints can be distinguished without assigning names to individual representatives. For two independently prepared markers at the same root, test the antisymmetric subspace: its probability is (1−Tr ρ²)/2 for the averaged marker state ρ. It gives 5/36 for the sign-direction tags and 5/12 for the orthogonal tags. This comparison needs two identically prepared markers and a common gauge action. [Explicit Gram matrices and calculation](marker_access.py)

## PCP-OS discrimination check

PCP-OS computed the saturating curves for orbits of sizes 2, 3 and 6; independent optimal-discrimination checks matched 363 plotted probabilities within one part per million. In the six-label example the sign-only pure tag at F=0 leaves identical marker density matrices, so even a complete loss of return can occur with G=1/6 and zero loop–marker entanglement. [Guest, discrimination replay and receipt](record_bound)

![Maximum marker guessing probability at fixed orbit return](record_bound/tag_tradeoff.svg)

## Equal reduced channels, different accessible records

Take an S₃ orbit of three labels j, with the marker transforming by the same permutations. Prepare a marker and dual partner in their invariant maximally entangled state. Controlled by j, apply a diagonal phase ω=exp(2πi/3) to marker component j and leave the other two untouched. The controlled gate is a gauge-invariant degree-one phase operation. The conditional joint marker states have inner products (1+ω+ω²)/3=0 for different labels. Thus the complete reduced channel on the loop labels dephases in their basis, exactly as a direct orthogonal copy would. The equal-superposition return is 1/3 in either case.

Yet each conditional **marker alone** has state I/3. Any measurement of that marker gives guessing probability 1/3, even with a calibrated frame. A direct orthogonal copy makes G=1 possible with the frame. In the phase circuit the joint marker and partner also permit G=1. Preparing the invariant purification makes explicit where the missing information resides and respects the joint gauge constraint. A gauge-invariant scalar measurement on one transitive marker ensemble, without a frame, has identical statistics for all representatives regardless of its raw distinguishability.

This counterexample matches the entire loop channel, so adding more loop-only output settings cannot distinguish the preparations. Restoring a known input by preparing it afresh also restores its return probability. Reversal of an unknown coherent input, or preservation of its correlations with an untouched reference, is a stronger claim.

**ACR disposition.** Loss of return bounds accessible label information from above; without an access and purity model it supplies no generally positive advantage over chance. A representative record concerns frame-relative labels, while the orbit label itself is invariant. These calculations specify which measurements distinguish the proposed record mechanisms. They supply no test of a single occupied outcome if that stipulation leaves the entire joint measurement model unchanged.

**Formal verification scope.** [Lean 4.19 with mathlib](record_bound/RecordBound.lean) checked the scalar inequalities for the complementary upper frontier on F given G and optimality of its symmetric seeds. The joint-projector proof above bounds G given F, including returns below 1/n. The six-label lower envelope uses the additional pure covariant Gram-matrix argument.
