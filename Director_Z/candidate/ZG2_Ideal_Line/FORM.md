# ZG2 "Ideal Line": Form (DRAFT 3, 5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance. Simulation by Director G5 (OpenAI Codex).

**Physical applicability: UNRESOLVED.** Nothing here is claimed about the world.

Draft 1 (`f2cb95ad`) was the text of the pinned round (ledger rows 1, 2, 4): three readers, no kill, wounds on wording. Draft 2 (`3e0b5b23`) took those wounds and **misstated B4's start map** (it paired the map Gσ_z with the operator F S C; the source record pairs it with the phase-first operator), found by the challenger of the summary files and confirmed by the director (ledger row 9); its T4 was wounded four times (rows 5, 8, 9). This draft corrects B4, restates T4 and adds B11. **Rule fixed now for this draft:** it is the last rewording. If a given, stipulation or consequence of draft 3 is shown false as worded, ZG2 is abandoned. How to read the tables: a **given** is a statement taken from the record named, with the standing shown in its last column; only those marked "proved" are proved, the others are working results or published reports. A **stipulation** is assumed and can be broken alone. A **consequence** follows from what is named beside it and is no stronger than the weakest given it uses. Review so far is by language models of two developers; no person other than the principal has read it.

## 1. Definitions

- **Carrier.** Vertices (x, a): x an integer (site), a = +1 or −1 (rail). Arcs (x, a) → (x + b, b), b = ±1.
- **Gain** of that arc: h(b, a)·e^{−iV(x)}, h = +1 except h(−1, −1) = −1, V a real function on the integers (the potential). Constant force: V(x) = θx. Slowly varying force: V(x) = v(εx), v′ bounded and Lipschitz, ε > 0 small.
- **Tick.** W = S H M on ℓ²(Z; C²): M multiplies by e^{−iV(x)}; H is the real Hadamard matrix on the rail; S moves rail +1 one site right and rail −1 one site left. So within a tick the order is: phase, coin, shift.
- **State.** A unit vector ψ, or a positive trace-one operator ρ, on ℓ²(Z; C²). Its position distribution is q_x = ρ((x,+),(x,+)) + ρ((x,−),(x,−)); its real rail coherence is r_x = 2Re ρ((x,+),(x,−)).
- **Square.** The weight of vertex v after t ticks is (W^tρW^{*t})(v, v). From a start vertex v₀ this is 2^{−t}|A_t(v)|² with A_t(v) the sum of the gains of the histories from v₀ to v.
- **Count.** From a start vertex, c_t(v) = 2^{−t}N_t(v), N_t the number of histories. From a state, the count is defined on the diagonal of ρ only: the mixture of the counts from each vertex with the weights ρ(v, v).
- **Position weight** at x: the sum of the weights of (x, +1) and (x, −1). The rails are never added before squaring.
- **Vertex read after a tick:** ρ ↦ diag ρ in the vertex basis. **Site read:** ρ ↦ Σ_x P_xρP_x, P_x the projection on the two rails at x.
- **Product law** (for T6): for two walkers the carrier is the product of two copies, the tick is W ⊗ W, and the square is taken on pairs of end vertices; for the count, histories are pairs of histories.

## 2. Givens

