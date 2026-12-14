# NOTES (micro-review of cegar.py, work dir only; given/ untouched)

## CONTROL (answered first)
Commands, run in this directory after `cp ../given/*.py .`:
  python3 cegar.py 6 vertex 2 50 ctl_t6_b2.json   -> exit 0, ending "UNSAT" (starting cuts 10, rounds 0; C0 PASS; C1 PASS)
  python3 cegar.py 6 vertex 3 50 ctl_t6_b3.json   -> exit 0, ending "FOUND" (starting cuts 2, rounds 1: certificate search
      "complete: none of this dimension", 174 nodes, then exact query sat; C0 PASS; C1 FAIL by the program's own convention, kept)
stdout kept in ctl_t6_b2.stdout, ctl_t6_b3.stdout. z3 5.5.0. Agrees with the known least width 3 at t = 6.

## Step 2: copies and own brute force
  python3 mk_copies.py            -> cegar_instr.py, cegar_nostart.py, cegar_plant_dim.py, cegar_plant_find.py, cegar_plant_coef.py (each replacement asserted to match once)
  python3 brute.py brute_out.json -> exit 0 (stdout in brute_out.stdout)
B1 PASS 6 of 6 (t = 5, 6, 7; vertex and position): keys, coefficients, enclosed sets, pair counts equal walklib.build
   (coefficients compared: 46, 38, 172, 142, 628, 514; pairs 54, 220, 860; no empty enclosed set).
B2 exhaustive, all ordered row pairs = all maps of width <= 2, exact integers: t=5 both laws: rank 0: 0 of 1, rank 1: 0 of 189,
   rank 2: 6 of 3906 pass; t=6 both laws: 0 of 1, 0 of 3069, 0 of 1045506. So UNSAT at (5,*,1) and (6,*,2) is right, FOUND at (5,*,2) possible.
## Step 3: runs (full command lines, exit codes, endings in runs_log.jsonl; stdout of each in <out>.stdout)
  python3 runs.py   -> 23 command lines, 23 exit 0, no timeout.
instr (12 runs): endings equal the unmodified program's; every logged cut has rank == len(basis) == b+1, 2^(b+1)-1 distinct nonzero elements,
   0 cuts with a non-enclosed element (so the `else kap(a) == 0` branch was NOT exercised by any run here).
nostart (5 runs, cuts only from subspace_bound.find): UNSAT in 1, 1, 2, 2, 2 rounds; all cuts rank b+1.
plant_dim, plant_find: C0 FAIL in 4 of 4 runs (detected), yet exit 0, C1 PASS and a printed conclusion; at (6,vertex,3) the
   conclusion "width >= 4 at t = 6" is FALSE (a 3-bit register exists: ctl_t6_b3.json). Kept.
plant_coef (one sign in the longest key): C0 PASS, endings unchanged: NOT detected by the controls. Kept.
## Step 4: python3 sweep.py sweep_out.json  (single-coefficient sign flips, one at a time; numbers in sweep_out.json / sweep_out.stdout)
## Not checked: any run with t >= 9 (forbidden); the z3 UNSAT itself (no proof log); "Registers are fluxes" and "Criterion" (taken from STATEMENT.md);
   that shattered() returns shattered sets (irrelevant to soundness of a cut); the `else kap(a) == 0` branch by execution; z3 "unknown" by execution.
Step 4 result (exit 0): sign flips in keys with >= 2 entries that changed the endings UNSAT / FOUND: 0 of 8 at t=5 (b=1,2), 0 of 80 at t=6 (b=2,3);
   the other 38 of 46 and 92 of 172 flips are in one-entry keys (no-op by construction). The controls do not test the key table; B1 does (t <= 7).
   FOUND register of ctl_t6_b3.json re-read: 10 columns all < 2^3, 1 merged set, 0 of 132 keys violated.
   sha256 of given/ unchanged (given_sha256_before.txt).
