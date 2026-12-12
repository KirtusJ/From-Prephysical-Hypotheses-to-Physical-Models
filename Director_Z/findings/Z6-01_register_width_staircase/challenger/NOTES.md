CONTROL ANSWER: 12 unordered pairs of distinct histories with a common end vertex (x_4,a_4) at t = 4 (16 histories). Command: `python3 control.py 4 | tee control_out_run1.txt`
Step 1. `python3 check_A.py 1 8 7 20261211 out_run1.txt` exit 0, 2.3 s. Predicates in docstring of check_A.py, fixed before this run.
  FAILED (kept): t=1 P2a (max shattered size 0, t-2 = -1) and t=1 P2b (no set of size -1). Theorem A states no lower bound on t.
Step 2. `python3 check_A.py 8 11 8 20261211 out_run2.txt` exit 0, 14.2 s. FAILED PREDICATES: none (t = 8..11; direct all-subset test at t = 8, 2097152 subsets).
Step 3. Planted fault (compatibility bound s'-s instead of s'-s-2): `python3 check_A_planted.py 3 7 7 20261211 out_planted_run1.txt` exit 0, 13 FAIL lines (P1a, P1b, P1c, P1d' fail from t = 5 on). The checker detects the fault.
Step 4. `python3 cor3_small.py 3 cor3_t3_run1.txt`, `python3 cor3_small.py 4 cor3_t4_run1.txt`, `python3 cor3_small.py 5 cor3_t5_run1.txt`, all exit 0.
  FAILED (kept): H4 "least passing width == t-3" at t = 3 (least 1) and t = 4 (least 2), both laws. Outside Corollary 3's stated range (its second half cites a proposition for t >= 5). At t = 5: H3, H4, H5 pass (396 passing L of 2825; none contains a nonempty subset of Z+; 52 contain a nonempty subset of Z).
  Position law computed under MY reading (merged pairs still need a common end vertex; keys pooled by site). The Setting does not fix this.
Step 5. `python3 extra.py 14 30000000 extra_run1.txt` exit 0, 115 s.
  E1: bits needed by ARBITRARY (non-XOR) tags for full separation equal t-2 for t = 2..9 and are SMALLER than t-2 for t = 10..14 (t = 10: max class 126, 7 bits, t-2 = 8). So Corollary 1's lower bound rests on the flux/linearity hypothesis of the Setting.
  E2: t = 6, width 3: exhaustive, no fully separating linear kappa (536656 nodes, complete); width 4: witness. t = 7, width 4: NOT COMPLETED (node cap 30000000 hit); width 5: witness.
Step 6. Verdicts (full text in the handback message): item 1 HOLDS; item 2 HOLDS for t >= 2, wording GAP at t = 1 (no range for t stated); item 3 HOLDS, scope GAP (Cor 1 lower bound needs the XOR/flux hypothesis; Cor 2 "merges subsets" wording); item 4 HOLDS; item 5 GAP (three wording items).
Objections raised and withdrawn: (a) kernel of the rail register is nonzero as a subspace (sets with every g_s even) - withdrawn, it contains no realised enclosed set and meets F^Z in 0; (b) "at least one common final step" when s_k = t-2 - withdrawn, P1c passes on every such S; (c) P2b failure at t = 1 is my predicate's artifact (no set of size -1), only P2a at t = 1 reflects the statement.
No Lean used (no step is a pure algebraic identity worth formalizing in the budget). No package installed. No repository file read or changed.
