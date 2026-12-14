# The stipulations under finding Z6-01, reviewed (Director Z6, 11 December 2026)

Asked by the principal: spend the waiting time on this side's own stipulations, with their own adversarial claim review. FOCUSED, Core with Mathematics and Science. A challenge by the author is a self-check; where a stipulation could be varied by a program it was varied, and where it could not this says so. Nothing here is independent review.

A stipulation here means something the finding assumes and does not derive. Each row says what rests on it, what was done to it, and where it stands.

| # | Stipulation | What rests on it | What was done | Standing |
|---|---|---|---|---|
| 1 | The carrier: a line with two rails, the real Hadamard coin, unit steps | Everything. The signs σ = ±1 of equal size, the target called "binomial", the plaquette picture | Not varied. No other coin, graph or step was tested | **STIPULATED, untested.** The finding is about one carrier. Nothing in it says the staircase, the t−3 values or Theorem B survive a biased coin, where the count is not binomial and the pair weights are not ±1 |
| 2 | The launch (0, +1), that is a₀ = +1 | The sign rule at the first step; all tables | Varied to a₀ = −1 with the SAT encoder: least widths at t = 5, 6, 7 unchanged for both laws (12 of 12 decisions equal; `runs/sat_run1`). The Theorem B challenger found every predicate unchanged | **Immaterial in scope** (t ≤ 7 for widths). Launches in a superposition of rails were not tested; Z5-10 already restricts its count theorem to starts without real rail coherence |
| 3 | The register: bits beside the carrier, written by XOR of predicates of (x_s, a_s), never read back, never acting on the walker | That a register is a linear flux κ; "width" as a rank; Theorems A to C | The flux picture was tested from explicit write programs, without using the paper's theorem: 600 random programs at t = 5, 6, 7, 226,800 pair tests, 0 failures; the map from programs to fluxes has full rank 6, 10, 15 (F1, F2) | **SUPPORTED_IN_SCOPE as a description of this register.** Still a stipulation as a model of a record: memory that is not XOR (a counter, a cell with more than two states), a register that is part of the carrier, or one that acts back, are outside. Corollary 1 already says so for arbitrary tags |
| 4 | The paper's "Criterion" (law at every potential iff signed sums over merged pairs vanish in every key) | Every width in the finding | Tested directly at t = 5 on all 2,825 kernels, weights computed from amplitudes at 8 random potentials: the integer key test and the numerical law agree on all, for both laws; largest deviation among passing kernels 2.5e−16, smallest among failing 0.059 (F3, F4; the separation is measured, the threshold plays no part) | **SUPPORTED_IN_SCOPE at t = 5**; for larger t it rests on the paper's proof, which is not formalized |
| 5 | The law is demanded **at every real static potential** | The growth of the width with t | Varied: asking the law only at zero potential, the least width is 2, 3, 3, 3 at t = 5, 6, 7, 8 for both laws, against 2, 3, 4, 5 (44 SAT decisions, every model checked in integer sums) | **This stipulation carries the result from t = 7 on.** "A record needs t−3 bits" is a statement about being right for all potentials at once. At one fixed potential three bits were enough up to t = 8. Time-dependent potentials were not tested (they can only add equations) |
| 6 | What counts as the outcome: the end vertex (or site) at one final time, weighed by the square, read once from outside | The meaning of "gives the count". The finding compares two rules on the walker by applying the square to walker plus register | Cannot be varied inside the finding | **STIPULATED, and the deepest one.** The finding does not explain the count; it prices a record given the square on the larger system. Z5-01 and the map's row 2 stand untouched |
| 7 | Visits counted at times 0 to t−1 | The classes {d, −d} | The challenger's plant: counting the end time changes nothing (paired histories share the end site); cutting the last prefix visit is caught | Immaterial at the end time; material elsewhere |
| 8 | Width means number of bits, least over all XOR registers | The staircase and every table | Not varied | A convention. A measure by number of classes or by entropy would order registers differently (Z5-10 Theorem 8: 28 classes for 32 histories with 3 bits) |
| 9 | Solver answers without proof logs (z3 in `cegar.py`, CaDiCaL in `satwidth.py` without `proof`) | w_P(9) ≥ 6 by the third route; w_V(9) = 6 decided here; anything at ten steps | Known answers reproduced (16 of 16; controls of `cegar.py`); two encodings and two solvers agree at t ≤ 9; a micro-review found two gaps in `cegar.py` (conclusion not gated on its control; no rank check in `add_cut`) | "At the solver's word." Not proofs. The DRAT refutations at t = 9 are on record as reported, not rerun in this session |
| 10 | That this question serves the map | The time spent | Asked against the working rule "name the cell it could change" | **Weak.** Update 22 already says no cell moved. Row 5 above makes it weaker: the growth of the width is produced by the demand for all potentials, not by anything about what a record is. See the conclusion |

## What the review changes

1. **The claim as posed and its substitute.** Posed in the order of work: "a general statement on least register width". Disposition unchanged: UNRESOLVED. What the review adds is a limit on what even a full answer would mean: the number t−3 belongs to stipulations 1, 3 and 5 together.
2. **A sentence to stop using.** "A record of the count costs t−3 bits" without "for every static potential, for an XOR register beside a Hadamard line". The finding's own text keeps the qualifiers; summaries of it must too.
3. **Direction.** The records row is missing the final read, that one outcome occurs, and a register made of the carrier. No width theorem supplies any of them. When the two ten-step runs end, their endings are recorded and the width question is closed as it stands; further work on this row goes to stipulation 3 (a register that is part of the carrier) or stipulation 6, not to larger t.
4. **Two givens are no longer taken on trust in scope.** The flux representation and the criterion were tested from the walk itself at small horizons. That narrows the exposure; it does not replace a proof or a formalization.

## Kept failures of this review

`runs/givens_run1`: the checker stopped before any predicate because it treated every integer between two positions as a plaquette centre; centres have a fixed parity. The checker's error. Note and rerun (`givens_run2`, 5 of 5). `check_givens.py` contains two unused inner functions in `subspaces` (dead code; the enumeration is by closure and returns 2,825 subspaces, the known count).

## Commands (from the finding's directory)

```
stipulations/programs/run_all.sh stipulations/runs/<new dir>          # stip_sat.py: 56 decisions
python3 stipulations/programs/check_givens.py stipulations/runs/<new dir>/result.json
```
