# attempt4 notes (separated challenger, same model family as the author; not independent)
Read only: FORM, SPECIFICATION, FUNCTION, MAP, ANSWERS, OVERVIEW.
Step 0. Control: H=[[1,1],[1,-1]], length-3 paths 0->0: 4 paths (000,010,001,011), gains 1,1,1,-1, sum 2 (= (H^3)[0,0], H^3=2H).
Step 1. Reading done. Hand derivations before any program:
 - F6 bound: c_ij=2a_i a_j/(a_i^2+a_j^2) is a PSD kernel (integral of exp(-t a_i^2)exp(-t a_j^2)); Schur product with Gram is PSD -> 2 Sum K + n >= 0; equality iff per-norm-class unit sums vanish. Expect F6 true.
 - F3: f(s)=<v|U^s D U^-s|v> has <= N(N-1)+1 frequencies; vanishing on that many consecutive ticks -> f==0 for all integers s; s=-k gives <psi|sigma'|psi>=1 -> sigma'=sigma. Expect F3 true for a pure pre-intervention walker state.
 - F10 (ii) bound has no "odd n"; at rho=1 it reads Sum K >= -(n-1)/2, which the same cell says is false for even n. To test.
 - F10 (i) "M = 6 is least": vector arms e_i - e_{i+1} (entries +-1,0; equal norms; sum 0) give Sum K=-n/2 with M=2 by F6's own equality condition. To test inside the class.
Step 2. Ran: cd programs && python3 f1_f2_f3.py ../results/f1_f2_f3_run1.txt  (exit 0, 56 s). 105,102 instances, 41,997 qualified.
 F1 (both directions, pure and mixed), F2 (u in the carrier's even M), F3 (windows from s0=0,1,2) : no counterexample. Forced control fails on all 41,997 as it must.
 F2_M2 (informational) fails 4,907 times: +-1 analyzers alone do not see every change on a complex carrier; consistent with F2 as worded (it uses the carrier's M).
 F3_short never failed in this sample (first seen tick <= 5 at N=4): no information on sharpness of N(N-1)+1.
Step 3. Ran: cd programs && python3 f6_f10.py ../results/f6_f10_run1.txt (exit 0, 14 s). F6 holds on 186,568 defined instances (280 equality cases, iff both ways).
 F10 (ii) FAILS AS WORDED for even n at rho=1 (n=2,4,6,8) and n=2 at rho=2,3. F10 "M = 6 is least": +-1 vector arms reach -3/2 at n=3 inside the class (M=2).
Step 4. Ran: cd programs && python3 f7_tally.py ../results/f7_tally_run1.txt (exit 0). F7 example holds (min poly 2x^2+4x+1 non-monic); tallies 23/2/6(3)/15 and 8/6 agree with the text.
Step 5. Report written to REPORT.md. No predicate was changed after its first run; no run was repeated.
