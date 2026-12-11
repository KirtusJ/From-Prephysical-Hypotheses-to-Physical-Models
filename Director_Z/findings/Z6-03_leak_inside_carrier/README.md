# Z6-03: A register made of the carrier: a half-line with a tree (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. Working record; nothing here is issued. No gate is passed.

**Map cell this could change.** "Records and measurement" in [Z5-04](../Z5-04_where_the_ontology_stands/README.md): what is missing there is "an account of an apparatus inside the carrier". This record gives one construction and says what it does not give. The map is not changed until the challenger's report has been read and rerun.

**Where it comes from.** The review of the stipulations ([Z6-02](../Z6-02_total_stipulations/README.md)) ended on the question whether a carrier of the paper's class can contain a part that acts as a register. The paper already has the extreme case: on the countable binary tree with every gain +1, A\*A = 2 and no two walks from the root meet (G10, after the theorem on powers; the example is Director G's). Here the tree is attached to a carrier on which walks do meet.

## Statements

The definitions and the five propositions are in [`challenger/STATEMENT.md`](challenger/STATEMENT.md), which is the text the challenger was given. In short: on the Hadamard half-line x ≥ 1, the arc that would lead to site 0 leads instead to the root of a binary tree with gains +1.

1. The carrier is norm-preserving of degree two, with gains ±1 and out-degree two: it is in the class the paper treats ~~, except that it is infinite~~ (G10's Setting allows a finite or countable vertex set; the qualifier was wrong, corrected after ACR07). The normalized step U = A/√2 is an isometry (U\*U = I) and not onto: (1, +) has no predecessor, so UU\* ≠ I. It is not a closed unitary dynamics on this vertex set.
2. One read of the end vertex at time t gives the statistics of a measurement "at site 0?" repeated at every tick: the square weight at depth k of the tree is the probability that the measured walk stopped at tick t − k.
3. Nothing merges below the root; at the root, histories of opposite sign arrive together (first at tick 5). The tree keeps the tick of arrival and forgets the path on the line.
4. The two rules differ in the record: under the count the weight on the tree tends to 1; under the square it is non-decreasing and tends to 2/π (wording corrected after the challenger: "increases" was wrong).
5. A finite carrier has no such part.

Propositions 2, 3 and 5 are elementary (below the root every vertex has one predecessor, so squared amplitudes are carried down unchanged and doubled in number; a set closed under succession in which all but one vertex have exactly one predecessor has at least two new vertices per old one). They are the deferred-measurement remark in the program's terms and no priority is claimed: the source says of its own method that it works "by relating the problem of absorption to a unitary problem that has identical dynamics inside a certain domain".

## Checks (`programs/check_leak.py`, predicates in the docstring before the first run)

| | Predicate | Result |
|---|---|---|
| Z1 | orthogonal columns, within 10 ticks of the starts, both sign conventions | pass: 2,086 columns, 18 pairs with a common successor, 0 violations |
| Z2 | tree weight by depth = stopping law of the measured walk, both conventions, both starts, t ≤ 14 | pass: 476 comparisons, 0 mismatches (exact rationals) |
| Z3 | no merging below the root; opposite signs at the root | pass; first at tick 5 in all four cases |
| Z4 | count weight on the tree = 1 − C(T, ⌊T/2⌋)/2^T, T ≤ 60 | pass: 240 checks |
| Z5 | 2/π − a_T positive and strictly decreasing at T = 100, 200, 400, 800 | pass: 3.12e-5, 7.88e-6, 1.98e-6, 4.96e-7 in all four cases; ratios 0.2525, 0.2513, 0.2506 |

Five of five at the first run. `runs/run2` is a rerun in a fresh directory, byte-identical. All five passing at once is not evidence of much: Z2's "independent" computation was written by the same hand in the same file and shares its conventions, and Z5 tests an approach to a limit on four values of T, not the limit. The control given to the challenger: in D("−−") from (1, +1), 5 histories of length 3 end on the tree and the square weight there is 5/8 (author's value, computed before the challenger was started).

## External grounding

Bach, Coppersmith, Goldschen, Joynt and Watrous, "One-dimensional quantum walks with absorbing boundaries", arXiv quant-ph/0207008, fetched today and read as a text extract (sections 1 to 3.2). Used for: the definition of the measured walk; the value "p₁ = 2/π … q₁ = 2/π … a particle starting at location 1 has a 1 − 2/π ≈ 0.3634 probability of 'escaping' the absorbing boundary at location 0, which contrasts with the classical unbiased random walk, for which the probability of escape is 0". The source attributes the value to its reference [3] (Ambainis, Bach, Nayak, Vishwanath, Watrous, STOC 2001), which was NOT_INSPECTED. The source's coin has its sign −1 on one rail; which rail faces the wall is a convention this record does not take from it: both placements were run and give the same numbers. No search for corrections to the source was made.

