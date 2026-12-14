# Z3 Record Fork: Specification

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026.

## 1. Definitions

The notation is that of G9 and G10 (`papers/source/G10/body.tex`, §Setting). A *gain digraph* D has a finite vertex set V, arcs e with initial vertex s(e), terminal vertex t(e) and gain φ(e) in a finite abelian group G, at most one arc from a vertex to a vertex, and d ≥ 2 arcs leaving each vertex. A *walk* of length j from x is a sequence of j arcs, each beginning where the last ended; its gain is the product of the arc gains. An *event* S is a set of walks of one length from one vertex. For a character ψ: G → U(1), v^ψ_S(y) = Σ over walks w of S ending at y of ψ(φ(w)). Ext S is the set of one-step continuations of the walks of S. A family of set functions μ_j is *consistent under continuation with factor c > 0* if μ_{j+1}(Ext S) = c μ_j(S) for all events. A *record register* R is a digraph; the *record-extended carrier* is the product D × R (G8 §6). Walks of S are *recorded* if distinct walks of S end at distinct vertices of D × R.

## 2. Stipulations

S1 to S9 as numbered in [FORM.md](FORM.md), in the form stated there. The hypotheses of each referenced theorem are those of the issued manuscript, cited by registry identifier; where FORM.md states a proviso (F1: derived digraph strongly connected) it is part of the hypothesis.

## 3. Statements

F1 to F9 of [FORM.md](FORM.md), each with its source. No statement is proved here. All cited statements have status PROOF_IN_MANUSCRIPT in the issued theorem registry and are not refereed.

## 4. Programs

[`z3_instances.py`](../../computation/z5/z3_instances.py) with its result file; see [FUNCTION.md](FUNCTION.md).

## 5. Status table

| Item | Status |
|---|---|
| S1–S3 | TAKEN from issued hypotheses |
| S4 (Born rule in one character) | ADDED; not derived |
| S5 (records) | ADDED; its consequence F4 follows from G8-01-07 |
| S6 (clock), S7 (space), S8 (force reading), S9 (quantization map) | ADDED |
| F1–F9 | by reference, PROOF_IN_MANUSCRIPT; F3, F4, F6, F9 and an instance of G10-01-04 computed exactly on four carriers |
| Gates P0–P12 | none passed; see [MAP.md](MAP.md) |
| Standing | open for attack, 4 December 2026 |

## 6. Limits

The candidate's carrier is finite. It has no continuum limit established (G10 equation (avg) is heuristic, without an error bound), no metric, no relativistic structure and no constants. Its stipulated answers are positions, not results ([ANSWERS.md](ANSWERS.md)).
