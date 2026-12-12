# NOTES challenger B (Theorem B, one more tick). Input: STATEMENT.md sha256 87a1db9f...a542 only.

## CONTROL ANSWER (first)
Horizon t=4, a_0=+1: 12 unordered pairs of distinct histories share an end vertex (x_4,a_4);
8 of the 12 enclose exactly one plaquette (the other 4 enclose two).
Hand prediction before the run: 12 and 8. Program: `python3 control.py control_run1.txt` (exit 0), C1 PASS, C2 PASS.

## Step 1. Hand reading of the proof before any run (predictions, kept)
- cross pair needs x-1 and x+1 both reachable at time t-1, so |x|<=t-2; then (t-1,x) is in P_{t+1}. Expect P1 to pass.
- at |x|=t there is one history, no pair; both (x+1,+1) and (x-1,-1) still exist at horizon t+1. Expect P5 to pass.
- t=2: P_t empty, w_P(2) expected 0, w_V(3) expected 1 (pair +-+ / -++ at (1,+) alone in its key). Expect inequality 0<=1<=1.
- (B3) extension of kappa_t to row t-1 is not fixed by the statement; expected harmless (cross pairs separated by the bit, same-rail pairs have no row t-1 plaquette). Tested with random M (P9).
- Predicates P0..P11 fixed in docstring of challenge_B.py before first run.

## Step 2. First run of challenge_B.py (kept: run1_main.txt, run1_stdout.txt)
Command: `python3 challenge_B.py run1_main.txt 9 300 3 20261211` exit 0, 5.0 s.
All predicates P0..P10, P9c: 0 failures. Denominators: pairwise P2/P3/P4/P9c 65174 pairs (t=1..9, horizons 2..10);
P1 15807 cross-prefix checks (15521 distinct for t=1..9, rest are recomputations); P7 2844 subspaces
(1+2+16+2825, t=1..4) with 401 on the passing side; P8 401; P9 1608 combined maps (402 passing L_t x 4 M);
P7r 600 random subspaces (t=5,6). Widths (exhaustive): wP = 0,0,0,1,2,2 and wV = 0,0,0,1,2,2 for horizons 0..5.
Inequality: t=2: 0<=1<=1; t=3: 1<=2<=2; t=4: 2<=2<=3 (both ends attained).
Weakness of run 1 noted by me: (a) no planted-fault run yet; (b) random subspaces pass mostly trivially
(no enclosed set in L) - not counted; (c) a_0=-1 probe (P11) not yet run; (d) horizon 6+ widths not computed.
Wording observation to test: S_same/S_cross definition never restricts the sum to pairs with n_h-n_h' in {d,-d}.

## Step 3. Convention probe and planted faults (all runs kept)
- `python3 challenge_B.py run2_a0minus.txt 9 300 3 20261211 --a0 -1` exit 0: with a_0=-1 every predicate still passes
  (same denominators). The theorem does not depend on the a_0 convention for t>=1 (last step s=t+1>=2 never involves a_0).
- Planted faults (copies made by sed, each run `python3 plant_X.py plant_X_run1.txt 7 100 2 20261211`):
  plant_sign (cross factor forced to +1): exit 1, P3 fails 1078/4452, P6 fails 6/7. CAUGHT.
  plant_plaq (extra plaquette (t-1,x) omitted): exit 1, P2 2156/4452, P6 6/7, P7 400/2844, P7r 74/200. CAUGHT.
  plant_railbit (B3 without the rail bit): exit 1, P9 1163/1206. CAUGHT.
  plant_visit (visits counted at times 0..T instead of 0..T-1, both horizons): exit 0, NOT CAUGHT, and correctly so:
    paired histories share the end site, so the difference is unchanged. Kept as a failed plant; it shows the
    visit-range convention at the end time is immaterial. Follow-up plant_visit2 (prefix visits cut to 0..t-2):
    see its output file.
  plant_visit2 (prefix visits cut to times 0..t-2): exit 1, P4 2156/4452, P6 6/7, P7 52/2844, P7r 2/200. CAUGHT.

## Step 4. followup.py run 1 (kept: followup_run1.txt, followup_stdout1.txt)
Command: `python3 followup.py followup_run1.txt 7 60` exit 0, 2 s.
- F1 WORDING FINDING. Literal reading of "let S_same(x, d) be the sum of sigma(h)sigma(h') over unordered pairs of
  t-step histories that end at x on the same rail and are merged by kappa_t" (no restriction to pairs with
  n_h-n_h' in {d,-d} is written): (B1) "if" is false under it. t=4 (horizon 5): 68 of 2825 subspaces have all
  literal sums zero while the vertex law fails; t=2: 0/2; t=3: 0/16. First instance L = {0, {(1,0),(3,0)}}.
  Hand check: cross pairs at x=0 merged by L: (+-+-, -+-+) sigma sigma'=+1, d=2e_1-2e_{-1}; (+--+, -++-) sigma sigma'=-1, d=0.
  Literal S_cross(0)=0; keyed S_cross(0,d)=+1 and S_cross(0,0)=-1, both nonzero.
