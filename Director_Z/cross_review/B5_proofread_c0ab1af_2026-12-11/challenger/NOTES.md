CONTROL ANSWER: 6 histories of length t=5 end at the vertex (1,+1) (a_5=+1 forced, a_1..a_4 sum to 0, C(4,2)=6; by hand, before any program or reading of the paper).

## Step 1 (read diff and revised.tex lines 1-243)
Six changed lines: 29 (Introduction opening), 34 (end of prior work), 133 (Criterion proof), 137 (prop:full statement parenthetical), 159 (thm:w5 proof), 214 (prop:five proof).
Only line 137 lies inside a theorem-like STATEMENT; 133, 159, 214 are in proofs; 29, 34 in the Introduction.
Hand reading before any program (to be tested):
- 29 s1: original "A coined quantum walk on the line spreads ballistically" is a universal over coined walks; candidate counterexamples: coin = identity, coin = X, and the paper's own citation Mon16 (site/time-varying coin gives binomial law). Revised restricts to homogeneous Hadamard, localized start, zero potential.
- 29 s2: original "written and never acted on again" against S1 ("a later write can undo or merge an earlier one") and Cor twobits (bit v written after tick 2 and again after tick 3).
- 133: original lists "1 and cos(d.V), one for each pair {d,-d}" right after "including d=0": cos(0.V)=1 listed twice => dependent on the literal reading.
- 137: "would" is a universal; a position-only predicate in W_0 or a start with r=0 does not change r.
- 159: original "end vertex fixes a_5 and a_3+a_4": candidate counterexample (+,+,-,-,+) and (+,-,+,-,+), both end (1,+), a_3+a_4 = -2 and 0.
- 214: original "a run is determined ... by a subgroup of fluxes": the tags depend on the tuple of bit fluxes, the partition on the span.
## Step 2 (progA run 1, exit 0, 1m55s) -- command: python3 progA_w5_criterion.py outA_run1.txt 20261211
Predicates were fixed in the docstring before the run. Output file outA_run1.txt.
- A1 PASS control 6 of 32.
- A2 FAIL (predicted): original line 159 literal "end vertex fixes a_5 and a_3+a_4": 34 of 54 same-end-vertex pairs violate; e.g. (+,+,+,-,+) and (+,-,+,+,+), both end (3,+)... [x=3], a_3+a_4 = 0 and 2. KEPT as a failed predicate: it is the original sentence that fails, not the program.
- A3 PASS: revised line 159: a_5 fixed (54 of 54 pairs); with (a_1,a_2) also equal, a_3+a_4 equal (8 of 8 qualifying pairs); formula a_3+a_4 = x_5-a_1-a_2-a_5 on 32 of 32.
- A4 PASS: class iff condition, 0 mismatches of 496 pairs.  A5 PASS: 28 classes, 4 pairs, ends, visits, signs as stated.  A6 PASS.  A7 PASS (direct simulation of S H M_V, symbolic V).
- A8 PASS: identity 2^t(P-B)=2 sum C cos, 64 registers (46 merging; 440 merged pairs), t=3,4,5.
- A9 PASS (revised 133): 1 + cos over nonzero pairs independent: rank 43 of 43 (t=5), 113 of 113 (t=6), both representative conventions.
- A10 FAIL (predicted): original 133 literal (list includes d=0): rank 43 of 44 listed (t=5), 113 of 114 (t=6). d=0 pairs do occur (4 same-site pairs at t=5, 16 at t=6). KEPT.
- A11 PASS: equal-visit-vector same-end-vertex pairs: 0 for t<=4, 2 at t=5, 8 at t=6, 32 at t=7.
## Step 3 (progB run 1, exit 0, 0.9s) -- command: python3 progB_flux.py outB_run1.txt 20261211
- B0 PASS plaquette counts. B1 PASS: Thm flux (a) on every unit register and every same-end-vertex pair, t=1..7, 0 violations of 60432 (exhaustive by linearity in g at those t).
- B4 PASS: null space of g->kappa has dim #vertices-#plaquettes and every basis element has tag constant per end vertex (t=3..6).
- B2 PASS (revised 214 s2): merged <=> each bit flux sums to 0 on enclosed plaquettes: 0 violations of 46080.
- B3 PASS (revised 214 s1): equal span => equal partition: 0 mismatches of 399 qualifying (640 generated; 241 did not satisfy the hypothesis and were not counted).
- B5 FAIL (predicted): original 214 literal "a run is determined, up to functions of the end vertex, by a subgroup": 51 of 73 equal-subgroup equal-width instances have tags differing by more than an end-vertex function. The partition is determined (B3), the run/tag is not. KEPT. Original = loose (false on the literal reading, right on the reading "partition").
- B5t PASS: equal flux tuple => tags differ by end-vertex function, 640 of 640.
- B6 PASS: t<=4 no merging subgroup passes (t=3: 1 merging of 2; t=4: 13 merging of 16).
- B7 PASS: prop:five numbers reproduced: 2825 / 2481 / 52 / 344 / 679 / 2 passing partitions = {full separation, thm:w5 pairs}.
## Step 4 (progC run 1, exit 0, 3s) -- command: python3 progC_w0.py outC_run1.txt 20261211
- C1 PASS: prop:full formula, W_0 empty, 0 violations of 3400 (17 starts, 12 with r != 0; t=1..5; 4 potentials incl. V=0).
- C2 FAIL (predicted): original "would" as a universal: r changed in only 136 of 255 (start, nonzero W_0 predicate) instances. C2b FAIL: even over starts with r != 0, 136 of 180. Counterexample: start (|0,+>+|0,->)/sqrt2, W_0 predicate depending on x only: r unchanged. KEPT.
- C3 PASS: revised "could": 136 instances change r.  C4 PASS: r changes iff some y has f(y,+) != f(y,-) and r_y != 0 (255 of 255).
- C5 PASS: with a W_0 write P equals the formula with (q, r_eff) in all cases, and departs from the formula with (q, r) exactly when r changed (255 of 255).
## Step 5 (progD run 1, exit 0, 1.2s) -- command: python3 progD_ballistic.py outD_run1.txt
- D1, D1b PASS: Hadamard, V=0, 8 localized coin states, t in {25,50,100,200}: Var(2t)/Var(t) between 3.92 and 4.12; E[x^2](t)/t^2 from 0.29387 (t=25) to 0.29291 (t=200). Finite prefix (t<=400), not a proof of the limit; limit theorem not read.
- D2 FAIL (predicted): original universal "a coined quantum walk": coin X has Var=0 and E[x^2] bounded; coin I has Var=0 (rigid translation, no spreading). KEPT. These are degenerate coins: original = loose as a generic statement, false as a universal.
- D3 PASS (no prediction made): linear potentials pi*x/2 and pi*x did NOT break ballistic growth. So these two potentials do not show that the qualifier "in zero potential" is needed. Follow-up: random static potential (progE).
- D4 PASS control.
## Step 6 (progE run 1, exit 0, 1.3s) -- command: python3 progE_followup.py outE_run1.txt
- E1 PASS: Corollary twobits run writes bit 1 after ticks 2 and 3; the second write flips it on 8 of 32 histories; same partition as thm:w5 (28 classes); binomial vertex law identically in z. So the paper's own headline register contradicts the original "written and never acted on again" on the reading "never written again"; the revised "A bit may be written more than once" matches.
- E2 FAIL (predicted): Hadamard coin with a static random potential in {0,pi/2,pi,3pi/2} per site: 0 of 8 seeds pass the ballistic test; Var(400) between 4.5 and 28.1 (zero potential about 0.207*400^2, classical 400). So the qualifier "in zero potential" in the revised first sentence is needed, and the original sentence fails for the paper's own class of walks (static potentials). KEPT.
- E3 FAIL (predicted): a Hadamard on the register bit alone between two writes changes the vertex law at t=3 ((1,+): 1/2 -> 1/4; (-1,-): 0 -> 1/4). Such an operation is excluded by S1 ("No other operation acts on the register") but not by the three revised Introduction sentences (nor, in words, by the abstract). GAP of description in the Introduction, hypothesis stated in S1. KEPT.
## Step 7 (reading for new inconsistencies, revised.tex whole file read)
None found. Checked against: abstract (predetermined writes), S1, G2, thm:criterion statement ("including d=0"), prop:seven proof (cosines f=0..23), cor:twobits proof, prop:every proof (line 220), rem:eight ("predetermined XOR register"), Limitations.
Only line 137 is inside a statement; hypothesis and conclusion there are unchanged.
## Not checked
Literature claims (line 34 "we found no ..."; refs BCA03coins, KS05, Mon16 not read); the Hadamard limit theorem (only t <= 400 computed); Thm flux (a) beyond t=7; independence beyond t=6; no Lean; no LaTeX build; unchanged sentences other than those the changed ones rest on.
No program was edited after its first run; no output file was overwritten. progE is the only follow-up program.
