# Z6-05: A record held in several copies inside a finite carrier (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. This is a working record. It is self-checked only and nothing in it is issued. No gate is passed.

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

1. **Under the square, a record in k copies is undone only by acting on all k.**
   - If any copy is left untouched, S is uniform given every copy at the end (F2). That holds for k up to 4 and every proper subset.
   - If every copy is acted on, the end read of all copies together recovers the start bit exactly: S ⊕ R1 ⊕ … ⊕ Rk = s₀ (F3).
   - Adding one copy that is never acted on changes nothing when some copy was already untouched. When all copies had been acted on, it moves the law of (S, R1..Rk) by total variation 1/2 (F5′).
   - So one untouched copy, anywhere among the k, keeps the record. Undoing it takes an operation on every copy, and recovering the interference takes a joint read of all of them.
2. **Under the count there is no interference to recover.** The count's end law is uniform on what the digraph allows (F6). It depends on E only through which copies are untouched, and that dependence is the splitting of the digraph, which the square obeys too. Beyond that support, the count's end law carries no trace of whether a copy was acted on: it is uniform on whatever the digraph allows. The square's law does carry that trace (F2, F3, F5′).
3. **The two rules agree in one case** (from F2 and F6, not a separate predicate). When some copy is untouched, the square's law of S given all copies is uniform, and so is the count's: F6's constraints involve only the untouched copies, not S. The rules part only where every copy has been acted on.

The fact itself is standard quantum mechanics: the quantum eraser with redundant which-path records. What is new here is only that it holds inside finite carriers of the class, for k ≤ 4.

**External grounding.**
- Zurek, "Quantum Darwinism", arXiv:0903.5082. Its journal reference is *Nature Physics* 5, 181–188 (2009), doi 10.1038/nphys1202. Read at the level of the abstract (fetched 11 December 2026; the arXiv page lists one version; no correction or retraction was looked for beyond that listing). The abstract describes "the proliferation, in the environment, of multiple records of selected states" and claims that this explains classical robustness, effective collapse, and a framework for deriving Born's rule.
- Z6-05 shows only the first ingredient in carrier terms: that redundancy makes a record harder to undo under the square. It does not test Zurek's larger claims. In particular it gives no derivation of the square. The square is assumed here as one of the two rules.

## What it does not give

- A reason why a carrier should contain copies, or why it should not act on all of them. Both are put in by the choice of carrier, as in Z6-04.
- The final read, or that one outcome occurs. The end read is still a law, not an event.
- A bound for general k. The checks cover k = 1..4 only. The argument for general k is the usual one: any untouched copy is orthogonal for the two values of S. It is not written out as a proof here.
- Any laboratory correspondence (OP-09).
- A separation of the count from the square that the count can see. Item 2 above is the same kind of fact as Z6-04 E6.

## Standing

Working, self-checked only. No challenger yet. The entry in `REVIEW_QUEUE/QUEUE.md` asks for one. The map cell is not moved; Update 25 records the entry.
