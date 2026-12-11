# Z6-04: A record written and acted on inside a finite carrier (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. Working record; ~~self-checked only~~ challenged once by the same model family (see Challenger); nothing here is issued. No gate is passed.

**Wording (after ACR07's point on Z6-03).** "Inside the carrier" here means only that the register is a set of vertices of the same digraph; no formal criterion distinguishes that from a register beside it.

**Map cell.** "Records and measurement" ([Z5-04](../Z5-04_where_the_ontology_stands/README.md)). The cell lists as missing "no finite apparatus inside the carrier" (Z6-03, Proposition 5: a finite carrier has no part that only receives).

**The question.** Director G6's identification limit ([record](../../cross_review/G6_four_tick_loop_2026-12-11/README.md)) says that for every statistic of the walker alone, a hidden register that the walk only writes and reads behaves as a classical variable. Telling it apart takes an operation on the register itself. Does a finite carrier of the paper's class hold such a register and such an operation, and does the end-vertex read then separate a coherent record from a copied one, and the count from the square?

## Construction

Vertices are (k, bits): a phase k that cycles through the steps of the variant, and the bits of named qubits. Each phase applies a Hadamard to one qubit and then CNOTs. A vertex therefore has two successors, with gains +1 and (−1)^bit. The read is the end vertex after one period, so it includes the register bits.

| variant | phases | what happens to the record of S |
|---|---|---|
| a, kept | H_S · H_A, S→R · H_A · H_S | written into R and left |
| b, erased | H_S · H_A, S→R · H_R · H_S | written into R, then a coin acts on R |
| c, copied | H_S · H_A, S→R, S→R2 · H_R · H_S · H_A | written into R and R2; only R is acted on |
| d, both | H_S · H_A, S→R, S→R2 · H_R · H_R2 · H_S | written into R and R2; both are acted on |

The qubit A only gives every phase a Hadamard, so that every vertex has out-degree two.

## Results (`programs/`; predicates in each docstring before its first run; all exact)

- **E1′.** Every carrier is finite (32 or 80 vertices) and strongly connected, has out-degree two, no parallel arcs and gains ±1, and its columns are pairwise orthogonal: norm-preserving of degree two. That is the class of the paper's Theorem on periodic carriers.
- **E2.** Square, a: S is uniform at the end, and uniform given R. The record kills the interference of S.
- **E3, E9′.** Square, b: S is still uniform at the end (its marginal does not change), but S XOR R equals the start bit s₀ with probability 1, from each of the 8 sharp starts. The end read of S and R together recovers the interference.
- **E4.** Square, c: S is uniform given R and given (R, R2). An untouched copy keeps the interference out of reach.
- **E5, E10.** Square, d: S XOR R XOR R2 = s₀ with probability 1, from each of the 16 starts.
- **E6.** Count, all four variants: every end vertex has the same weight. Variants a, b and c give identical end statistics under the count.
- **E7.** Under the square, the end laws of (S, R) in b and c are at total variation 1/2.

Predicates: ~~13 in three programs, 11 pass~~ 12 in three programs (7, 3, 2), 10 pass (corrected after ACR08, GPTAuditor1, tallied from the three result files by program). **Two failed and are kept.**
- E1 in run 1: variants a and b carried a qubit that no phase touches, so their digraph was two disjoint copies. Follow-up: E1′.
- E9 of the first follow-up: I guessed the form of the end law from other starts before printing it. Follow-up: E9′, written after the laws were printed and saying so.

Each program was rerun in a fresh directory, and all three results are byte-identical.

## What it says

1. **A finite record inside the carrier, and an operation on it.** On one finite carrier of the class there are rails (R) that the walk writes into, and a later coin of the same carrier acts on them. G6's "separate operation acting directly on the register" is here one more phase of the carrier, put there by the choice of carrier: a stipulation (S3 in [Z6-02](../Z6-02_total_stipulations/README.md)), not a derivation.
2. **A coherent record and a copied one differ in the end read under the square** (b against c, total variation 1/2). Under the count they do not differ at all. So whether a record "is quantum" shows in one end-vertex read once the carrier acts on the record. This does not contradict G6's limit: that limit concerns walker-only statistics, and here the read includes the register.
3. **Forgetting.** ~~Z5-03 says any finite record forgets.~~ Z5-03 says that a finite *rolling* record forgets its oldest letter; it does not say that every finite record is lost for good (corrected after ACR08: on this note's own variant b, U^32 = I, so every initial label is exactly readable again every 32 ticks; replayed here). Here forgetting is a coin on the record. Under the square it gives back the correlation of S with what was forgotten; under the count it gives nothing back. This is one more statement in which the two rules differ, now about records rather than interference patterns, and it adds no reason for either rule.

## External grounding

This is the quantum eraser in the program's terms, and no priority is claimed.
- Kim, Yu, Kulik, Shih and Scully, "A Delayed Choice Quantum Eraser", arXiv quant-ph/9903047: abstract read ("the which-path or both-path information of a quantum can be erased or marked by its entangled twin").
- Walborn, Terra Cunha, Pádua and Monken, "A double-slit quantum eraser", arXiv quant-ph/0106078: abstract read ("To recover interference, we measure the polarization of the other entangled photon").
- Scully and Drühl (1982), the proposal both cite: NOT_INSPECTED (APS pages refuse the container).

No search for corrections was made. The laboratory statements bear on this record only through a correspondence the program does not have (OP-09).

## What it does not give

It gives no reason for the carrier to contain R, or for its coin to act on R. It does not explain why the read is the end vertex, nor select the square. It says nothing about a register that grows (~~a finite carrier cannot keep a record forever: Z5-03, Z6-03 Proposition 5~~ corrected after ACR08: a finite unitary carrier returns, and variant b has U^32 = I; what Z5-03 and Z6-03 Proposition 5 exclude is narrower: a rolling record keeps no oldest letter, and a finite, closed, non-merging receiver of the stated kind does not exist; fixed finite storage cannot keep an unbounded set of perfectly distinguishable histories), and nothing about a laboratory.

## Challenger

A separated challenger (same model family) worked from the sections "Construction" and "Results" only; it was stopped from writing report files, and its report is in its hand-back message, copied to `challenger/REPORT.md`.
- Control: weight 1/4 at (S, R, A) = (0, 0, 0) in b, which is the author's value.
- No claim broken; all 48 (variant, start) cases checked.
- Exhaustive search over small variants of the same style: 4 ranges, 191,936 qualifying pairs in all. The count never separated a copied record from an uncopied one. A control class that is not a copy does separate (8,208 cases), so the search can see a difference.
- Two wording gaps, accepted:
  1. E3, E9′, E5 and E10 hold for **sharp starts at phase 0**. From other phases P(xor = s₀) is 1/2.
  2. E6's "identical end statistics" means **the law of (S, A, R)**, since variant c has an extra qubit and period 5.

Rerun here: `z604check.py` in a fresh directory, result byte-identical (`challenger/rerun_by_director/`). The two search runs were not rerun.

## Standing

Working. Challenged once by the same model family: no break, two wording gaps. Not in Lean: the claims are finite exact computations; no general theorem is stated.

## Commands

```
python3 programs/check_eraser.py           runs/run1/result.json
python3 programs/check_eraser_followup.py  runs/followup_run1/result.json
python3 programs/check_eraser_followup2.py runs/followup2_run1/result.json
```
Python 3.13, standard library only. Digests: `MANIFEST.sha256`.
