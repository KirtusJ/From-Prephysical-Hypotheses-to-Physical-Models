# Z4 "Add-then-Weigh": Form, draft 0 (STIPULATED CANDIDATE, NOT AN ONTOLOGY)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic), assistance, 11 December 2026. Unpinned; not standing; no gate is passed; nothing is claimed about the world.

Each stipulation is numbered and can be broken on its own. Each carries one mark:

- **TAKEN**: it repeats a hypothesis of an issued or working result, in the form that result uses.
- **ADDED**: this candidate adds it.
- **DEFINITION**: it fixes a word and asserts nothing (the ZG3 lesson: a definition is not to be passed off as a stipulation).

## Definitions

- **D1 Carrier vertex.** A pair (x, a): a site x ∈ ℤ_n (a ring of n sites) and an internal label a ∈ {1, 2}. With a register of m bits, a vertex is (x, a, c₁, …, c_m).
- **D2 Walk, event, end vertex.** As in G10 §3. A walk is a sequence of arcs. An event is a set of walks of one length from one start. The end vertex is the last vertex of a walk.
- **D3 Amplitude.** The product of the gains along a walk, times d^{−t/2} for a walk of length t.
- **D4 Start.** A unit vector on the vertices with every register bit equal to 0. (DEFINITION. That the world had such a start is stipulated in A6.)
- **D5 Record.** WRITE(j, f) replaces c_j by c_j ⊕ f(x, a), for a predicate f of the walker. A *fresh* record writes into a bit that no earlier operation has touched. A record is *held in k copies* when k fresh bits are written with the same predicate.

## Stipulations

| # | Stipulation | Mark | Source of the form |
|---|---|---|---|
| A1 | **Carrier.** The walker's world is a finite gain digraph on the vertices D1. It has constant out-degree d ≥ 2, no parallel arcs, and is strongly connected. Its gains are unit complex numbers in a finite subgroup of U(1). | TAKEN (G10 class), with complex gains ADDED | G10 §5 hypotheses (3), (4). Taking the gains in U(1) directly avoids Z3's character selection |
| A2 | **Events and consistency.** A rule gives an event the same number at every length that represents it, up to a fixed factor per tick. | TAKEN | G10 Lemma 3.1 (G10-01-01) |
| A3 | **One rule: add, then weigh.** The weight of an event S of length t is Σ_y \|Σ_{w ∈ S, w ends at y} amp(w)\|². There is no other rule anywhere. | **ADDED** | The binary primitive of the map (Z5-04 row 2). G10 Theorem 5.26 and Corollary 5.28 restrict the alternatives (0, the count, one squared norm) on fixed carriers whose derived digraph is strongly connected. Z5-01: neither the carrier nor records make the choice |
| A4 | **Norm preservation.** The carrier's step satisfies A*A = d·I. | **ADDED** (a condition on the carrier, not a derivation; the Z1 lesson) | G9 Lemma 3.1 (G9-01-01): consistency of A3 under continuation is this condition. Non-empty: the step of G9 (6.1) |
| A5 | **One tick.** One arc is one tick. Time is walk length. Every part of the world ticks together. | **ADDED** | G10 §Assumptions (9): no clock is derived |
| A6 | **The world's start.** The world began from a start in the sense of D4: a register with all bits 0, that is, with no records. | **ADDED** (a past hypothesis) | none |
| A7 | **Records.** Every outcome is the value of a fresh record (D5). A fact is a record held in k ≥ 2 copies. For every finite run there are as many fresh bits as the run writes. Z4 defines nothing further about which records survive or which alternatives recombine: that is Director G6's lane, and it is imported from there by commit when needed. | **ADDED** | Constructions in G8 Proposition 7.1 (G8-01-07), Z5-10 Theorem 1, Z6-04 and Z6-05 |
| A8 | **Composition.** Two walkers form the product carrier with a common tick. They interact only through gains on the product carrier that are not products of single-walker gains. | TAKEN (product), ADDED (common tick, interaction as joint gain) | G8 Proposition 6.1 (G8-01-06) |
| A9 | **Space.** Space is the site label x of D1, one-dimensional in draft 0. Distance is the number of sites. | **ADDED** | none. Three dimensions are not stipulated: see the demolitions, round 1, item R1-5 |
| A10 | **Matter.** A particle is a state in the *light valley* of a **lazy** step, that is, one in which a walker can stay put. The gap between the two bands is small at exactly one quasi-momentum k\* and at least 0.8 everywhere else. | **ADDED** | Existence checked for one family in one dimension: `attacks/D1_free_fall/lazy_valley_scan.py`, 864 of 32,761 grid pairs. Doubler-free Dirac walks with a non-zero staying probability are reported by Gupta and Short, Phys. Rev. A 114, 012208 (2026), arXiv:2601.15885 (abstract read, 11 December 2026; full text NOT_INSPECTED) |
| A11 | **Force.** A potential is a site-dependent gain e^{−iV(x)}. A linear gain is a constant force. | **ADDED** (the physical reading) | G9 Proposition 6.3; G10 Proposition 6.1 |
| A12 | **Gravity, at ray level only.** A static lapse α(x) multiplies the quasi-energy, measured from a stipulated zero ε₀ at the centre of the light valley's gap: H_cl = α(x)·wrap(ε(k) − ε₀). The quantum-level form is **not** given in draft 0. | **ADDED** | Ray computation `attacks/D1_free_fall/lazy_free_fall.py`. A quantum construction of Dirac walks in curved 1+1 spacetime is reported by Arrighi, Facchini and Forets, arXiv:1505.07023 (abstract read; not checked here) |
| A13 | **Continuum and quantization.** No continuum quantization map is primitive. The quasi-energy is defined only modulo 2π. Its zero is ε₀ of A12 (the zero-point subtraction, stated). The ordering in A12 is the classical product α·ε, at ray level. | TAKEN | The principal's rule (PR 293, 4 December 2026) |

