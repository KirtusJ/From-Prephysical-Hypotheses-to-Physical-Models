Separated first pass, same model family; not independent review. No kill found.

CONTROL: A*A = [[2,0],[0,2]] = 2I. A has 2 non-zero entries per row and per column, and its gains are fourth roots. Yes (P0).

OBJECTIONS
1. F2 "seen by some degree-2 class step" with D1 "order dividing a fixed M". WOUND (scope). With odd M, for example the cube-root carriers of E2, no 2x2 degree-2 block exists (P8b, exhaustive: 0 blocks), so there is no degree-2 step on any N. F2 needs M even, or a carrier whose M may be enlarged.
2. D8 "F2's 'step chosen after the instrument' is a setting-controlled block in the same way". WOUND. The conference matrix gives a degree-3 class walker on N=4 (P11). With d_C=1 the joint degree is 3, and a degree-2 walker block padded as B⊗P_m needs 2m=3. Fix: put an extra degree-2 padding factor in every block. D8 for F3 is HELD: 216 clocked carriers built, all class steps, launch reads equal the walker-only reads, 0 mismatches (P10). L ≥ N(N−1)+1 would already suffice.
3. F9 "T = √(30+12√6) > 7.701636679, G6's exact integer bound". WOUND (wording). The number printed is a truncation of 7.701636679345 and lies below the bound. The inequality against the full bound holds exactly (P4; T ≈ 7.70674).
4. Overview 5 "Real models with a shared source ... are not ruled out". WOUND (wording). E1 includes shared classical randomness, so "shared source" should say "real joint (non-classical) source", as F9 does.
5. ANSWERS "Refuted inside Z5 by any class event triple with I₃ ≠ 0" against FUNCTION P4 "cannot fail given S3". WOUND (the two files are inconsistent).
6. HELD: D4 joint/Gram forms and sum to 1 (P6). F1 both directions (P7b). F3, with 11880 qualifying (changed) instances and 0 unseen in N(N−1)+1 ticks (P9). Argument: Δ≠0 gives ⟨ψ|Δ|ψ⟩<0 at t=−k, and an exponential sum with at most N(N−1)+1 frequencies cannot vanish on that many consecutive ticks. F7: the minimal polynomial of μ+1/μ is 2x²+4x+1, which is not monic, so there is no projective period (P3). Tallies 23/2/6(3)/15 and 8/6 (P1, P2). Closure: 327,680 triples (P5).

PREDICATES
- PASS: P0, P1, P2, P3, P4, P5, P6, P8b, P9, P10, P11, P12, P7b, P8c.
- FAIL, kept:
  - P7 (run 2): checker error, agreement tested as the negation of F1. Corrected in P7b, 25680/25680.
  - P8a (run 2): checker error, a truncated step set (350 unseen). With the full set 0 unseen (P8c).
- Run 1 timed out at 500 s and is kept (results_attack_run1_TIMEOUT.txt). In run 2 the N=4 walker sample was cut from 600 to 40.

Instances: N=2 exhaustive (64 walkers). N=4: 40 sampled walkers plus H⊗F, H⊗H and the conference matrix. 60 sampled instruments, k=0..3.

NOT CHECKED: F4 and F5 (C(k,E), w and ov are not defined in the input). F6's K is undefined, so P12 used my own reading 2Re⟨a,b⟩/(|a|²+|b|²); bound and equality classes held, with a proof sketch via a Cauchy-matrix Schur product. Not checked either: E3/E5 values, the 288-probability count, F8, Z6-04's U³²=I.
Files: /tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_2/{NOTES.md, prog/attack.py, prog/attack_run1.py, prog/followup.py, results_attack_run2.txt, results_followup.txt}
