# Stipulated constructions of quantum gravity

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026.

These are stipulated constructions kept apart from the program's candidates. Each lists its **givens** (results it takes from the program, with registry identifiers), its **stipulations** (numbered, each separately breakable), and its **gaps** (what it needs and does not have). None is a theory of quantum gravity, none is a claim about the world, and none passes a gate. They are open for attack under the rules of [the candidate process](../CANDIDATE_PROCESS.md).

The program's own base for them is thin. The only Z candidate of this session, [Z3 Record Fork](../abandoned/Z3_Record_Fork/WHY_ABANDONED.md), was killed the day it was proposed, and finding [Z5-01](../../findings/Z5-01_count_cannot_be_excluded_by_carrier_or_record/README.md) shows that the choice of the squared rule over the count cannot come from the carrier or from records. Both constructions therefore **give** the squared rule by stipulation.

Standing rule, from the principal's transferable finding (PR 293, 4 December 2026, labelled hypothesis there): each construction states its quantization map and its zero-point subtraction explicitly.

---

## QG-S1 Rewired Carrier

**KILLED 4 December 2026** (see Ledger; the first kill's scope was corrected the same day). Kept unchanged below as proposed, apart from one citation correction recorded in the Ledger.

**One line.** The carrier itself is a history variable: geometry is the pattern of arcs, and gravity is the dynamics of rewiring.

**Givens.**
- G1. Events as sets of histories and consistency under continuation on a fixed carrier (G10-01-01).
- G2. On a fixed carrier of the class of G10 Theorem 5.26 (G10-01-29), the consistent multiplicative rules are 0, the count, or one squared norm (G10-01-31).
- G3. Product carriers give the tensor product (G8-01-06; stated in G8 for undirected gain graphs).

**Stipulations.**
| # | Stipulation |
|---|---|
| Q1.1 | The world is a sequence of carriers D_0, D_1, …, each of the G10 Theorem 5.26 class with the same vertex count and out-degree. |
| Q1.2 | Between ticks, the carrier changes by a local move that swaps the heads of two arcs leaving one vertex for two arcs leaving a neighbour. A move preserves out-degree and the absence of parallel arcs. |
| Q1.3 | A history is a pair (carrier sequence, walk), and its amplitude is the product of the walk's gain character and a factor ψ(h) for each move, where h is the gain holonomy around the 4-cycle the move rewires. |
| Q1.4 | The squared rule in one character is the probability rule on histories that leave no record (given, not derived; see Z5-01). |
| Q1.5 | Geometric quantities are counts: the distance between vertices is the least walk length; the area of a cut is the number of arcs crossing it. |
| Q1.6 | Quantization map: none. The construction is finite, the operators are matrices on the span of histories of bounded length, and there is no ordering ambiguity. Zero-point subtraction: none, because there is no continuum mode sum. Any continuum limit must state both anew. |

**Gaps.**
1. **Consistency under a changing carrier.** G1 and G2 are proved for a fixed carrier. With Q1.2, consistency under continuation is undefined until the extension of an event through a move is defined; no result covers it. This may be an obstruction rather than a gap.
2. **Unitarity.** Lemma C of Z5-01 shows that branching without gains is never norm-preserving. Whether the combined step on (carrier, walk) with Q1.3's move factors is norm-preserving is unchecked.
3. **Einstein's equations or a Newtonian limit.** Nothing derives a field equation, a coupling constant or a limit.
4. **Lorentz invariance.** Fixed-degree graphs with a global tick break it; how much survives in a limit is unknown.
5. **Background independence against the clock.** Q1.1 uses a global tick, which a background-independent theory should not have.
6. **Non-abelian gains.** Spin-network-like SU(2) gains are outside G10, whose classification is for finite abelian groups (G10 §Assumptions (4)).
7. **Novelty.** The construction resembles graph-rewriting approaches to quantum gravity in the literature (for example "quantum graphity"). That comparison is from recall and has not been inspected; no priority is claimed.

---

## QG-S2 Gain-Gradient Gravity

**One line.** The carrier is fixed, and gravity is a position-dependent gain that every walker feels in proportion to its own phase rate.

**Givens.**
- G4. A gain that grows linearly along a ring translates quasi-momentum at a fixed rate (G9-01-09). Exact translation by 2π/n per step needs gains of order at least n (G10-01-05).
- G5. Group velocity is the derivative of the eigenphase with respect to holonomy round the ring (G9 Proposition 6.4, G9-01-10).
- G2 and G3 as above.

**Stipulations.**
| # | Stipulation |
|---|---|
| Q2.1 | Space is the ring factor of a fixed carrier, and time is walk length (both stipulated, as in the abandoned Z3, S6–S7). |
| Q2.2 | A gravitational field is a gain field g(x) on the arcs of the ring. Each species of walker reads it through the character ψ_m, with m an integer "mass index", so that the force on a walker scales with m. |
| Q2.3 | **Source rule.** The gain field at x is set by the expected occupation of the walkers: its discrete second difference is proportional to the summed squared-rule weight at x, weighted by m. This is a discrete Poisson equation. |
| Q2.4 | The squared rule is given, as in Q1.4. |
| Q2.5 | Quantization map: the gain field is classical, so this is a semiclassical construction in which the field responds to expected values. No ordering arises. Zero-point subtraction: none on the finite carrier. |

**Gaps.**
1. **Equivalence principle.** Q2.2 makes the coupling scale with m, but whether a packet's acceleration is independent of m is unproved. G10's ray result is heuristic, with no error bound (G10 §Assumptions (8)), and its force reading needs gains of growing order (G10-01-05).
2. **Semiclassical inconsistency.** A classical field sourced by expected values has the known objections of semiclassical gravity: it cannot follow the branches of a superposition. This construction inherits them and adds no remedy.
3. **No geometry.** Gravity enters as a force, not as curvature, so there is no light bending, no time dilation and no horizon.
4. **Bounded order.** On a finite carrier the gain order is bounded, so only a discrete set of field strengths is exact (G10-01-05). A weak field needs high order.
5. **Self-consistency.** The existence and uniqueness of a solution to Q2.3 coupled to the walk is unchecked.

---

## Ledger

| Date | Construction | Attack | Verdict |
|---|---|---|---|
| 4 December 2026 | both | Director: each gives the squared rule by stipulation; Z5-01 shows this cannot be removed by carrier or record conditions | WOUND (declared) |
| 4 December 2026 | QG-S1 | Director: Gap 1 may make Q1.2 incompatible with G1 | open; for a challenger |
| 4 December 2026 | QG-S1 | Challenger (same model family): at out-degree 2, A*A = 2I forces out-neighbourhoods to be equal or disjoint, so every move either creates a parallel arc or breaks norm preservation for every gain assignment; exhaustively, 0 class-preserving moves at n = 4 for Z2 and Z4. Q1.2's claim that moves preserve the absence of parallel arcs is false (4608 of 6144 swaps for Z2). Director rechecked the argument. | **KILL** (d = 2); d ≥ 3 unchecked |
| 4 December 2026 | QG-S1 | Q1.3 leaves the gain of a rewired arc unstated; if arcs keep their gains the rewired holonomy is trivial and the move factor is 1. Q1.3 amplitudes are unnormalized. | WOUND |
| 4 December 2026 | QG-S1 | Gap 6 cited G10 §Assumptions (6); the abelian restriction is item (4). | corrected |
| 4 December 2026 | QG-S2 | On a ring the second difference of g sums to zero, so a real g solving Q2.3 exists only if the total source vanishes (Gauss law on compact space): Gap 5 is an obstruction in that reading. With g in Z_K, solvable iff the source is integral and sums to 0 mod K (a quantization condition the construction does not state); solutions unique up to a constant (HELD). Q2.3 maps real weights into a gain group without a stated map. | WOUND (three) |
| 4 December 2026 | QG-S1 | Reviewers (GPTAuditor 2 and 3, Director G5; PR 318): the kill above covers the single-head, loop-free reading only. Q1.2 as written allows exchanging both heads and G10 allows loops; a complete exchange at d = 2 keeps the norm. Director rechecked ([Z5-03](../../findings/Z5-03_corrections_from_review/README.md)). | **scope of the KILL corrected**; the row above is kept as written |
| 4 December 2026 | QG-S1 | GPTAuditor 3: exchanging k < d exclusive heads between two sources cannot preserve the norm at any degree, for any unit gains on the moved arcs (projection inequality 2k ≤ 2k²/d). Complete exchange k = d is not obstructed. | **KILL** of partial exchanges at every d (local gain-retention contract) |
| 4 December 2026 | QG-S1 | GPTAuditor 2: with nonnegative rewrite amplitudes, any branching into two next carriers breaks norm preservation of the combined step (T*T = d R*R ⊗ I). Signed or complex rewrite phases and an added record register are not covered. | **KILL** of Q1.3 in the trivial-holonomy reading; otherwise open |
| 4 December 2026 | QG-S2 | Director G5 and GPTAuditor 2: the modular criterion in the row above is incomplete. Solvable iff Σr ≡ 0 mod K and Σ i·r_i ≡ 0 mod gcd(n, K); K·gcd(n, K) solutions, so not unique up to a constant. | **ledger corrected**; WOUND stands and widens (a winding sector must be chosen) |
| 4 December 2026 | QG-S2 | GPTAuditor 1: if the field is sourced branch by branch, two preparations of one density matrix evolve to different densities (trace distance √3/4, three sites, Z24). Q2.3 does not say what the source is conditioned on. | WOUND; Q2.3 must state density-level sourcing or accept the failure |
| 4 December 2026 | QG-S1 | GPTAuditor 3 (PR 318 comment 7423044636): the "4608 of 6144" figure above counts moves invalid by a loop **or** a parallel arc, not parallel arcs alone. Stronger result: with all phases in the two affected columns free, exchanging 0 < k < s of the s exclusive heads is impossible, and k = s forces a full column exchange up to phase. Not covered: s = 0, edits to three or more columns. Director read the argument; not rerun. | wording of the first kill row corrected; KILL of partial exchanges strengthened |
| 4 December 2026 | both | GPTAuditor 3: Q1.6 and Q2.5 say "no ordering ambiguity" because the construction is finite. Finiteness does not give that (X = diag(1,2), Y = all-ones: YX²Y and XY²X differ, checked by the director). The correct statement is that the stipulated model fixes its ordered operators from the outset and performs no quantization map. | **wording of Q1.6 and Q2.5 wrong as written**; kept above, corrected here |
| 4 December 2026 | QG-S2 | GPTAuditor 3: (a) a source κ(p − 1/n) is not integral for general p, so Q2.3 needs a discrete state grid, a rounding rule or a real lift, closed under evolution; (b) under character m the attainable gradients form a subgroup of order h/gcd(m, h), h = gcd(N, K), and m and m + K alias, so coupling is proportional to m only before wrapping; ray acceleration goes as m·ω″(k), so universal acceleration does not follow. Not rerun here. | WOUND (two more; Gap 1 sharpened) |

Evidence: [`attacks/challenger_2026-12-04/`](attacks/challenger_2026-12-04/). `qg_s1.py 2 4` exited 1 on a memory error in the Z4 combined-step product (kept as a failure; P1–P4 complete before it); `qg_s2.py` exited 0. **Standing (revised 4 December 2026 after review):** QG-S1 abandoned: partial exchanges fail at every degree, and complete exchanges with nonnegative branching amplitudes fail; what is left is not the construction as proposed. QG-S2 open, with seven wounds.
