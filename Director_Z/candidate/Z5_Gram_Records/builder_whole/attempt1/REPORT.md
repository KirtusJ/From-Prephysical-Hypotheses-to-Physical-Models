STRENGTHENED: D8 (one homogeneous step), now proved for general N, d, d_C, |R| and root-of-unity gains, with its clock length condition weakened.

Control: A = H·diag(1,i) = [[1,i],[1,−i]]. The entries are fourth roots, two per row and per column. A*A = [[2,0],[0,2]] = 2I. YES (P0 PASS).

Original: "L ≥ k + N(N − 1) + 2 ... Within the window, the walker's reduced state then evolves by U alone ... This is an argument written after the challenge and not yet computed." Gap: as worded, the f=1 block "applies the instrument" and so has degree d_C, while the other blocks have degree d·d_C. Two completions:
- (i) B_k = (A⊗I_R)G ⊗ I_{R′};
- (ii) B_k = G ⊗ I_{R′} ⊗ A on a padding copy W′.

Here G = Σ_x |x⟩⟨x| ⊗ C_x, and f=0 uses C in place of G.

New statement (D8′). Assume 0 ≤ k ≤ L−1. Then:
- (1) X is a class step of degree d·d_C, with gains of order dividing lcm(M_A, M_C).
- (2) The walker state is U^t|w0⟩⟨w0|U^{−t} for t ≤ k. For k+1 ≤ t ≤ k+L it is U^{t−k}Φ_f(σ_k)U^{−(t−k)} under (i), or U^{t−k−1}Φ_f(σ_k)U^{−(t−k−1)} under (ii). Here Φ_1(s)_{xy} = s_{xy}⟨C_y r0, C_x r0⟩/d_C and Φ_0 = id.
- (3) So F3's window holds whenever L ≥ max(k+1, N(N−1)+2). This is weaker than D8's bound for every k ≥ 1.

Proof (full text in FINDINGS.md):
- Tensor products and (A⊗I)G are class steps. Each entry is a single product, and G*(A*A⊗I)G = d·d_C·I.
- X = (shift⊗I)·blockdiag(B), so X*X = B*B.
- X^t applies B_{(t−1) mod L}⋯B_0. Clock state k occurs exactly once among the first t blocks iff k+1 ≤ t ≤ k+L.
- Blocks of the form A⊗Y with Y*Y = sI send ρ_W to s·Aρ_WA*.
- R is untouched before tick k+1, so G produces Φ_1. QED.

Predicates. Fourth-root gains; N ∈ {2,4}; d, d_C ∈ {1,2,4}; 75 cases, of which 63 satisfy the hypothesis (tested per case):

| Predicate | Result |
|---|---|
| P1 class, both readings | 63/63 PASS |
| P2 reproduction (i), every t ≤ k+L | 63/63 PASS |
| P3 reproduction (ii) | 63/63 PASS |
| P4 f=0 reference up to k+L+1 | FAIL, 13/63, kept |
| P5 second firing at k+L+1 changes the state | 29/63, PASS |
| P6 L = k changes the state at t = k | FAIL, 0/49, kept |
| P6b (follow-up) | 10/16, PASS |
| P7 L = N(N−1)+1 too short | 15/16, PASS |

- P4: all 50 failures are reading (ii) at t = k+L+1, where a second f=0 firing skips another walker tick. The predicate over-claimed.
- P6: an early firing on a sharp walker state is invisible, so the control was not forced. P6b checks at t = k+1 instead.

Status:
- D8′ (1) to (3): PROVED.
- Predicates: COMPUTED over the cases listed.
- Necessity of L ≥ k+1: CONJECTURED; P6b only gives witnesses.
- Padding to lcm(d, d_C) instead of d·d_C: not addressed.
- F3: used, not re-proved.

Files (/tmp/claude-0/s/848288062034/scratchpad/build_z5_whole_1/):
- NOTES.md, FINDINGS.md
- d8_check.py (fe2c14b2…), runs/run1.txt (13f93aec…); command `python3 d8_check.py runs/run1.txt`
- d8_followup.py (636f820d…), runs/followup1.txt (8cc03951…); command `python3 d8_followup.py runs/followup1.txt`
