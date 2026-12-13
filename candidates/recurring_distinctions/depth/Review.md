# Adversarial review · R8 · stipulated total ontology candidate v0.1

[Question and first-pass commitments, G1–G3](Basis.md) · [Mathematical analysis](README.md) · [Reproduction](Replay.md)

## G4 · Examination and construction

The favorable case was that the reviewer's binary feedback construction might exhaust the original endpoint rule. Within that construction all counts reproduced. The decisive challenge was to remove the assumed action of the mate while keeping the directed successor and every endpoint requirement fixed.

1. [Direct search](census.py) takes the least unmatched point and pairs it with each remaining point. This enumerates every matching once. Starting from every pair covers all possible first comparisons because succession is onto. A repeat can never be repaired by a common continuation. The survivors were checked by explicit binary strings on every representative. Rotations of the representatives reproduce the full surviving set.
2. [Graph search](graphs.py) assigns the two outgoing neighbors of each newly reached vertex. All vertices must be reachable. Any unseen neighbors can be numbered in order of discovery. Rejecting excess indegree or a repeated endpoint of a partial walk cannot discard a valid graph. The completed graphs have both degrees two and the required walk property. Every circuit uses the chosen initial edge and can be rotated to start there. First-appearance numbering of its departure trace removes vertex names. The least such trace across the tours is a complete graph identifier because a trace recovers all arcs. Every tour class then yields a pairing. This code does not import the direct search.
3. The first graph implementation mixed original vertex numbers with normalized traces. Its relabelling test failed at depth three. Recomputing the successor sets in the same numbering as the trace fixed that defect. All depths were rerun. The two algorithms now agree on class sets, stabilizers, marks, row counts and address counts. The graph route was written after observing the direct census. There is no claim of blinded replication.
4. The constructive test kept the actual reachable sets as observations. After noticing that their windows distinguished all phases even in the four-row systems, I strengthened the test to compare the entire surviving set after every prefix with a separately enumerated path set. The general proof and the extra checks are follow-up work on G3 item 5. They do not change the acceptance test for the original one-bit mark.

## G5 · Findings and evidence

| Question | Disposition | Decisive evidence |
|---|---|---|
| Did the original release replay? | Supported for the archived calculations. | Exact ZIP hash, CRC, 12/12 payload hashes, 105 trials, eight passing pairings, 74,896 hierarchy checks, 707,264 root choices and 13 original Lean declarations. All three regenerated JSON objects matched. |
| Does the depth-two case lose uniqueness up to rotation? | Refuted. | Both passing pairings lie in one orbit. The mark is always one. Selecting a phase by 00 fails. |
| Does the reviewer's family have eight depth-four classes with 7–10 addresses? | Supported in that family. | The 256 truth tables yield 16 full cycles and eight mate classes. |
| Do all depth-four pairings fail bijective decoding? | Refuted. | Two formally checked witnesses. Direct matching and graph counts give exactly two successes in 40 classes. |
| Is depth three distinguished by joint recovery of the address and last-bit mate with the original mark? | Supported under the stated cyclic-window convention. | Explicit small cases, the shift representation and parity obstruction in [§4](README.md#4-why-depth-three-is-exceptional). |
| Can richer observations recover phases? | Supported conditional on row access. | General prefix and final-set theorems. All 10,312 labelled phase histories checked, including 10,240 at depth four. Each positive-length prefix agreed with the direct path set. |
| Do the mathematical results supply a physical observer or select an actual ontology? | Unresolved. | No implementation or calibration test was given. |

**Adverse controls.** [audit.py](audit.py) used separate copies. Replacing the chords 0–1 and 2–5 of witness A with 0–2 and 1–5 preserved a pairing and broke coverage. Removing the 32 non-feedback classes while adjusting totals was detected by the graph comparison. Complementing all marks of witness B preserved its window count and was rejected by exact comparison. Restoring the originals passed each time. An affine relabelling transported the actual successor, mate and endpoint rule. The marks survived. No offset restored the newest-bit flip on either depth-four witness.

**Secondary checks.** The parent controls reproduce the Bell diameter 0.13807118746 at the indicated CHSH value and the comparison information values. The root control's maximum squared-modulus discrepancy was 3.33 × 10⁻¹⁶. The reviewer's additional n = 254 value agrees with the stable half-angle calculation, giving 0.00673253868254 and a product of 1.71006482537. The earlier paper, selector and storage programs were outside this review. No general clearance of them is inferred.

### What Lean actually checked

[Depth.lean](Depth.lean) · [Compiler and axioms](check_lean.json) · [Checker](check_lean.py)

| Formal statements | Scope and translation |
|---|---|
| pairings, distinct, reachA, reachB, marks, addressesA, addressesB, moreRows | Two explicit involutions of Fin 16, all rotation offsets, one Boolean four-step path per ordered pair, exact three-step endpoint-set comparisons and bijections onto four bits. At least three different rows per witness. Exactly four rows is a census result. |
| gate_action, scatter_action, even_scatter, gate_sign, odd_mismatches, no_balance, hit_eq, no_dictionary | A prefix permutation followed by an interchange of the last two positions and a controlled toggle. With a full single cycle and 4k middle contexts, no bijection to the same word type can have the successor-output equality predicate in its final bit. Prefix rotation is a special case. The prose identifies that predicate with the original mark in the shift family. Re-indexing an address to place the observed bit last preserves bijectivity. |
| append_one, extend_path, partial_read, reconstruct | Arbitrary functions on a type. Coverage at h+1 and disjoint h-step rows of the two children imply the exact partial and final reconstruction equivalences. Unique path coverage implies both premises. The cardinality argument and the two-row characterization are in the text. |

The checker ran Lean 4.19.0 with Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. All 20 declarations compiled without warnings. The reported dependencies are subsets of propext, Classical.choice and Quot.sound. No native decision oracle or admitted theorem is used. The aggregate census, translation from bit windows, graph classification and physical interpretation are outside the formal proof. The code and output are inspectable. The source literature in the note supports the graph and binary cycle context. Neither source supplies our pairing census or the claims about this decoder.

## G6 · Release decision

Retain the frozen candidate. Correct the generalization about bijectivity. Preserve the narrower result for the feedback family, the two contrary witnesses, the proof of the stronger conditional distinction and the alternative row decoder together. A user who has only a binary record cannot assume the row observations for free.

The package contains the claim basis, note, checkers, proofs and results. It excludes private correspondence and leaves the previous paper and candidate files untouched. This is a research review by one assessor under the stated method. It has no third-party certification or physical validation. Reopen the mathematical result for a counterexample within its exact premises or for a changed reading rule. A physical extension would separately require a realizable way to produce and compare the records.
