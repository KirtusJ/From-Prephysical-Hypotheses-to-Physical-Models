# Challenger report, Z5 "Gram Records" (separated first pass, same model family; not independent)

No kill found.

Control: K_01 = Re w = -1/2 (by hand in NOTES.md; exact in P01).

Command: `python3 /tmp/claude-0/s/848288062034/scratchpad/chal_z5_whole_4/prog/attack.py run1.txt` (run2.txt byte-identical; sha256 b916c348...). Results in runs/run1.txt.

Predicates (all fixed in the docstring before the first run): P01-P16 all PASS, none failed.
- P02/P03/P04 F9: sqrt(30+12 sqrt6) = 7.7067423..., inside the half-unit window of 7.706742; exceeds 1540327335869/2e11 by 0.0051; that fraction equals 7.701636679345 exactly.
- P05 F10 ±1 minimum -(n-1)/2 odd, -n/2 even, exhaustive n=2..9. P06 n-th roots give -n/2 exactly, n=2..9.
- P07 F6 bound: descent on n=3..6, dims 1..3, unequal norms; min(sumK+n/2) = +1.1e-7. HELD, also by hand (Cauchy-kernel PSD; equality iff per-norm-class sums vanish). P08 equality classes checked both ways (counter-case gives -3/2+0.2).
- P09 F2: no degree-2 step on N=3 (M=4, exhaustive), none on N=2 over mu_3. HELD.
- P10 F3: 1038 of 1500 sampled instances qualified (sigma != rho); all seen at the launch vertex within N(N-1)+1 ticks; 0 unseen. Hand proof (exponential sum, f(-k) < 0) agrees. HELD.
- P11 E8 count 5,065,728 = sum 8^n surj(n,3), n=3..5, reproduced; I3=0 exhaustively for n=3.
- P12 ANSWERS tally 23/2/6/15, 3 scoped: reproduced. MAP count (6 of 8 rows) checked by hand.
- P13 F7: zeta+1/zeta = -1-sqrt2/2, min poly 2y^2+4y+1 (not monic): no projective period. HELD.
- P14 D4 examples (1, 1/4), 5/4; 1/2 vs 1. P15 closure iff: 390,625 pairs (A=H, M=4), 0 disagreements. P16 B=C=H gives I(x)2I.

Objections:
1. WOUND. F10: "No joint ±1 assignment reproduces S3's balanced pair contrasts for an odd number n ≥ 3". As worded, universal over S3 contrasts; equal arms (K=1) are reproduced by s_i all equal. Needs "some S3 preparation (e.g. n-th-root arms)".
2. WOUND (internal inconsistency). F10 text "(exhaustive to n = 9)" against its source column "H1, H3 exhaustive to n = 7". (P05 confirms to 9 here.)
3. WOUND. ANSWERS, classical probabilities: "each history's amplitude has modulus one, so that sum is the number of histories". Under D2/D4 (U = A/sqrt d) the modulus is d^{-t/2}; the weight is count x d^{-t}. Normalisation unstated.
4. WOUND (wording). FORM S2 still says "W, and the walk step composed with it"; the controlled step is named G, and W names the walker factor (D3). SPECIFICATION renamed it; FORM did not.

Not checked: F4 (family C(k,E) undefined in the text), F5 "Re ov^n = 0" (definitions absent), E1's 491,520 triples, E3-E5 network values beyond the printed numbers, F8 imports, D8' clock construction (read only; the argument looks consistent). F3 sampling covers only Hadamard/Fourier-type carriers with diagonal phases and permutations.