- F2: passing subspaces that merge at least one occurring enclosed set: horizon 3: 0 of 1; horizon 4: 0 of 3;
  horizon 5: 52 of 396 (same numbers for both laws). So the passing side of P7/P8 is non-trivial only at horizon 5,
  and for (B2) kappa_t at t=4 is always a trivial pass. Follow-up needed at t=5 (followup2.py).
- F3 z3 calibration vs exhaustive: 6/6 agree. F4: inequality holds for t=2..6 (5 decided, 0 unknown).
  Widths (z3): wP(2..7)=0,1,2,2,3,4; wV(2..7)=0,1,2,2,3,4. w_V(t+1)-w_P(t) = 1,1,0,1,1 for t=2..6.
- F5: with an end-rail bit (a_{t+1}) instead of a_t, the zero extension fails for every position-passing L_t
  (1/1, 1/1, 3/3, 396/396 for t=2..5): the index in "a_t" is essential and the extra bit cannot be dropped in general
  by this construction (the bound itself is attained with difference 0 at t=4).

## Step 5. followup2.py run 1 (kept: followup2_run1.txt, followup2_stdout1.txt)
Command: `python3 followup2.py followup2_run1.txt 4000 4 20261211` exit 0.
G1 (B1) 12000 sampled L (spans of 1..4 occurring enclosed sets; t=4,5,6): 0 failures. G2 (B2) 168 with hypothesis: 0 failures.
Non-trivial (B2) instances (kappa_t merges an occurring horizon-t set and the vertex law passes at t+1):
t=4: 0 of 49; t=5: 20 of 52 (1 distinct L); t=6: 20 of 67 (5 distinct L). Thin: 6 distinct L in all.
The kappa-free table identities P6 and P6b (t=1..9) are the stronger evidence for (B1),(B2).

## Step 6. Lean and reading probes
- `PATH=$HOME/.elan/bin:$PATH lean KeyAlgebra.lean > lean_run1.txt` exit 0, Lean 4.12.0 core only (no Mathlib needed);
  theorem keys_vanish_iff (S C : Int) : (S + C = 0 ∧ S - C = 0) ↔ (S = 0 ∧ C = 0); axioms [propext, Classical.choice, Quot.sound].
  Corresponds to the proof sentence "All keys vanish iff every S_same and S_cross does" at one (x,{d,-d}).
- `python3 followup3.py followup3_run1.txt` exit 0:
  H1 per-rail reading of S_same: no instance (0/1, 0/3, 0/396 vertex-passing L at t=2,3,4) where it would matter.
  H2 the set of position-passing subspaces EQUALS the set of vertex-passing subspaces at horizons 3,4,5 (1,3,396).
     Observation only (outside Theorem B): at these horizons the two laws are the same condition on L.
  H3 inclusive reading (h=h' counted as a pair): 0 passing subspaces at horizons 2..5 (0/1, 0/2, 0/16, 0/2825);
     "distinct" is needed and is written neither in the Setting's criterion nor in the theorem.

## Step 7. Longer z3 run and single query (kept: followup_run2_TZ9.txt, followup_stdout2.txt, followup4_run1.txt)
- `python3 followup.py followup_run2_TZ9.txt 9 200` exit 0, 456 s. Widths wP(2..8)=0,1,2,2,3,4,5 = wV(2..8).
  Horizon 9: b<=4 unsat for both laws, b=5 UNKNOWN (200 s timeout) for both. F4: 6 decided (t=2..7), 0 failed, 1 unknown (t=8).
- `python3 followup4.py followup4_run1.txt 9 V 6 300` exit 0: horizon 9, vertex law, b=6 sat in 0.8 s; model re-verified
  without z3 (0 of 2518 keys violated). So 5 <= w_V(9) <= 6 and w_P(8)=5: the inequality holds at t=8 (lower side rests on a z3 unsat).

## Verdicts
(B1) NONE FOUND as intended; GAP in wording (sum in S_same/S_cross not restricted to the class {d,-d}; literal reading false, F1).
(B2) NONE FOUND. (B3) NONE FOUND; GAP: extension of kappa_t to row t-1 unspecified (harmless, P9), rail bit as a flux not shown (true, P9c).
Inequality: NONE FOUND for t=2..8; GAP: "least width" not defined in the text; "distinct" pairs not stated (H3).

## Not checked
The two cited theorems; anything in the paper beyond STATEMENT.md; pairwise identities for t>=10; exhaustive subspaces for |P|>6
(horizon 6 has 229755605 subspaces, only sampled); w_P(9), w_V(9) exactly; w_P<=w_V beyond horizon 8; non-linear registers;
whether the paper's width is the number of bits b (assumed) or rank (same minimum).
