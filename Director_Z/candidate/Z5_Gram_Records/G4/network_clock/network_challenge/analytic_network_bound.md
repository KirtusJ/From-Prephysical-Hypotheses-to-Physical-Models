# Conservative analytic network bound and its proof challenge

**Status:** fresh source-aware derivation, separately scrutinized by the parent reviewer within the same model family; not an SDP replay, not a novelty claim, not a laboratory result, and not externally independent verification. Its standard sum-of-squares input is Renou et al., arXiv:2101.10873v2 Appendix G, Eqs. (G13)–(G19), derived explicitly below. The intermediate bounds are deliberately loose. They provide an alternative way to exclude the ideal value without adopting the reported decimal 7.6605.

## Precise statement

For a real network distribution of Eq. (E1), including arbitrary shared classical randomness, define T using the unnormalized joint correlators and Bob labels of Eq. (E3). Then

\[
T\le 6\sqrt2-\frac{1}{\sqrt2(17+7\sqrt2)^2}
=6\sqrt2-\frac1{476+387\sqrt2}.
\]

In particular the weaker rational-gap bound T < 6√2−1/1100 follows. This is much weaker than 7.6605, but has an explicit positive gap and requires neither an SDP nor a condition that Bob's outcome probabilities be near 1/4. Real POVMs can first be dilated to projective measurements as explained after (E1).

The essential network consequence is that, after Bob's outcome is forgotten, the AC state is real separable:

\[
\tau_{AC}=\sum_\lambda p_\lambda\,\tau_A^\lambda\otimes\tau_C^\lambda.
\]

This consequence holds for (E1). It does not hold for an arbitrary shared quantum source. Measurement settings are independent of λ and sources; Alice and Charlie operations are local, while Bob may jointly measure B1B2.

## Definitions and SOS estimates

Write Alice's real symmetric dichotomic observables as A1,A2,A3 (in the paper's order Z,X,Y). Let Charlie's six real symmetric dichotomic observables be C1,…,C6. Define

\[
D_1=(C_1+C_2)/\sqrt2,\quad
D_2=(C_1-C_2)/\sqrt2,\quad
D_3=(C_3-C_4)/\sqrt2.
\]

All Di are real symmetric with norm at most √2. For each populated Bob label b=(b1,b2), set

\[
s_1=(-1)^{b_2},\qquad s_2=(-1)^{b_1},\qquad
s_3=-(-1)^{b_1+b_2}.
\]

Thus s1 s2 s3=−1 for every b. Choose a real purification |ψb⟩ of the normalized conditional AC state; all observables act trivially on the purifier. Define

\[
d_b=6\sqrt2-\langle\psi_b|\widehat T_b|\psi_b\rangle\ge0,
\qquad e_b=\sqrt{\sqrt2\,d_b}.
\]

Here T̂b is the sum of the three signed CHSH operators, so that the observed unnormalized Tb=pb⟨T̂b⟩. To make the norm estimates explicit, take any of the pairs (i,j)=(1,2),(1,3),(2,3), with corresponding Charlie setting pair (C₊,C₋)=(C₁,C₂),(C₃,C₄),(C₅,C₆). Write

\[
A=s_iA_i,\quad B=s_jA_j,\quad
F=(C_++C_-)/\sqrt2,\quad G=(C_+-C_-)/\sqrt2.
\]

Each A and B is an involution. Both F and G have norm at most √2; exact expansion using C₊²=C₋²=I gives F²+G²=2I and {F,G}=0. Alice's operators commute with Charlie's. The signed CHSH operator for this pair is ℬ=√2(AF+BG), and its sum-of-squares identity is

\[
2\sqrt2I-\mathcal B
=\frac{(A-F)^2+(B-G)^2}{\sqrt2}. \tag{SOS}
\]

Therefore its gap is nonnegative. Its conditional gap is at most d_b, the sum of the three nonnegative pair gaps, so

\[
\|(A-F)\psi_b\|^2+\|(B-G)\psi_b\|^2
\le \sqrt2d_b=e_b^2.
\]

In particular each residual has norm at most e_b. The exact residual identity

\[
\{A,B\}\psi_b
=(A+F)(B-G)\psi_b+(B+G)(A-F)\psi_b
\]

uses {F,G}=0 and cross-party commutation. It implies

\[
\|\{A,B\}\psi_b\|\le2(1+\sqrt2)e_b.
\]

Signs have unit modulus, so this is the same anticommutator norm as for A_i,A_j. For the selected D₁,D₂ use the first pair's residuals; for D₃ use the second pair's G residual. In this way direct expansion, equivalently Eqs. (G13)–(G19), gives