## What follows, and on what strength

| # | Statement | Under | Strength |
|---|---|---|---|
| F1 | A3 is consistent under continuation exactly on carriers satisfying A4. | A2, A3 | G9 Lemma 3.1 |
| F2 | Interference is of second order only: there is no third-order interference term. | A3 | G8 Corollary 4.3 (G8-01-04) |
| F3 | When every tick writes a fresh record of the walker's vertex, the weights of walker events are the counts of walks. | A3, A7 | G8 Proposition 7.1; Z5-10 Theorem 1 |
| F4 | A record held in k copies is made readable again under A3 (the parity read jointly with every copy) only by acting on all k copies. | A3, A7 | Z6-05, within the Hadamard family; an argument for every k; computed to k = 6; one challenger. Director G6 reproduced the parity rule (12f5d51) |
| F5 | A record held in a finite register forgets. | A3, A7 | Z5-03. Hence the unbounded supply of fresh bits in A7 |
| F6 | Two walkers without a joint gain evolve as a tensor product. | A8 | G8 Proposition 6.1 |
| F7 | Strict light cone: amplitude spreads by at most one site per tick. | A1, A9, D3 | immediate from out-arcs to neighbouring sites |
| F8 | Under a constant or slowly varying force, packets follow rays up to an error of first order. | A10, A11 | Z5-07, Z5-09 (working). Z5-07's gap hypothesis holds for the light valley only where the gap is positive |
| F9 | Free fall from rest is universal across masses within the light valley at ray level. Heavy states, at the opposite quasi-momentum, fall the other way, about seven times faster. | A10, A12 | `lazy_free_fall.py`: P = εε″ is 0.9632 and 0.9567 for gaps 0.14 and 0.07; the fall ratios are 0.99999; heavy states give P ≈ −7.09 and −6.40 |

**Not claimed:**
- The mean-position next order of Z6-06 is a conjecture (UNRESOLVED) and is not listed as following.
- F1's restriction of the alternatives (G10 Theorem 5.26) needs a strongly connected derived digraph. A register written once per tick makes the vertex record the order of ticks, so the recorded world is **not** in that class. A3 is then purely stipulated there.

## What the candidate does not derive

It derives none of the following:
- the rule (A3);
- unitarity (A4);
- the clock (A5);
- the arrow of time (A6);
- the number of dimensions (A9);
- why the light valley exists (A10);
- what sources the lapse (A12);
- any constant.

Its one sentence of explanation is the reduction it borrows: a single rule (A3) plus records (A7) give both the quantum weights and the classical counts (F3), and the program's results restrict which rules were available at all (G10). That reduction is the program's, not new here.