| | Statement, in scope | Record | Standing |
|---|---|---|---|
| B1 | W is unitary for every V; A_t(v) = 2^{t/2}⟨v|W^t|v₀⟩; the square's weights sum to one | ZG1 SPECIFICATION Proposition 1; enumeration to length 12; three challengers (five potentials) | proved (elementary) |
| B2 | For every V the count's position distribution after t ticks is B_t∗q, B_t the binomial | ZG1 Proposition 2 | proved (elementary) |
| B3 | Constant force: position weights from every state are the same for θ and θ + π, and π is the least such period in general. From states with real components they are the same for θ and −θ; for complex states they can differ | ZG1 Proposition 4 (ii), (iii); challengers | proved; the last clause by instances |
| B4 | Constant force θ = −Φ. Let C = exp(−iπσ_y/4), F = e^{iΦx}, G = e^{iπx/2}, and write the laboratory operator W_E = F S C (coin, then shift, then phase). (a) For every ψ and t the position distributions of W^tψ and of (S C F)^t(Gσ_zψ) agree (phase-first form; this is the proposition of Z5-08). (b) Since F S C = F(S C F)F^{−1}, the position distributions of W^tψ and of W_E^t(F G σ_zψ) agree: **for W_E the start map is F G σ_z**. (c) **The start vector is mapped; the same vector in both is not licensed**, and Gσ_z alone with W_E is wrong for starts spread over sites of equal parity (total variation up to 0.44 in 50 random instances). (d) From a start on one site (either or both rails) F is a global phase and Gσ_z suffices. Assumes the laboratory's shift moves component 0 the same way as here (not rechecked in the papers). On rings only when 4 divides N | Z5-08 proposition; challenged 5 December (held; three wounds and three gaps to the note taken); GPTAuditor 2 (3584 exact controls); GPTAuditor 1 (the map A = F G σ_z, 4800 exact checks, reported); (b) and (c) computed by the summaries' challenger and again by the director | working, challenged |
| B5 | Constant force θ = 2πn/m with n/m **in lowest terms**: sup_k‖Π_m + 1‖ = 2·2^{−m/4} (m even), sup_k‖Π_{2m} − 1‖ = 2·2^{−m/2} (m odd); absolutely continuous spectrum, ballistic spread | Cedzich et al. 2013, Theorem 1, eq. (7); checked directly on W for m ≤ 12, all coprime n | theorem of record; recomputed |
| B6 | Constant force. For a normalized ψ on one branch, in the domain of X, **localized both in position and in quasi-momentum** (‖(X − x₀)ψ‖ and ‖(K − k₀)ψ‖ of the orders stated in the source, e.g. a Gaussian of width θ^{−1/2} sites): root-mean-square distance from the branch ray O(√|θ|) in scaled units at fixed T = t|θ|; the connection term is inside the remainder | Z5-07 Theorem and Corollary (challenged once; Lean for one step; C² suffices by GPTAuditor 1) | working |
| B7 | Slowly varying force. For a normalized ψ with b₀ = ‖(1 − P)ψ‖ = 0 and d₀ = ‖(q − q₀)ψ‖, e₀ = ‖(E − e^{ik₀})ψ‖ of order √ε: for nε ≤ T, distance from the kick-then-drift ray O(√ε) and wrong-band population O(ε²), with constants depending on the symbol, the potential and T, **growing steeply as the gap closes** (the rates are visible only for ε far below about the square of the gap; for this step the gap is √2). Narrowness in k alone is not enough: a chirped band packet with Var(k) = ε/11 has Var(εX) ≥ 4/(11ε) | Z5-09: proof by GPTAuditor 2, read step by step by the director; challenged 5 December (all nine steps held; one program rerun, one not reproduced); two independent programs agree on one instance; chirped packet from GPTAuditor 2 (reported) | working; not machine-checked |
| B8 | For t ≥ 1, with the vertex read after every tick, from any state: π_t = B_t∗q + [(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]/2 for every V; it equals the count for all t ≥ 1 if and only if r = 0. From a single start vertex a site read after every tick gives the same state as the vertex read. A complete record in another rail basis **can** give a different position distribution (the basis of the Hadamard eigenvectors does; the basis (|+⟩ ± i|−⟩)/√2 gives the same positions and a different state) | ZG1 ledger rows 14 to 16; ZG2 challenger (200 states, random V) | proved (elementary); mathematics only, no claim about any laboratory |
| B9 | Two noise processes with the same one-tick channel can give 226/256 and 70/256 at the origin after 8 ticks (θ = π/4); spin dephasing lies outside the vertex-read family | Director G5; GPTAuditor 2; recomputed (ZG1 ledger 11, 12) | checked |
| B10 | Published single-atom experiments implement W_E for some tens of steps and compare with theory corrected for decoherence. Read off one published figure by Director G5: origin probability about 0.59 at tick 8 for Φ = 2π/8 (ideal square 0.883, count 0.273) | Genske et al. 2013; Karski et al. 2009; ZG2 ledger row 3 | published reports; one figure digitized by one director, no uncertainties |

| B11 | θ = π/4. With P₀ the projection on both rails at the origin, (P₀W^tP₀)*(P₀W^tP₀) = r_t·1 for t = 4, 8, 12, 16 with r = 3/8, 113/128, 147/512, 19433/32768: at these ticks the return probability from a single site does not depend on the rail state. For **every** common initial state, with fresh identical preparations for each stopping time and an ideal origin read, 3p₀ + 2p₄ − 2p₁₂ − 2p₁₆ ≤ 247/100. The digitized markers of B10 give 2.657 | GPTAuditor 2 (exact certificate, reported); recomputed by the director in floating point (largest eigenvalue 2.4659) | checked; the exact certificate not replayed here |

## 3. Stipulations

| | Stipulation | Kind | Can it fail on its own? What would break it |
|---|---|---|---|
| T1 | **Carrier, gain and tick** are those of section 1 | ADDED | No: B1 shows it is consistent. It is a choice, attackable only as a choice (why this carrier) |
| T2 | **The rule is the square on end vertices, read once, after the last tick** | ADDED. Motive: interference is observed in systems of this kind (B10). Not called an empirical input: there is no defined set of runs (B9) | Not by mathematics (B1). Only through T4 |
| T3 | **One potential V per run**, the same at every tick. For a constant force the slope θ matters for position weights only modulo π (B3): a slope of π is a force with no effect on positions | ADDED | Only through T4 |
| T4 | **Conditional correspondence.** Fix, before any final position histogram of the run is read: the number of ticks n, the prepared state ρ, a tolerance η, and an *error budget* b = b_prep + Σ_{j≤n} b_j + b_read, where b_prep bounds the trace distance of the actual preparation from ρ, b_j bounds the trace distance between the actual j-th operation and the ideal tick **applied to the ideal state reached after j − 1 ticks** (so every state on the ideal trajectory is covered, not the prepared one only, and correlated or engineered errors are counted in full), and b_read bounds the read error; all obtained by measurements that do not use the final histograms. A run *realizes the ideal step to η* if b ≤ η. For such a run the candidate predicts that the final position distribution lies within total variation η (plus stated sampling error) of its weights. The ideal tick is W if the apparatus is described in the native order, or W_E with the start mapped as in B4(b) if in the laboratory order; the choice is fixed beforehand | ADDED. **No run is known to meet the condition** for any η below the separation of the two rules; the published one does not claim to (B10), and by B11 its digitized markers are not those of any ideal run read ideally at the origin. An exact characterization is impossible; the stipulation has content only through η | Yes: a run with b ≤ η, fixed beforehand, whose final distribution differs from the candidate's weights by more than η beyond sampling error. A run can still be excused by disputing the measurements behind b; that is a limit, stated here |
| T5 | **Force.** A force is the slope of V, with the proviso of T3 | ADDED; B6 and B7 give its first-order content | Not on its own: a violation of B6 or B7 under their hypotheses would refute those givens |
| T6 | **Several walkers** follow the product law of section 1 at equal length | ADDED | Yes, in principle: a contradiction with T2 on two copies. None found to length 8, including an entangled start (ZG1 challenger) |

Only T4 and T6 can fail independently of the givens. That is a limit of the candidate and is counted among its weaknesses.

## 4. Consequences

| | Statement | Uses | Standing |
|---|---|---|---|
| D1 | Constant force: position weights are those of the electric quantum walk W_E from the start mapped as in B4(b); for θ/2π rational, revivals with the norms of B5 and ballistic spread | T1, T2, B4, B5 | as strong as B4 (working, challenged) |
| D2 | From (0, +1) at θ = π/4 the square and the count agree through tick 3 and first differ at tick 4 (site −2: 6/16 against 4/16; total variation 1/8); after 8 ticks the origin has 226/256 against 70/256. This field is exceptional: on a grid of fields the first difference is at tick 3 except at θ = π/4 modulo π/2 | T1, T2, B1, B2 | exact arithmetic by Director G5, replayed; again in exact arithmetic by the ZG2 challenger; 226/256 by independent enumeration |
| D3 | Under the count no potential has any effect. Under the square a constant slope π has no effect on position weights | B2, B3 | proved |
| D4 | Packets satisfying the hypotheses of B6 (constant force) or B7 (slowly varying force) follow the ray at first order at fixed scaled time | B6, B7 | as strong as B6 and B7 (working) |
| D5 | From a state with r = 0, the count is what the square gives when the vertex is read after every tick. A statement about two rules on one carrier; not a description of laboratory noise (B9) | B8 | proved |

## 5. Marks against the map (Z5-04)

| Row | Mark | Why |
|---|---|---|
| Kinematics: why amplitudes | ADDED (T1, T2) | |
| Probability rule | ADDED (T2) | two rules compared; no classification on this carrier; no reason for the square |
| Complex structure | ADDED (complex gains) | |
| Composition | ADDED (T6), equal lengths; otherwise silent | |
| Dynamics | ADDED (T1) | no Hamiltonian, no continuous time |
| Classical limit | FOLLOWS at first order from working givens (D4) | not from proved ones; no next order; gap, smoothness, slowness and localization required |
| Records and measurement | SILENT | B8 is mathematics about reads put in from outside |
| Space, time, gravity | SILENT | |

Counted: none derived from something prior; one with a consequence carrying an error bound, resting on working results; five stipulated; two silent.

## 6. Known weaknesses

1. **No empirical domain.** T4 is conditional; no run is known to meet it; the one published run read so far lies between the square and the count (B10) and, if its markers are read rightly, is not an ideal run from any preparation (B11).
2. Only T4 and T6 can fail on their own; T1, T2, T3, T5 are choices protected by elementary mathematics.
3. The ideal step is a known system; nothing new is predicted.
4. One dimension, a lattice, a clock and complex numbers are put in.
5. B4, B6 and B7 are working results; D1 and D4 and the one FOLLOWS mark rest on them.
6. T2's square is unexplained; B8 and D5 relate it to the count on this carrier and explain neither.
7. Second name in two days for nearly the same object, and its third draft; weigh the record of ZG1, which was abandoned at its third. Draft 2 carried a false given for some hours while the candidate was called standing.
8. T5 calls every slope of V a force; the ray statements cover constant and slowly varying V only. A potential with values in {0, π} (real gains) that is not of constant slope does act on positions, so nothing here says a force needs complex gains.
