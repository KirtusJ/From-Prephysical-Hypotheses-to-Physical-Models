# Challenger report: Z6-03 STATEMENT.md (Propositions 1 to 5)
This was a separate first pass by the same model family as the author. It is not independent review. Input: STATEMENT.md only. Directory: /tmp/claude-0/s/848288062034/scratchpad/z603_challenger_2/

**Control.** In D("--") from (1,+1) at t=3, 5 histories end on tree vertices: 1 at the root (amplitude -1) and 4 at depth 2 (amplitude +1 each). The square weight on the tree is 5/8. The values for (--,-1) and (++,+1) are the same.
Command: `python3 control.py -- 1 3`

**Commands** (all exit 0. Outputs are in the files named):
- `python3 props1to4.py run1_out.txt 16 16 800`
- `python3 props1to4.py run2_out.txt 20 18 1600`
- `python3 prop5.py prop5_out.txt 5`
- `python3 flat.py 400`
Arithmetic is exact (int and Fraction). Floats are used only to print 2/pi - a_T (mpmath, 50 digits).

**Prop 1: NONE FOUND.** I checked a truncation with x<=25 and tree depth<=6 (177 vertices, 15576 column pairs for each m). There were 0 nonzero inner products. Every vertex has two distinct successors, and every column norm is 2. My own argument covers the infinite digraph: columns share a row only when they have the same x, and those pairs give (+1,+1)·(+1,-1)=0 for -- and (-1,+1)·(+1,+1)=0 for ++. Tree columns never share a row with line columns.

**Prop 2: NONE FOUND.** Reading attacked: P_stop is the squared norm of the unnormalized state at site 0, covering both (0,±1). I checked both m, both starts, t=1..20, and every k from 0 to t-1, including k=0 and k=t-1: 0 failures of 210 for each combination. No tree vertex of depth >= t is reached (0 of 20). The line weight equals 1 - Σ P_stop in 0 failures of 20. The renormalized reading fails, so the words "without renormalizing" are load-bearing and pick the reading that holds. P_stop is 1/2, 0, 1/8, 0, 0, 0, 1/128, ... in all four cases.

**Prop 3: NONE FOUND.** I enumerated all 2^t histories for t<=18. For each combination, the claim "receives exactly as many histories as the root received at tick t−k" held in 0 failures of 349506 (vertex, t) pairs. The first tick at which the root receives histories of both gains is 5 in all four cases. This is also the first tick at which any tree vertex receives two or more histories. Root counts are 1,0,1,0,2,0,5,0,14,... (Catalan numbers).

**Prop 4: NONE FOUND, with one WORDING point.**
- c_T was computed by count propagation, not from the formula. It equals 1 - C(T,⌊T/2⌋)/2^T in 0 failures of 1600 for each combination.
- The printed values reproduce to the digits shown in 16 of 16 cases (4 values of T × 4 combinations): 3.1195387e-5, 7.8782264e-6, 1.9794929e-6 and 4.96116e-7. a_T is identical across the combinations for every T<=1600.
- Wording: the statement says "a_T increases to 2/π". a_T is non-decreasing but flat at 299 of 400 steps, because P_stop(s)=0 for every even s and for odd s = 5, 9, 13, .... The claim is true only in the non-strict sense.
- That the limit is exactly 2/π is not proved here. I only found a_T < 2/π for every T<=1600, with the gap shrinking roughly like T^-2. I did not read the cited source (arXiv quant-ph/0207008) because the network was off-limits. Its 2/π claim is NOT_INSPECTED.

**Prop 5: NONE FOUND.** I searched every digraph on n=1..5 vertices with out-degree 2 and no parallel arcs, loops allowed: 101324 digraphs and 203997 closed sets W, including W equal to the whole vertex set. Every entry vertex was tried, and the entry's own arcs, from inside or outside W, were left unconstrained. There were 0 witnesses. The same search without loops (7859 digraphs) also found 0.
- The no-parallel-arcs condition is load-bearing. With parallel arcs allowed (outside the class), witnesses exist at every n; the first is a single vertex with a double loop.
- Minor wording point: Prop 5's parenthetical "(out-degree two everywhere)" restates only out-degree. The no-parallel-arcs hypothesis comes from the definition of "gain digraph", so it is stated, but not in the proposition itself.
- My proof: a closed finite W has 2|W| internal arcs. The non-entry vertices take |W|-1 of them, so the entry would need |W|+1 arcs from W. Without parallel arcs the entry can receive at most |W|. This uses only that W is finite, so the result also holds for a finite W inside an infinite digraph.

**Failed predicates:** none failed as written. P2d (the renormalized reading) came out False as expected. It is kept as a reading check, not counted as a predicate.

**Not checked:**
- Props 2 to 4 beyond the bounds above (t<=20, t<=18 and T<=1600). The finite checks are not universal proofs.
- That the limit is exactly 2/π.
- Prop 5 for n>=6 (my proof covers it, but it was not computed).
- Lean.
