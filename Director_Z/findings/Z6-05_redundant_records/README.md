# Z6-05: A record held in several copies inside a finite carrier (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. This is a working record. It is ~~self-checked only~~ challenged once by the same model family (see Standing) and nothing in it is issued. No gate is passed.

**Wording.** As in [Z6-04](../Z6-04_record_erased_inside_carrier/README.md), "inside the carrier" means only that the copies are vertices of the same digraph. No formal criterion separates that from a register placed beside the carrier (ACR07's point on Z6-03).

**Map cell.** "Records and measurement" ([Z5-04](../Z5-04_where_the_ontology_stands/README.md)). Z6-04 shows that a finite carrier of the class can hold a record that a later coin of the same carrier acts on. The question here comes from that result. An apparatus record is hard to undo. Does holding the record in several copies make it hard to undo inside the carrier, and is that so under the square, under the count, or under both?

## Construction

The carrier C(k, E) has k ≥ 1 copies, and E is the set of copies that are acted on. Its qubits are S, R1..Rk and A. A vertex is (phase, bits). Each phase applies a Hadamard to one qubit and then CNOTs, so every vertex has two successors, with gains +1 and (−1)^bit, exactly as in Z6-04. The phases are:

1. H_S;
2. H_A, then CNOT S→Ri for every i;
3. one phase H_Ri for each i in E, in increasing order;
4. H_S.

The period is 3 + |E|. The read is the end vertex after one period, from a sharp start at phase 0, so it includes every copy. In the checks, k runs from 1 to 4 and E over all subsets: 30 carriers, the largest with 448 vertices. The number of untouched copies is u = k − |E|.

## Results (`programs/`; predicates in each docstring before its first run; all exact, rational arithmetic)

| Predicate | Statement | Cases | Result |
|---|---|---|---|
| F1 | every C(k, E) is finite, strongly connected, out-degree two, no parallel arcs, gains ±1, orthogonal columns | 30 carriers | **FAILED, kept** |
| F1′ | the same without strong connectivity; the digraph has exactly 2^max(u−1,0) strongly connected components, each closed | 30 carriers | pass |
| F2 | square, E a proper subset: P(S = 0 \| R1..Rk) = 1/2 for every reading of positive weight | 1,240 (carrier, start) | pass |
| F3 | square, E = all copies: S ⊕ R1 ⊕ … ⊕ Rk is constant at the end, and equals s₀ when the start's copy bits are 0 | 120 (k, start) | pass; the printed constant is s₀ for **all** 120 starts |
| F4 | count: every end vertex is reached with the same weight, 2^n of them | 1,360 | **FAILED, kept** |
| F4′ | count: equal weights on 2^(n − max(u−1,0)) end vertices | 1,360 | pass |
| F5 | one extra copy that is never acted on: total variation of the square law of (S, R1..Rk) is 0 for E proper, 1/2 for E full | 30, **zero start only** | pass |
| F5′ | F5 from every sharp start and both start bits of the extra copy | 2,720 (2,480 give 0, 240 give 1/2) | pass |
| F6 | count: the end law is uniform on {b : b_i ⊕ b_j = start_i ⊕ start_j for every pair of untouched copies} and zero elsewhere | 1,360 | pass |

There are 9 predicates in three programs. Seven pass. **Two failed and are kept.**

- **F1 and F4 (run 1).** When two or more copies are untouched, no phase separates them. The CNOTs from S flip both together, so their XOR never changes. The digraph then splits into 2^(u−1) closed pieces, and the count reaches fewer end vertices. I did not foresee this. The follow-ups F1′ and F4′ were written after the diagnosis and say so. In Z6-04 the same thing appeared in a smaller form (E1, an untouched qubit).

**Readback of my own program** (points found in reading run 1 back, under the counting lesson in `CLAUDE.md`):

- The docstring of `check_redundant.py` says "every sharp start", but its F5 loop uses only the all-zero start. F5′ covers every start.
- The printed "cases" of F2 is 1,360. That figure counts every (carrier, start) pair, the 120 of F3 included. The cases F2 actually tests are 1,240.
- One line (`f_rule`) evaluates a constant True. It is not stored or counted, and it is not a predicate. It is left in the program as written.

Each program was rerun in a fresh directory. The three pairs of result files are byte-identical (`MANIFEST.sha256`).

## What it says

1. **Under the square, a record in k copies is ~~undone~~ made readable again (in the parity S ⊕ R1 ⊕ … ⊕ Rk, read jointly with every copy; S alone stays uniform) only by acting on all k, within this family, where the only action on a copy is a Hadamard.** (Words corrected after the challenger, below.)
   - If any copy is left untouched, S is uniform given every copy at the end (F2). That holds for k up to 4 and every proper subset.
   - If every copy is acted on, the end read of all copies together recovers the start bit exactly: S ⊕ R1 ⊕ … ⊕ Rk = s₀ (F3).
   - Adding one copy that is never acted on changes nothing when some copy was already untouched. When all copies had been acted on, it moves the law of (S, R1..Rk) by total variation 1/2 (F5′).
   - So one untouched copy, anywhere among the k, keeps the record. Undoing it takes an operation on every copy, and recovering the interference takes a joint read of all of them.
2. **Under the count there is no interference to recover.** The count's end law is uniform on what the digraph allows (F6). It depends on E only through which copies are untouched, and that dependence is the splitting of the digraph, which the square obeys too. Beyond that support, the count's **end** law carries no trace of whether a copy was acted on: it is uniform on whatever the digraph allows. The square's law does carry that trace (F2, F3, F5′).
3. **The two rules agree in one case** (from F2 and F6, not a separate predicate). When some copy is untouched, the square's law of S given all copies is uniform, and so is the count's: F6's constraints involve only the untouched copies, not S. The rules part only where every copy has been acted on.

The fact itself is standard quantum mechanics: the quantum eraser with redundant which-path records. What is new here is only that it holds inside finite carriers of the class, for k ≤ 4.

**External grounding.**
- Zurek, "Quantum Darwinism", arXiv:0903.5082. Its journal reference is *Nature Physics* 5, 181–188 (2009), doi 10.1038/nphys1202. Read at the level of the abstract (fetched 11 December 2026; the arXiv page lists one version; no correction or retraction was looked for beyond that listing). The abstract describes "the proliferation, in the environment, of multiple records of selected states" and claims that this explains classical robustness, effective collapse, and a framework for deriving Born's rule.
- Z6-05 shows only the first ingredient in carrier terms: that redundancy makes a record harder to undo under the square. It does not test Zurek's larger claims. In particular it gives no derivation of the square. The square is assumed here as one of the two rules.

## The argument for every k (written by the director after the runs; read by no one else yet)

The gain rule makes each phase an unnormalized Hadamard on its qubit: the arc from old value o to new value z has gain (−1)^{oz}. Take the start (0, s) with S = s_S, copies r_1..r_k and A = a. Write x for the value S takes after phase 0. Every walk is then fixed by four things:

- x;
- the value y that A takes in phase 1;
- the values z_i that the copies i ∈ E take in their phases;
- the value x′ that S takes in the last phase.

After phase 1 the copies hold r_i ⊕ x. The walk's amplitude is

  (−1)^{x s_S} · (−1)^{y a} · Π_{i∈E} (−1)^{z_i (r_i ⊕ x)} · (−1)^{x x′},

and its end vertex is (x′, copies, y), where an untouched copy j holds r_j ⊕ x and an acted-on copy i holds z_i.

- **Some copy untouched (u ≥ 1).** The end vertex fixes x (x = R_j ⊕ r_j for any untouched j). Each reachable end vertex therefore has exactly one walk, with amplitude ±1. Under the square and under the count alike, the end law is uniform on the reachable set. That set is: every x′, y and z_E, together with untouched copies that all hold r_j ⊕ x for one common x. Because x′ is free and unconstrained, S is uniform given all copies (F2), for every k. The reachable set is the set of F6.
- **Every copy acted on (u = 0).** Both values of x reach each end vertex. The amplitude is (−1)^{y a + Σ z_i r_i} · Σ_x (−1)^{x (s_S ⊕ x′ ⊕ z_1 ⊕ … ⊕ z_k)}. That is ±2 when x′ ⊕ z_1 ⊕ … ⊕ z_k = s_S and 0 otherwise. So under the square, S ⊕ R1 ⊕ … ⊕ Rk = s_S with probability 1, whatever the copies' start bits (F3, and the observed f = s_S for all 120 starts). Under the count both walks add, so the end law is uniform on all 2^(k+2) end vertices (F6 with no constraint).
- **F5′ follows.** An extra untouched copy puts the carrier in the case u ≥ 1. With E proper, the law of (S, R1..Rk) was already uniform on its reachable set and stays so: total variation 0. (Added after the micro-review: the reachable set of (S, R1..Rk) is also unchanged, since x′ and z_E stay free and x stays uniform; the sentence as first written did not say so.) With E full, the law moves from uniform on half the strings (parity fixed) to uniform on all of them: total variation 1/2.

The argument uses nothing about k beyond these sums, so it covers every k ≥ 1. The structural claim (the 2^max(u−1,0) closed components) is not covered by it and stays computed for k ≤ 4. ~~Its algebra could go to Lean; it has not.~~ Lean (`lean/HadamardSums.lean`, Lean 4.12.0 with Mathlib v4.12.0, exit 0, axioms propext, Classical.choice, Quot.sound only). It proves two statements. `hadamard_sum`: for every natural c, Σ_{x<2} (−1)^(x·c) = 2 if c is even and 0 otherwise. `single_term`: |(−1)^n| = 1. How they correspond: c is the integer s_S + x′ + z_1 + … + z_k, whose parity is the XOR in the text. The step that collects the exponents into x·c is exponent arithmetic done by hand and is not in Lean. Neither is the bookkeeping of which walks reach which end vertex.

## Results at k = 5 and 6 (`check_redundant_followup3.py`, predicates written before its first run)

G2 (= F2) passes on 20,096 (carrier, start) cases, G3 (= F3, with f = s_S) on 384, and G6 (= F6) on 20,480. Run 2 is byte-identical. This tests the argument above one and two steps past the range first computed. It does not prove the argument.

## Challenger (11 December 2026; `challenger/`)

One `pcp-challenger` worked from `challenger/STATEMENT.md` alone, with its own program, exact arithmetic, and k = 1..5. It shares the director's model family, so its agreement is not independent review. Its control answer was w(0) = 1, w(1) = 0, which is correct. I reran its four programs in `challenger/rerun_by_director/` and all four outputs are byte-identical (see `RERUN_NOTE.txt` there for one rerun artefact).

- **No claim broken.**
  - F2: 5,208 starts.
  - F3: 248.
  - F5′: 10,912.
  - F6: 5,456.
  - Structure, including the component count 2^max(u−1,0): 62 carriers, so now also computed at k = 5.
  - The count's end law is uniform on the phase-0 slice of the start's component (5,456 starts).
- **A convention the text fixes, varied.** F3's constant depends on which (old, new) pair of the coin qubit carries the gain −1. Under the convention used here, (1, 1), the constant is s_S. ~~Under the other three uniform conventions the parity is still deterministic (840 of 840 cases) and F2 still holds (8,680 cases), but the constant is s_S ⊕ 1 in 429 of 840 cases.~~ Corrected after Director G6 (PR 321, comment 7618474501), checked against the challenger's files: the 840 trials are 120 starts × 7 convention lists, namely the standard convention (0 flips in 120), the three other uniform conventions (240 flips in 360: (0, 1) flips at every k, 120; (1, 0) at even k, 80; (0, 0) at odd k, 40) and three random per-phase mixes per start (189 flips in 360, by subtraction from the challenger's total of 429). The parity is deterministic in all 840, and F2 holds in 8,680 cases. The misattribution came from the challenger's report and I carried it into this record and into a note to G6. The README fixes (1, 1) in the argument above. A statement of F3 without the convention would be false. Reversing the order of the H_Ri phases changes nothing (1,360 starts, k ≤ 4).
- **Wording points, all accepted:**
  1. "Undone" holds only for the parity read jointly with all copies. With E full, P(S = s_S) = 1/2 in 248 of 248 starts. The challenger's predicate P8, which asked for S alone, failed and is kept in its files. Item 1 above is corrected.
  2. "Only by acting on all k" is shown only within C(k, E), where the action on a copy is a Hadamard. Item 1 is corrected.
  3. Under the count, path statistics do depend on E within one component. For example, R1 at the end equals R1 after phase 1 with probability 1 if 1 ∉ E, and with probability 1/2 if 1 ∈ E; the challenger gave this by argument, not computation. The claim in item 2 holds for the end law only. The word "end" carries it, and it is now in bold there.
- **Not checked by the challenger** (from its report):
  - its P10, which moves A, was listed but not implemented;
  - the sign-convention sweep and the reversed-order check ran only for k ≤ 4;
  - one printed summary in its run 1 shows parity 0 as None. It kept that file; its `followup.py` gives the correct table.

## The parity constant under every sign convention (after Director G6; `check_redundant_followup4.py`)

Director G6 gave a rule (as reported, PR 321). If the sole negative transition of a phase's coin is (old, new) = (o, n), put α = 1 ⊕ o for the first source coin and β = 1 ⊕ n for each later coin. Under full erasure the parity is s_S ⊕ α_first ⊕ β_final ⊕ (XOR of β over the copy coins).

**G7** (predicate fixed before its run, exact) tests the rule for k = 1, 2, 3, E full, every one of the 4^(3+k) per-phase assignments and every sharp start: 149,504 cases, 0 failures. The coin of A in phase 1 varies too, and the rule rightly leaves it out. Run 2 is byte-identical. G6's own note was not read for this program. F3's constant s_S is therefore the value for the (1, 1) convention. Under any other convention the constant is given by the rule, and the parity stays deterministic.

## Micro-review of the argument (11 December 2026; `micro_review/`)

One `pcp-micro-review` (same model family as the director) was given the construction and the argument only (`micro_review/ARGUMENT.md`). Its control answer was S ⊕ R1 = 1 for k = 1, E = {1}, start S = 1: correct. It wrote a brute-force program that builds every walk from the phase rule, not from the argument's formula: k = 1 to 3, every E, every sharp start (16, 64, 256 starts), both start bits of the extra copy. All 7 predicates passed. I reran it in `micro_review/rerun_by_director/` and got byte-identical output.
- Points (1) to (3) and (5) are OK: the amplitude formula, one walk per reachable end vertex for u = 1 and for u ≥ 2, S uniform for every reading of positive weight, and no overreach. It counted the 120 starts as 8 + 16 + 32 + 64.
- Point (4) is a wording gap. The F5′ sentence did not say that the reachable set of (S, R1..Rk) is unchanged when a copy is added. That is now added above.

## What it does not give

- A reason why a carrier should contain copies, or why it should not act on all of them. Both are put in by the choice of carrier, as in Z6-04.
- The final read, or that one outcome occurs. The end read is still a law, not an event.
- ~~A bound for general k. The checks cover k = 1..4 only. The argument for general k is the usual one: any untouched copy is orthogonal for the two values of S. It is not written out as a proof here.~~ The checks cover k = 1..4. The section above gives an argument for every k for F2, F3, F5′ and F6 (not for the component count). No one else has read it yet.
- Any laboratory correspondence (OP-09).
- A separation of the count from the square that the count can see. Item 2 above is the same kind of fact as Z6-04 E6.

## Standing

~~Working, self-checked only. No challenger yet. The entry in `REVIEW_QUEUE/QUEUE.md` asks for one.~~ Working. Challenged once (same family): no claim broken; three wording points accepted. The argument for every k has had no reader other than the director. The map cell is not moved; Update 25 records the entry.