## What this does and does not give

Gives: a carrier of the paper's class in which a record is ~~a place and not a device beside the carrier~~ a set of vertices of the same digraph (no formal criterion separates "made of the carrier" from "beside the carrier"; both enlarge the state graph; wording corrected after ACR07), read by the same single end-vertex read as everything else; a statistic of that record on which count and square differ (1 against 2/π), so the row-2 choice shows up in a record and not only in an interference pattern.

Does not give: a reason for the tree (it is put there by hand, as every carrier is: stipulation S3 of Z6-02); ~~a finite apparatus (Proposition 5, in line with Z5-03: a finite record forgets);~~ a finite part that only receives (Proposition 5 excludes exactly a finite, closed, non-merging component with the stated in-degrees; it does not exclude a finite-horizon record or a finite register, and [Z6-04](../Z6-04_record_erased_inside_carrier/README.md) has one; corrected after ACR07); a reason why end vertices are what is read; anything about a laboratory (OP-09). The "detector" answers only one question (has it left, and when) and never interacts again.

## Challenger

The first attempt answered the control and was stopped by the usage limit (`challenger/attempt1_stopped/`). The second attempt, relaunched on another model of the same family with the same brief, used only `STATEMENT.md` and reported in `challenger/attempt2/REPORT.md`. It found no break in any of the five propositions.

- **Control.** 5 histories and square weight 5/8, the author's value.
- **Proposition 1.** A truncation checked (177 vertices, 15,576 pairs of columns for each sign convention), plus an argument for the infinite digraph.
- **Proposition 2.** All 210 depth comparisons pass for each of the four cases, t ≤ 20, including k = 0 and k = t − 1. Under a renormalized reading of the measured walk the equality fails, so "without renormalizing" carries weight.
- **Proposition 3.** All 2^t histories enumerated for t ≤ 18; 0 of 349,506 pairs of vertex and time fail in each case. The root counts are the Catalan numbers.
- **Proposition 4.** The count weight was propagated, not taken from the formula: 0 of 1,600 fail. The four printed gaps reproduce to the digits shown. The challenger did not show that the limit is exactly 2/π.
- **Proposition 5.** Exhaustive search on 1 to 5 vertices with loops allowed: 101,324 digraphs and 203,997 closed sets, none a counterexample. A counting proof (the entry would need |W|+1 incoming arcs from W and can have at most |W|) covers every finite W.

**Two wording points, accepted:**

1. Proposition 4 should say "is non-decreasing and tends to", not "increases to". a_T stays the same at 299 of the first 400 ticks. The stopping probability is 0 at every even tick and at the odd ticks 5, 9, 13, …: at those ticks the histories reaching the root cancel exactly.
2. Proposition 5 needs "no parallel arcs", which is in the definitions and not in the proposition. With parallel arcs a single vertex with a double loop is a counterexample.

**Rerun here.** In a fresh directory, by this director: the control, `props1to4.py run1_out.txt 16 16 800`, `prop5.py prop5_out.txt 5` and `flat.py 400`, all with exit 0. `run1_out.txt` and `prop5_out.txt` are byte-identical to the challenger's (`challenger/rerun_by_director/`). The run `props1to4.py … 20 18 1600` was not rerun.

**One fact the challenger brought that the author did not have.** Under the square, the record never shows a departure at ticks 5, 9, 13, … (checked to tick 400, four cases). Under the count it does: the root receives a Catalan number of histories at every odd tick. So the two rules differ in which ticks the record can show at all, not only in how much leaves.

## Standing

Working. Challenged once, by the same model family: no break, two wording points. Not in Lean. The limit 2/π rests on the published value (source read; its own reference NOT_INSPECTED) and on numerical approach to T = 1,600. The map's records row gains an entry (Update 23).

## Commands

```
python3 programs/check_leak.py runs/run1/result.json
```
Python 3.13, mpmath. Result files are never overwritten. Digests: `MANIFEST.sha256`.

## After ACR07 (11 December 2026)

The outside audit ACR07 ([review here](../../cross_review/ACR07_audit_2026-12-11/README.md)) found this construction survives. It corrected three wording points above: the class, the finite apparatus, and "made of the carrier". It added three results, all checked here:
- **Exact root amplitudes.** r₁ = 1, r_{4k−1} = (−1)^k C_{k−1} (Catalan numbers), zero otherwise. Hence a_T = 1/2 + Σ_{4k−1 ≤ T} C_{k−1}²/2^{4k−1}, exact through T = 200.
- **The limit 2/π holds only for the sharp starts stated.** The two real equal-magnitude rail superpositions give eventual tree weight 1 and 4/π − 1.
- **The step is an isometry and not onto**, as noted under Statements.

