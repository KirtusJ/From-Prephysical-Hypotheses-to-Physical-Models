# Separated adversarial challenge of the conservative real-network bound

**Reader:** `/root/audit14_repo_delta`, a separate task lane within the same model family. **Disposition:** no mathematical counterexample or invalid inference found under the stated E1 assumptions. This is source-aware mathematical scrutiny, not external or human certification. I did not alter the base proof or conduct a numerical search.

Reviewed `analytic_network_bound.md`, SHA-256 `6a86b7595187b0d9fa8f41f9aa66daf1faa69dc6c47c00bd227f9445fd18e8d3`, including its expanded SOS derivation. I opened the primary [Renou et al. PDF](https://arxiv.org/pdf/2101.10873), which identifies itself as arXiv:2101.10873v2, and checked Appendix E, E1/E3 and the dilation paragraph; Appendix G, G13–G19. The versioned PDF endpoint failed, while the unversioned primary PDF succeeded. The new conservative constant is the audit's derivation, not a bound attributed to that paper.

## 1. Common observables and the unconditional state

E1 uses the same Alice and Charlie measurement operators for every Bob outcome. Bob's label enters the score through signs, not through a physical change to their analyzers. Therefore the selected D_i, K_A and K_C are common across b, which is essential to the last averaging step. If an experiment instead allowed Bob-dependent local measurement changes, this particular E1 proof would not automatically apply.

Tracing out Bob after forgetting all his outcomes leaves a real separable AC state. Conditional AC states may be entangled; the proof does not require conditional independence. For a real symmetric density matrix ρ and a real antisymmetric bounded operator K, Tr(ρK)=0. Product terms therefore give Tr[(ρ_A⊗ρ_C)(K_A⊗K_C)]=0, and averaging preserves zero.

Shared classical λ introduces no missing independence assumption. In the written E1 model the operators are already common. Even if measurements are explicitly indexed by a shared classical flag, one can apply the argument to each λ-component and then average the resulting linear score bound. Equivalently, classical flags can be included in block-diagonal local spaces. This does not admit a shared coherent quantum flag.

## 2. Real dilation and purification

The required simultaneous real dilation can be made explicit. A real symmetric contraction A has the real symmetric involution

\[
\widehat A=\begin{pmatrix}A&\sqrt{I-A^2}\\ \sqrt{I-A^2}&-A\end{pmatrix}
\]

on H⊕H. Every setting uses the same embedding ψ↦(ψ,0), while its dilated observable uses its own A. Applying this construction locally to all Alice and Charlie settings preserves all joint correlations and real separability of the unconditional AC state. No setting-dependent preparation is introduced. Bob need not be dilated for the argument; his complete POVM/instrument supplies a positive conditional-state ensemble whose average is the unconditioned marginal.

Each conditional real density matrix has a real purification. Its choice can vary with b because K_A and K_C act trivially on the purifier and every expectation reduces to the same original AC observable. One must not claim that the average of arbitrarily chosen purifications is separable; the proof never needs that stronger, generally unjustified statement.

## 3. SOS and transport estimates checked directly

For any one of the three signed CHSH pairs let A,B be the signed Alice involutions and F=(C_++C_-)/√2, G=(C_+-C_-)/√2. Direct expansion gives F²+G²=2I and {F,G}=0. Hence

\[
2\sqrt2I-\sqrt2(AF+BG)=\frac{(A-F)^2+(B-G)^2}{\sqrt2}.
\]

Each pair gap is nonnegative, and its residual-square sum is at most √2 d_b=e_b². The identity

\[
\{A,B\}\psi=(A+F)(B-G)\psi+(B+G)(A-F)\psi
\]

is exact, using only cross-party commutation and {F,G}=0. Bounding each residual by e_b yields the claimed a=2(1+√2). The six original Charlie settings are paired correctly: (1,2), (3,4), (5,6). The selected D_1,D_2 come from the first pair and D_3 from the second pair; their mutual anticommutation is neither needed nor established.

For Q={A_i,A_j}, ||Q||≤2. Insert A_kψ=s_kD_kψ+(A_k−s_kD_k)ψ and commute Q past D_k. This gives ||QA_kψ||≤(√2a+2)e_b=(6+2√2)e_b. Expanding the displayed three-term anticommutator identity for the forward plus reversed Alice product verifies every sign. Its two transported terms and one untransported term give

\[
r=\tfrac12[2(\sqrt2a+2)+a]=7+3\sqrt2.
\]

The squared-norm lower bound uses ||K_A||≤1 and ||A_1A_2A_3ψ||=1, so it remains valid even when its right side becomes negative. There is no hidden small-gap assumption.

## 4. Triple-product signs and the final average

Transporting D_1D_2D_3 from right to left produces error coefficients 2,√2,1 and the reversed Alice product. Since s_1s_2s_3=−1 for every Bob label,

\[
D_1D_2D_3\psi\approx-A_3A_2A_1\psi,
\qquad
D_3D_2D_1\psi\approx-A_1A_2A_3\psi.
\]

Subtracting therefore gives K_Cψ≈K_Aψ, with q=3+√2; the sign is correct. Skew-adjointness gives E_b=−⟨K_Aψ_b,K_Cψ_b⟩, so E_b≤−1+(2r+q)e_b. Here 2r+q=17+7√2.

The proof then uses the full ensemble, with Σ_b p_b=1 and Σ_b p_bE_b=0. Cauchy–Schwarz gives

\[
1\le(17+7\sqrt2)\sqrt{\sqrt2\sum_b p_bd_b}
=(17+7\sqrt2)\sqrt{\sqrt2(6\sqrt2-T)}.
\]

No branch is discarded or reweighted, and zero-probability outcomes cause no division. This is the unnormalized joint-correlation score T, not an unweighted sum of conditional CHSH values. The exact algebra √2(17+7√2)²=476+387√2 checks. Its denominator is below 1100, so the stated weaker strict rational-gap inequality also follows.

## Boundary of acceptance

The claimed conservative bound is supported for real positive states/effects with ordinary tensor composition and the E1 source structure; the argument actually needs only a real-separable unconditional AC state and the fixed local analyzers. All norm constants are dimension independent, and the bounded-operator argument extends to ordinary trace-class states on real infinite-dimensional Hilbert spaces.

The proof does not establish the optimal real bound, independently reproduce the SDP value 7.6605, exclude every real representation, or infer a laboratory's source structure from observed marginals. These limitations are already preserved by the base proof. I recommend retaining the explicit common-observable and local-dilation explanations above whenever the statement is exported without E1 beside it; they are scope clarifications, not repairs to a failed inequality.
