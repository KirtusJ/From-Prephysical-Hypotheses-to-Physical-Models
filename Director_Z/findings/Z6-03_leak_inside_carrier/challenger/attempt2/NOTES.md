# NOTES (challenger, Z6-03 statement, fresh dir z603_challenger_2)

## Step 1: control (answered first)
Command: python3 control.py -- 1 3   (brute force over all 2^3 histories)
D("--") from (1,+1), t = 3: 5 histories end on tree vertices (1 at the root T(), 4 at depth 2: T(00),T(01),T(10),T(11)).
Square weight on the tree at time 3: a_3 = 5/8 (root amplitude -1 -> 1, four depth-2 vertices amplitude +1 each -> 4; total 5/8).
C3 (total square weight = 1): True. Also run for (--,-1) and (++,+1): both 5 and 5/8.

## Step 2: Props 1-4, run 1
Command: python3 props1to4.py run1_out.txt 16 16 800   (exit 0, 6.3 s). Output in run1_out.txt.
- P1 (truncation x<=25, tree depth<=6, 177 vertices, 15576 column pairs, each m): 0 nonzero inner products, all out-degree 2 without parallel arcs, all norms 2.
- P2a 0 fails of 136 (t=1..16, k=0..t-1) per (m,a), 4 combos; P2b, P2c 0 fails of 16 each. Renormalized reading (P2d) does NOT hold -> "without renormalizing" is load-bearing and the statement uses the reading that holds.
  P_stop = 1/2,0,1/8,0,0,0,1/128,0,0,0,1/512,0 (s=1..12), identical for all 4 combos. P_stop(5)=0: the two histories at the root at tick 5 cancel.
- P3a 0 fails of 87364 (tree vertex, t) pairs per combo, t<=16; P3b first mixed-gain tick = 5 in all 4 combos; first tick a tree vertex receives >=2 histories = 5. Root counts 1,0,1,0,2,0,5,0,14,... (Catalan).
- P4a 0 fails of 800 per combo; P4b 0 fails of 800 (nondecreasing, below 2/pi); P4c all 16 (4 T x 4 combos) printed values match to the 3 digits shown: 3.1195387e-5, 7.8782264e-6, 1.9794929e-6, 4.96116e-7. P4d a_T identical across combos for T<=800.
- Wording note: a_T is constant on stretches (1/2 at T=1,2; 5/8 at T=3..6; 81/128 at T=7..10): "increases" holds only as "non-decreasing".

## Step 3: Prop 5 exhaustive
Command: python3 prop5.py prop5_out.txt 5   (exit 0, 26 s). Output prop5_out.txt.
- V1 (statement's class: out-degree 2, no parallel arcs, loops allowed), n=1..5: 0+1+27+1296+100000 = 101324 digraphs, 204,... closed W (0+1+36+2160+201800 = 203997), 0 witnesses (W,e). Q1 holds.
- V2 (no loops): 7859 digraphs, 10661 closed W, 0 witnesses. Q2 holds.
- V3 (parallel arcs allowed; outside the class): witnesses at every n (1, 10, 171, 5428, 309145), first is a vertex with a double loop, W={0}, e=0. So "no parallel arcs" (in the definition of gain digraph, not repeated in the parenthetical of Prop 5) is load-bearing.
- Q4 counting identity (2|W| arcs inside closed W) 0 fails.
- My own proof: closed finite W has 2|W| arcs with tail in W, all with head in W; non-entry vertices take |W|-1 of them, so the entry takes |W|+1; without parallel arcs the entry has at most |W| in-arcs from W (one per tail, loop included). Contradiction. Uses only: W finite, out-degree exactly 2 on W, no parallel arcs. Loops, entry's outside arcs, W = whole digraph do not matter.

## Step 4: run 2 (larger bounds) and flatness count
Command: python3 props1to4.py run2_out.txt 20 18 1600  (finished, real 32.8 s; stdout in run2_stdout.txt). Same results: P2a 0/210 per combo (t<=20), P3a 0/349506 per combo (t<=18), P4a/P4b 0/1600 per combo, P4c 16/16 match, P4d True.
Command: python3 flat.py 400 : P_stop(s)=0 at 299 of 400 ticks (all 200 even ticks and 99 odd ticks, s = 5, 9, 13, ...: s ≡ 1 mod 4, s >= 5), the same for all four combos. So a_T stays flat at 299 of 400 steps; "increases" is true only in the non-strict sense.

## Step 5: REPORT.md written.
