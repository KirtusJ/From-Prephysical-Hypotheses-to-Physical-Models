STRENGTHENED: S2 closure (SPECIFICATION 2.1) from "if" to "if and only if", in both orders; the "one degree" clause of S2/D3 is shown necessary. Extension to A⊗B is false as first guessed (counterexample kept).

CONTROL. Aψ/√2 = (1/√2, 1/√2); squared moduli 1/2 and 1/2.

ORIGINAL. "If A is a class step of degree d_A and every C_x has degree d_C, then (A ⊗ I)·Σ_x |x⟩⟨x| ⊗ C_x is a class step of degree d_A·d_C."

NEW (Theorem). Let A be a class step (gains in μ_M, degree d_A) on W. Let C_x ∈ ℂ^{R×R} be arbitrary, and W = Σ_x |x⟩⟨x|⊗C_x. Then X = (A⊗I)W is a class step (gains in μ_M) iff every C_x is a class step with gains in μ_M, all of one degree c. Then deg X = d_A·c. The same holds for X′ = W(A⊗I). Corollaries: (i) a vertex-controlled register permutation (with μ_M gains) composed with the walk is always in the class, of degree d_A; (ii) (A⊗B)W is in the class iff every B·C_x is a class step, all of one degree. For deg B ≥ 2 this can fail with common-degree C_x: A = I, B = C_0 = C_1 = H gives I⊗2I.

PROOF. Lemma: a square matrix Y with entries 0 or of unit modulus and Y*Y = D·I is a class step of degree D. Column j has squared norm D equal to its number of non-zero entries. Y*Y = DI gives YY* = DI for square Y, so the same holds for rows. (So D1's count clause follows from its other two.)
- Blocks: X_{(y,x)} = A_{yx}C_x and X′_{(y,x)} = C_yA_{yx}. Each entry is a single product.
- (⇐) Every entry is 0 or a product of M-th roots. Since A*A = AA* = d_A I, X*X = W*(A*A⊗I)W = d_A⊕C_x*C_x = d_A c I, and X′X′* = d_A⊕C_yC_y* = d_A c I. Apply the Lemma.
- (⇒) Every column and every row of A has a non-zero entry, so C_x = A_{yx}^{-1}·(block): its entries are 0 or in μ_M. If X*X = DI, then C_x*C_x = (D/d_A)I for every x (for X′, use X′X′* = DI). The Lemma on each C_x gives c = D/d_A ∈ ℕ, the same for all x.
- Corollary (ii) is (A⊗B)W = (A⊗I)·⊕_x(BC_x). ∎ All PROVED.

PREDICATES (exact Gaussian-integer arithmetic, seed 20261113)
`python3 prog/closure_iff.py <abs>/result_closure_iff_run1.txt`
- P0: hypothesis tested per A. 4 of 5 qualify; the non-class A is skipped.
- P1 and P2 (both orders), E1: exhaustive, M = 4, |R| = 2, N = 2, 390,625 pairs × 4 A's; 5,120 qualify. PASS.
- P1 and P2, E2: M = 2, |R| = 3, 200,000 sampled; 50,281 qualify. PASS.
- P4 control: E1 PASS (4,096). E2 FAIL, kept. Over {0,±1}, 3×3 class steps exist only in degree 1, so the control cannot occur. The fault is the control's design.
- P3, (A⊗B)W with the same condition on C_x: FAIL for B = H and B = Hi, kept. This refutes my extension guess; it does not touch the theorem.

`python3 prog/closure_AB.py <abs>/result_closure_AB_run1.txt`
- P3′ (condition on BC_x), 9 (A,B) pairs: PASS.
- P5 counterexample: PASS.

Both programs were rerun in rerun/, byte-identical after the command line.

COMPUTED: N = 2, |R| ≤ 3, M ∈ {2,4} only.
UNPROVED / not attempted: tasks (a) and (c). Lean not attempted.

FILES (/tmp/claude-0/s/848288062034/scratchpad/build_z5_whole_2/): NOTES.md, FINDINGS.md, REPORT.md, prog/closure_iff.py, prog/closure_AB.py, result_closure_iff_run1.txt, result_closure_AB_run1.txt, rerun/.
