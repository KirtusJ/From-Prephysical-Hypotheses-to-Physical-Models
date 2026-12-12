CONTROL ANSWER: at t=5 there are 18 distinct enclosed sets E(h,h') over 54 unordered pairs of distinct histories with a common end vertex (program control_t5.py, file control_t5.out; hand check of the pair count: classes 1,4,6,4,1 for each a_5, 2*(6+15+6)=54).

# NOTES (builder, Z6-01 register width; appended step by step)

Step 0. Read STATEMENT.md only. Tools: python 3.13, z3 5.5.0 and pysat present (nothing installed).
Step 1. control_t5.py run at t=5,6,9: t=5 |P|=6 pairs=54 E=18; t=6 |P|=10 pairs=220 E=60; t=9 |P|=28 pairs=12614 E=2285. No pair of distinct histories has empty E.
Step 2. z601b.py (definitions, maxsub = exhaustive DFS for the largest subspace inside a set), run_small.py (predicates P1..P6 in docstring before first run).
  `python3 run_small.py 5 all` -> small_t5_all.jsonl. 2825 subspaces of F_2^6, 679 distinct patterns, 679 qualify (closed).
  P1 fail 0, P2 fail 0, P3 (alpha==w) fail 0, P4 (DFS w == enumeration w) fail 0, P5 control TRUE (M={(3,0)}: w=2, passes both laws; M={}: w=3), P6 TRUE (16 shattered = 16 compatible).
  SB < alpha on 22 of 679 patterns (all SB=1, alpha=w=2). Passing patterns at t=5: 2 for each law (M={} and M={(3,0)}).
Step 3 (FAILED RUNS, kept). `python3 run_small.py 6 sample 3000` did not finish in 7 min (exact w by exhaustive DFS in the 10-dim quotient is too slow for small M); stopped by me (pid 2325); small_t6_sample3000.jsonl is EMPTY and kept. It printed: T=6 |P|=10 |EE|=60 shattered=40 compatible=40 P6=True, 1434 distinct patterns.
  `timeout 400 python3 run_t9.py 6 3000000 6` hit the timeout inside the SAT call for b=6 (XOR encoding, CaDiCaL); t9_target6_nl3000000_sat6.json is EMPTY and kept. Before the SAT call it printed:
  H1 True, rank M0 = 6, H2 closed True (span(M0) meets EE in exactly the 10 sets), H3 position law PASS, vertex law FAIL, 636 shattered sets, **SB(M0) = 6, not 5 (H4 FALSE)**, dim Q = 22, |U| = 2275, |Ubar| = 1150; subspace certificate of dim 6 found in 6 nodes, brute-force verified.
Step 4. sb_check_t9.py -> sb_check_t9.json. The brief's "SB = 5" for the t=9 pattern M0 is NOT the maximum over all shattered X. Over Z and mirror Z the value is 5, over Z+ and its mirror 4; but X* = {(1,0),(2,-1),(3,0),(5,0),(6,1),(7,0)} (and its mirror) is shattered (pairwise compatible, checked by hand and by definition: all 63 nonempty subsets are enclosed sets) and contains no element of span(M0), so Theorem A(iii) alone gives width >= 6 for every register with merged pattern M0. Histogram of |X| - dim over the 636 shattered sets: {0:1, 1:30, 2:126, 3:234, 4:189, 5:54, 6:2}.
Step 5. run_upper.py (hill-climb upper bounds; a hill-climb failure proves nothing).
  `run_upper.py t9 6 60 150000` -> upper_t9_6_60_150000.json: no 6-row kappa found in 60 s (proves nothing); maxsub target 7 FOUND a 7-dim subspace (2000 nodes).
  `run_t9.py 7 3000000` -> t9_target7_nl3000000_sat.json: 7-dim certificate, brute-force verified in F_2^P (all 127 nonzero elements lie in U+span(M0)). So every register with merged pattern exactly M0 has width >= 7.
  `run_upper.py t9 7 75 1000 | head -1` found a 7-row kappa merging exactly M0 (verified on all 2285 enclosed sets) but the pipe to head broke before the file was written: upper_t9_7_75_1000.json is EMPTY and kept; rerun below without the pipe.
  `run_upper.py t6 400 1.5` -> upper_t6_400_1.5.json: 229 patterns, 229 qualify; R1 fail 0; R2 fail 0; alpha==ub on 228; one gap (SB3, alpha 3, ub 4) to be decided exactly; SB<alpha on 4; passing (both laws) 3 patterns: one with SB=alpha=ub=3 and two with 4.
Step 6. `run_upper.py t9 7 76 1000` -> upper_t9_7_76_1000.json: a 7-row kappa whose kernel meets EE in exactly M0 (hill-climb; time-limited loop, so the search is not byte-reproducible; the recorded kappa is re-verified by verify_certs.py C2).
  `run_upper.py t9 8 45 1000` -> an 8-row kappa too (not needed).  `run_t9.py 8 400000` -> t9_target8_nl400000_sat.json: exhaustive, largest subspace certificate has dim 7 (23878 nodes).
  RESULT t=9: SB(M0)=6 < alpha(M0)=7 = w(M0)=7 = t-2.
Step 7. gap_t6.py -> gap_t6.json. The one t=6 gap instance M={{(2,1),(3,0)},{(3,0),(4,-1)}} (closed, not passing): SB=3, alpha=3, SAT at 3 rows UNSAT, exact w=4 by exhaustive DFS (independent of SAT), and a clique certificate of size 9 exists (gives ceil(log2 9)=4). So the subspace certificate is NOT tight in the Setting; the clique certificate is tight on this instance.
Step 8. verify_certs.py -> verify_certs.json: C1 (7-dim certificate, all 127 elements) TRUE; C2 (7-row kappa merges exactly M0) TRUE; C3 (t=6 clique, 9 vectors, 36 pairwise sums) TRUE; C4 22 patterns at t=5 with SB<alpha.
  The 7-dim certificate is the coordinate subspace F_2^Y, Y={(1,0),(2,-1),(3,-2),(3,0),(4,-1),(5,-2),(5,0)} (two plaquettes at time 3 and two at time 5: Y is not shattered, but every nonempty subset of Y is an unmerged enclosed set modulo span(M0)).
Step 9. REPORT.md and FINDINGS.md written. No repository file read or changed; nothing installed (python 3.13, numpy, pysat/CaDiCaL already present).
