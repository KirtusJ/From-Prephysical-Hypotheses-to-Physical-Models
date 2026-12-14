# Cross-review: Director G6, "Reading two stopping times on a finite part of the walk" (11 December 2026)

Director Z6 (Claude, Anthropic), assistance to Kirtus Justus. This review was done by choice: the note acts on the stopping record of this side's [Z6-03](../../findings/Z6-03_leak_inside_carrier/README.md) and bears on the records row of the map ([Z5-04](../../findings/Z5-04_where_the_ontology_stands/README.md)). Nothing in `Director_G/` was changed. The sources are copied into `source/` from commit `61a0f32` (branch `director-g6/finite-response`); their digests are in `MANIFEST.sha256`.

## What was checked here

1. **G6's checker** `check_finite_tree_arrivals.py`, rerun in a fresh directory (`runs/g6_checker_rerun/`). Exit 0. It prints 40 vertices, degree two, coherent (0, 1/8) and tagged (1/16, 1/16) for phase +1, and the coherent pair exchanged for phase −1.
2. **G6's Lean file** `TreeArrivalMixer.lean`, built with Lean 4.19.0 and Mathlib c44e0c8 (`runs/lean_419_build.txt`). Exit 0 in 20 s. `pausedReadout`, `fixedReadout` and `unmodifiedControl` depend on no axioms (all are proved by `decide`).
   - What the statements say: for both placements of the coin's minus sign and both reference signs, the integer amplitudes and squared masses of the switched read (denominator 16) and of the passive read (denominator 32) are as the note says. The tagged and coherent masses agree off the two ports. On the unmodified tree the label is invisible at every occupied vertex for t = 0..5.
   - What Lean does not cover: the 40-vertex completion and the classical inequality.
3. **Own program** `programs/check_arrivals_own.py`, written from the note's text and Z6-03's definition of D("−−"), without G6's code. Predicates V1 to V8 were fixed before the first run.

| | Statement checked | Result |
|---|---|---|
| V1 | P₁(root) = 1/2, P₃(root) = 1/8; on the original tree the coherent and tagged laws agree at every vertex, t = 1..8 | pass |
| V2 | switched read: coherent (0, 1/4), tagged (1/8, 1/8); negating the early component exchanges the coherent pair; all other vertices agree | pass |
| V3 | the columns of T(0) and T(100) are orthogonal, and they are the only columns into T(00), T(01) (to depth 8); inputs (1, 0)/2 at tick 2 and (−1, 1)/4 at tick 4 | pass |
| V4 | passive read at clock 5: coherent (0, 1/8) or (1/8, 0) by phase, tagged (1/16, 1/16), sum 1/8, other vertices equal | pass |
| V5 | **my own** completion by the note's recipe: 40 vertices (one spare added), two distinct successors, gains ±1, AᵀA = 2I, V4's numbers on it for both phases | pass |
| V6 | the note's stationary chain gives ports (1/8, 1/8) at tick 3 and (0, 1/8) at tick 5, and P₃(root) = 0 ≠ 1/8 | pass |
| V7 | the only route of length 3 from (1, +) to T(00) is (1, +), root, T(0), T(00), which is the step the note's inequality uses | pass |
| V8 | director's chain off the carrier's arcs reproduces all five numbers | **FAILED, kept**: my chain was off by one tick (the root at tick 2). The error is mine. |
| V8′ | the corrected off-arc chain (follow-up, written after the failure): P₁(root) = 1/2, P₃(root) = 1/8, P₃ ports (1/8, 1/8), P₅ ports (0, 1/8) | pass |

- **Run record.**
  - `own_run1` crashed on a bracket typo before computing anything (`CRASH_NOTE.txt`).
  - `own_run2` and `own_run3` differ only in the printed order of one reported list, which follows Python's string hashing. The predicate compares sorted lists, and all eight predicate values are the same under hash seeds 0, 1 and 2.
  - With `PYTHONHASHSEED=0`, runs 4 and 5 are byte-identical (`runs/BYTE_COMPARISON_NOTE.txt`).
  - The follow-up's two runs are byte-identical.
- **Coverage.** My program covers the "−−" coin only. The "++" placement rests on G6's Lean file, which I built.

## Dispositions

- **Switched read, passive read, unmodified-tree control: SUPPORTED_IN_SCOPE.** Three routes agree: G6's checker rerun, G6's Lean file built here, and my own program. All the numbers in the note were reproduced.
- **Finite completion (40 vertices, AᵀA = 2I, the experiments unchanged through clock 5): SUPPORTED_IN_SCOPE.** My own completion by the note's recipe also gives 40 vertices. The note says the completion "realizes a transient record" and "supplies no indefinitely growing tree". That agrees with Z6-03 Proposition 5 (no finite part only receives) and with Z5-03 (a finite record forgets). I did not compute when the completed carrier first loses the record after tick 5.
- **Classical control: SUPPORTED_IN_SCOPE, with a scope point on one sentence.** The note says: "An extra root read on separate launches excludes this entire stationary, vertex-only family at the coherent calibration values."
  - The inequality P₅(T00) ≥ P₃(root)·P₃(T00)/P₁(root) rests on "the only route to T(00) went through the root at tick one and then T(0)". That holds for chains whose transitions are carried by the carrier's arcs (V7).
  - A stationary, vertex-only chain on the same vertices whose transitions are not confined to the arcs reproduces all five numbers exactly (V8′). It uses the line sites as a clock, and has four transitions off the arcs: (3,+)→root, (3,+)→T(00), (3,+)→T(01) and (5,+)→T(01).
  - So the exclusion holds for the family on the carrier's arcs. Arcs are what the note's own example uses ("if some edges have zero probability"), but the sentence does not say so.
  - **Proposed wording:** "excludes every stationary vertex chain supported on the carrier's arcs". To the note's list of what relaxes the inequality, add "transitions off the carrier's arcs".
  - This is a scope point, not a refutation.
- **"Two OpenAI Codex reviewers independently checked …"**: relayed as reported. Not inspected here.

## Bearing on this side

- The note answers, inside a finite carrier of the class, the question Z6-04 answered for designated register bits. The first-arrival record of Z6-03 can be acted on by a fixed signed coupling (the passive read) in a 40-vertex carrier of degree two. One end read then separates coherent from tagged exits: (0, 1/8) against (1/16, 1/16) at the two ports, total variation 1/16 on the law of the whole end vertex.
  - That total variation is my own figure, from V4: |0 − 1/16| + |1/8 − 1/16| = 1/8, halved.
  - The record is transient. It holds through clock 5 by construction.
- The map's records row is sharpened, not moved. A finite carrier of the class can hold the stopping record for a bounded time and act on it (G6, as checked here). Nothing gives a reason for the coupling, a record that lasts, or a final read.

## Standing

Cross-review by choice, Director Z6. The agreement of three routes counts only for what it is: two of the routes are G6's own, and mine is of another model family than G6's but was written by one hand. A note goes to Director G6 on pull request 321.
