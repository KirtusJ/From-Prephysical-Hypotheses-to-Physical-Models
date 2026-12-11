# Builder report: lower bounds on register width from the merged pattern (input: STATEMENT.md only)

First line: STRENGTHENED. Theorem A(iii) is the special case "coordinate subspace of a shattered set" of a clique bound
(Theorem B below). Also a CORRECTION to a reported datum: for the t=9 pattern M0 of the brief, SB as defined (maximum over
ALL shattered X) is 6, not 5; 5 is the value over Z and its mirror only. No repository change is proposed (no patch file).

Control: t=5: 18 distinct enclosed sets over 54 unordered pairs of distinct histories with a common end vertex.

## Notation
EE = set of enclosed sets E(h,h') (pairs of distinct histories with a common end vertex), a subset of F_2^P.
For a register with flux kappa, width b, L = ker kappa:  M = EE & L (merged pattern), U = EE \ L = EE \ M, V = span(M).
D(M) := U + V = { u + v : u in U, v in V }.  D(M) depends only on M and t.
M is called closed if V & EE = M.  SB(M) := max over shattered X of |X| - dim(L & F_2^X); it depends only on M, because
every nonzero element of F_2^X is in EE, so L & F_2^X = (M & F_2^X) + {0}.

## Theorem B  [PROVED; uses only (a), (b) of "Registers are fluxes" and linear algebra]
Let a register have width b, flux kappa, kernel L, and M, U, V, D(M) as above.
 (i)  Clique bound. If S is a subset of F_2^P with s + s' in D(M) for all distinct s, s' in S, then kappa is injective on S,
      so |S| <= 2^(rank kappa) <= 2^b, i.e. b >= ceil(log2 |S|).
 (ii) Subspace bound. If A is a subspace of F_2^P with A \ {0} inside D(M), then A & L = 0 and b >= rank kappa >= dim A.
 (iii) Theorem A(iii) is a case of (ii). For shattered X, every complement A of L & F_2^X in F_2^X has A \ {0} inside U
      (inside D(M)), and dim A = |X| - dim(L & F_2^X).
 (iv) Exact value. A register with merged pattern exactly M exists iff M is closed, and then the least width of such a
      register is  w(M) = |P| - max{ dim L' : L' a subspace, V in L', L' & U empty }
                        = min{ b : there is a linear map F_2^P / V -> F_2^b that is nonzero on the image of every u in U }.
 (v)  Chain. With alpha(M) := max dim A in (ii) and omega(M) := max |S| in (i), for closed M:
      SB(M) <= alpha(M) <= ceil(log2 omega(M)) <= w(M).
 (vi) Passing depends on the register only through M (Setting), so for a given law and horizon the least width of a passing
      register equals the minimum of w(M) over closed passing M, and is at least the minimum of ceil(log2 omega(M)) over them.

Proof.
(i) Let s != s' in S, s + s' = u + v with u in U, v in V. L is a subspace containing M, so V is inside L and kappa(v) = 0.
u is not in L, so kappa(u) != 0. Hence kappa(s) + kappa(s') = kappa(u + v) = kappa(u) != 0. So kappa is injective on S; its
values lie in the image of kappa, which has 2^(rank kappa) <= 2^b elements.
(ii) If a in A & L, a != 0, then a = u + v as above and kappa(a) = kappa(u) != 0, contradicting a in L. So kappa restricted to A
is injective and rank kappa >= dim A. (Also (i) with S = A, since a + a' is a nonzero element of A.)
(iii) X shattered: every nonzero element of F_2^X is a nonempty subset of X, hence in EE. Let A be a complement of L & F_2^X
in F_2^X. A nonzero a in A is in EE and not in L (A & L = A & (L & F_2^X) = 0), so a in U = U + 0, inside D(M).
dim A = |X| - dim(L & F_2^X).
(iv) Existence: if kappa has merged pattern M then V is inside L, so V & EE is inside L & EE = M, and M is inside V & EE: closed.
Conversely if M is closed take L' = V and kappa' the quotient map F_2^P -> F_2^P / V; by (b) it is the flux of a register and
its merged pattern is EE & V = M. Value: for a subspace L', EE & L' = M iff M inside L' (iff V inside L') and L' & U empty.
A register of width b with kernel L' has b >= rank = |P| - dim L'; conversely the quotient map F_2^P -> F_2^P / L', written in a
basis, is a flux of width |P| - dim L' with kernel L', a register by (b). The second form: subspaces L' containing V correspond
to subspaces of F_2^P / V, and L' & U empty iff the quotient map by L' is nonzero on the image of each u.
(v) First inequality: (iii) with X attaining SB. Second: A is itself a set S as in (i) with |S| = 2^(dim A). Third: (i) applied
to a register of width w(M) with merged pattern M, which exists by (iv).
(vi) The Setting's criterion refers to the register only through which enclosed sets are merged. QED

Remark (graph form). (i) says kappa is a proper colouring with at most 2^b colours of the Cayley graph on F_2^P / V with
connection set the image of U; w(M) is the least b for which a LINEAR proper colouring with 2^b colours exists.

## Computed (exhaustive unless said; every certificate re-verified by verify_certs.py in F_2^P without the quotient code)
1. t=5, all 2825 subspaces of F_2^6 -> 679 patterns, 679 closed (qualify). alpha = w on 679 of 679; SB < alpha on 22 (all SB=1,
   alpha=w=2; smallest: M = {{(1,0)},{(3,-2)},{(3,0)},{(1,0),(3,0)},{(3,2)}}); w by DFS = w by enumeration on 679 of 679.
   Control: M={{(3,0)}} passes both laws, w=2; M={} w=3. Passing patterns: 2 per law. Shattered sets = compatible sets (16 = 16).
   File small_t5_all.jsonl.
2. t=9, pattern M0 of the brief. Hypotheses: all ten sets are enclosed sets; rank 6; closed (span(M0) meets EE in exactly
   those ten); passes the position law (convention: pairs with a common end vertex, key (x_t,{d,-d})); FAILS the vertex law.
   - SB(M0) = 6 (636 shattered sets by definition; value histogram {0:1,1:30,2:126,3:234,4:189,5:54,6:2}). Witness
     X* = {(1,0),(2,-1),(3,0),(5,0),(6,1),(7,0)} and its mirror: pairwise compatible (checked by hand), no element of
     span(M0) inside. Z and mirror give 5, Z+ and mirror give 4: the reported "SB = 5" is the value over those four only.
     File sb_check_t9.json.
   - alpha(M0) = 7: A = F_2^Y, Y = {(1,0),(2,-1),(3,-2),(3,0),(4,-1),(5,-2),(5,0)}; all 127 nonempty subsets of Y lie in
     U + span(M0). Search for dim 8 exhaustive: none. Files t9_target7_nl3000000_sat.json, t9_target8_nl400000_sat.json.
   - A 7-row kappa whose kernel meets EE in exactly M0 exists (file upper_t9_7_76_1000.json; verified on all 2285 sets).
   Hence w(M0) = 7 = t-2: every register with merged pattern exactly M0 is as wide as full separation needs.
   So on M0: reported 5 < SB = 6 < alpha = w = 7. The subspace bound is strictly stronger than SB here (7 against 6).
3. t=6, sample: 400 random subspaces + 0, seed 20261113 -> 229 distinct patterns, 229 closed. SB <= alpha: 229 of 229;
   SB < alpha: 4; alpha = hill-climb upper bound (so w = alpha): 228; one gap. Passing (both laws): 3 of the 229
   (SB=alpha=w: 3, 4, 4). File upper_t6_400_1.5.json.
4. The gap instance (t=6), M = {{(2,1),(3,0)},{(3,0),(4,-1)}} (closed, not passing): SB = alpha = 3, no 3-row kappa (SAT: UNSAT;
   independent exhaustive DFS: w = 4), and a clique S of 9 vectors with all 36 pairwise sums in U + span(M) exists:
   S = {0, {(1,0)}, {(2,-1)}, {(2,1)}, {(1,0),(2,1)}, {(1,0),(4,1)}, {(2,1),(4,1)}, {(1,0),(2,1),(4,1)}, {(1,0),(3,2),(4,1)}}.
   So ceil(log2 9) = 4 = w. File gap_t6.json.

## Answers to the brief's questions
- Is the subspace certificate sound? Yes: Theorem B(ii), PROVED.
- Is the exact formula right? Yes: Theorem B(iv), PROVED (given (a),(b)).
- Is the subspace certificate tight? NO in general: counterexample at t=6 (item 4: alpha=3, w=4). It is tight on all 679
  patterns at t=5 and on M0 at t=9 (COMPUTED). The clique bound B(i) closes the t=6 counterexample; whether it is always
  tight is open.
- Can a large A be found quickly? On these instances yes: canonical-basis DFS with the counting prune (maxsub in z601b.py):
  dim 7 at t=9 after 2000 nodes; exhaustive proof of "no dim 8" after 23878 nodes, 1.6 s. No complexity claim (the general
  problem contains "largest linear code avoiding a set").
- Does it reach 6 on the t=9 pattern? It reaches 7. But SB itself already reaches 6 there (the premise SB=5 is incorrect).

## Failed or negative, kept
- My predicate H4 "SB(M0) == 5" is FALSE (value 6). Kept in the run output and NOTES.md.
- Predicate P3 "alpha == w for all closed patterns": TRUE at t=5 (679 of 679), FALSE at t=6 (item 4).
- run_small.py 6 sample 3000: too slow (exact w by DFS for small M), stopped; small_t6_sample3000.jsonl empty, kept.
- run_t9.py 6 3000000 6: CaDiCaL on the XOR encoding at 6 rows did not finish in 400 s; output file empty, kept. (It was in fact
  unsatisfiable, by the dim-7 certificate.)
- Hill-climb for a 6-row kappa at t=9 failed in 60 s (upper_t9_6_60_150000.json); proves nothing by itself.
- run_upper.py t9 7 75 1000 piped to head: broken pipe before the file was written; empty file kept; rerun with 76.
- The hill-climb loops are time-limited, hence not byte-reproducible; their outputs (kappa matrices) are verified separately.

## Open
- Is ceil(log2 omega(M)) = w(M) for every closed M in the Setting? (One t=6 instance decided; no general statement.)
- A description of the sets Y with F_2^Y \ {0} inside U + span(M) ("shattered modulo M") in the style of Theorem A(i).
- The least w(M) over ALL passing patterns at t=9 was not computed here (passing patterns were not enumerated); the result for
  M0 is a statement about M0 only.
- Position-law convention (pairs with a common end vertex, keyed by end site) is my reading of the Setting; M0 passes under it.

## Status of claims
Theorem B (i)-(vi): PROVED (above). Items 1, 2, 4: COMPUTED, exhaustive, certificates re-verified (verify_certs.json).
Item 3: COMPUTED on a sample of 229 patterns. Nothing CONJECTURED. Agreement of the programs is not used as proof of Theorem B.
Tools: python 3.13, numpy, python-sat (CaDiCaL 1.5.3) as already installed; nothing installed; no Lean (no algebraic step
beyond linearity). Same model family as the commissioning side.

## Rerun
python3 control_t5.py 5 ; python3 run_small.py 5 all ; python3 sb_check_t9.py ; python3 run_t9.py 7 3000000 ;
python3 run_t9.py 8 400000 ; python3 run_upper.py t9 7 76 1000 ; python3 run_upper.py t6 400 1.5 ; python3 gap_t6.py ;
python3 verify_certs.py   (each refuses to overwrite its result file: use a fresh directory)