\[
\|(D_i-s_i A_i)|\psi_b\rangle\|\le e_b,\qquad
\|\{A_i,A_j\}|\psi_b\rangle\|\le a e_b,
\quad a=2(1+\sqrt2),\quad i\ne j.
\]

The corresponding pairwise Charlie settings are used for each Alice pair. No claim that Charlie's three chosen Di anticommute with one another globally is needed: only each original setting pair's F,G anticommute exactly.

## Two antisymmetric operators

Define the real antisymmetric matrices

\[
K_A=\frac{A_1A_2A_3-A_3A_2A_1}{2},\qquad
K_C=\frac{D_1D_2D_3-D_3D_2D_1}{2}.
\]

Because each Ai is an orthogonal involution, ||KA||≤1. Since the state τAC is real separable and each local density matrix is symmetric,

\[
\operatorname{Tr}[\tau_{AC}(K_A\otimes K_C)]=0. \tag{1}
\]

We next show that every nearly ideal conditional branch forces that expectation near −1, with bounds uniform in b and in dimension.

First transport one extra Alice operator through its approximately matching Charlie operator. Since Alice and Charlie operators commute and ||{Ai,Aj}||≤2,

\[
\|\{A_i,A_j\}A_k|\psi_b\rangle\|
\le (\sqrt2 a+2)e_b
=(6+2\sqrt2)e_b. \tag{2}
\]

The exact noncommutative identity

\[
A_1A_2A_3+A_3A_2A_1
=\{A_1,A_2\}A_3-A_2\{A_1,A_3\}+\{A_2,A_3\}A_1
\]

therefore implies

\[
\|(K_A-A_1A_2A_3)|\psi_b\rangle\|
\le r e_b,\qquad r=7+3\sqrt2. \tag{3}
\]

The norm of A1A2A3|ψb⟩ is one, while ||KAψb||≤1. Consequently

\[
\|K_A\psi_b\|^2\ge1-2r e_b. \tag{4}
\]

This inequality remains valid if its right side is negative; no small-error assumption was introduced.

Next substitute Diψb≈siAiψb from right to left in a product of three Di. The three errors have coefficients at most 2, √2 and 1. The product of signs is −1, so

\[
\|(D_1D_2D_3+A_3A_2A_1)|\psi_b\rangle\|
\le q e_b,\quad q=3+\sqrt2,
\]

and the reversed product obeys the same bound. Subtracting them gives

\[
\|(K_C-K_A)|\psi_b\rangle\|\le q e_b. \tag{5}
\]

In these equations, each KA and KC is implicitly tensored with the identity on the other party and purifier. Since KA is antisymmetric, its conditional expectation obeys

\[
\begin{aligned}
E_b&=\langle\psi_b|K_AK_C|\psi_b\rangle\\
&=-\langle K_A\psi_b,K_C\psi_b\rangle\\
&\le-\|K_A\psi_b\|^2+q e_b\\
&\le-1+(2r+q)e_b=-1+(17+7\sqrt2)e_b.
\end{aligned} \tag{6}
\]

The inner products are real. A complex purification is unnecessary; alternatively the same estimate applies to real parts.

## Average the outcomes without postselection

Use (1), sum (6) with probabilities pb, and apply Cauchy–Schwarz:

\[
\begin{aligned}
1&\le(17+7\sqrt2)\sum_b p_b e_b\\
&\le(17+7\sqrt2)\sqrt{\sqrt2\sum_b p_b d_b}\\
&=(17+7\sqrt2)\sqrt{\sqrt2(6\sqrt2-T)}.
\end{aligned}
\]

Squaring proves the claimed bound. Outcomes with pb=0 simply contribute zero. In particular, no claim of conditional independence after Bob's entangling read is used; the argument depends on the separability of the unconditional AC state.

## Scope challenge checklist

- A real shared quantum flag can violate (1); it is outside E1 and defeats any claim against all real representations.
- Shared classical λ is already included because real separable AC marginals still give (1).
- Outcome-dependent filtering would invalidate the final unconditional average and is forbidden by this derivation.
- Setting-dependent sources or nonlocal Alice/Charlie measurement operations would not have the stipulated E1 form.
- The bound does not identify a laboratory's hidden state or certify source independence from observed marginals.
- This proof is an audit derivation. The parent reviewer separately re-derived its transport estimates and averaging step and found them sound under the stated E1 premises. That same-family review and the finite algebra checks do not amount to external certification; finite examples alone would not prove the dimension-independent claim.
