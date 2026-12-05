# ZG2 "Ideal Line": Form (DRAFT 1, 5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance. Simulation by Director G5 (OpenAI Codex).

**Physical applicability: UNRESOLVED.** Nothing here is claimed about the world. A given is proved in the record named, in the scope named; a stipulation is assumed and can be broken alone; a consequence is proved from what is named beside it. Review so far is by language models of two developers; no person other than the principal has read it.

## 1. Definitions

- **Carrier.** Vertices (x, a): x an integer (site), a = +1 or −1 (rail). Arcs (x, a) → (x + b, b), b = ±1.
- **Gain** of that arc: h(b, a)·e^{−iV(x)}, h = +1 except h(−1, −1) = −1, V a real function on the integers (the potential). Constant force: V(x) = θx. Slowly varying force: V(x) = v(εx) with v′ bounded and Lipschitz and 0 < ε ≤ 1.
- **Tick.** W = S H M on ℓ²(Z; C²): M multiplies by e^{−iV(x)}, H is the real Hadamard matrix on the rail, S moves rail +1 right and rail −1 left.
- **History, its gain; square and count.** For a start vertex v₀ and length t: A_t(v) is the sum of the gains of the histories from v₀ to v, N_t(v) their number; square w_t(v) = 2^{−t}|A_t(v)|², count c_t(v) = 2^{−t}N_t(v). For a start vector ψ the square's weight of v is |⟨v|W^tψ⟩|².
- **Position weight** at x: the sum of the weights of (x, +1) and (x, −1). The rails are never added before squaring.

## 2. Givens

| | Statement, in scope | Record | Standing |
|---|---|---|---|
| B1 | W is unitary; A_t(v) = 2^{t/2}⟨v|W^t|v₀⟩; the square's weights sum to one (any V) | ZG1 SPECIFICATION Proposition 1; enumeration to length 12; two challengers | proved (elementary) |
| B2 | The count from a start with position distribution q is B_t∗q, B_t the binomial, for every V | ZG1 Proposition 2 | proved (elementary) |
| B3 | Constant force: position weights from every start are the same for θ and θ + π; from starts with real components the same for θ and −θ (sufficient, not necessary) | ZG1 Proposition 4 (ii), (iii); challenger 2 | proved |
| B4 | Constant force: the position distributions equal those of the electric quantum walk e^{iΦx}C′S by an explicit gauge (line; rings only when 4 divides N) | Z5-08 | working, **not challenged** |
| B5 | Constant force θ = 2πn/m: sup_k‖Π_m + 1‖ = 2·2^{−m/4} (m even), sup_k‖Π_{2m} − 1‖ = 2·2^{−m/2} (m odd); absolutely continuous spectrum, ballistic spread | Cedzich et al. 2013, Theorem 1, eq. (7); Z5-07 revival check; signs checked for m ≤ 10 | theorem of record; recomputed |
| B6 | Constant force, one-branch packet of width of order √|θ| in k, fixed T = t|θ|: root-mean-square distance from the branch ray O(√|θ|) in scaled units; the connection term is inside the remainder | Z5-07 (challenged once; Lean for one step; C² suffices by GPTAuditor 1) | working |
| B7 | Slowly varying force, same kind of packet, nε ≤ T: distance from the kick-then-drift ray O(√ε), wrong-band population O(ε²) | Z5-09: proof by GPTAuditor 2, read step by step here; two independent programs agree on one instance (exponents 0.506, 2.010) | working, **not challenged by this side; not machine-checked** |
| B8 | With the vertex read after every tick, from any start: π_t = B_t∗q + [(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]/2, r_x = 2Re ρ((x,+),(x,−)); it is the count if and only if r = 0. From a single start vertex a site-only read gives the same state. A complete record in another rail basis gives a different walk | ZG1 ledger rows 14 to 16 (builder's proof, read here; exact arithmetic on 600 states; challenger's witness) | proved (elementary); mathematics only, **no claim about any laboratory** |
| B9 | Two noise processes with the same one-tick channel can give 226/256 and 70/256 at the origin after 8 ticks (θ = π/4); spin dephasing lies outside the vertex-read family | Director G5; GPTAuditor 2; recomputed (ZG1 ledger 11, 12) | checked. This is why applicability is unresolved |
| B10 | Published single-atom experiments implement the operator of B4 for some tens of steps and compare with theory corrected for decoherence | Genske et al. 2013; Karski et al. 2009 | figures read; data not extracted |

## 3. Stipulations

| | Stipulation | Kind | What would break it |
|---|---|---|---|
| T1 | **Carrier, gain and tick** are those of section 1 | ADDED | a contradiction in section 1; W not unitary |
| T2 | **The rule is the square on end vertices, read once, after the last tick** | ADDED. Its motive is that interference is observed in systems of this kind (B10); the candidate does **not** call it an empirical input, because it has no defined set of runs (B9) | an inconsistency of the square on this carrier |
| T3 | **One potential V per run**, the same at every tick; for a constant force one number θ, meaningful modulo π for position weights (B3) | ADDED | nothing inside the candidate; outside, see T4 |
| T4 | **Conditional correspondence.** If a run realizes W with its preparation and its noise, including correlations in time, calibrated without use of the final position histogram, and the calibrated noise is negligible, then the candidate's position weights are the prediction for that run | ADDED; **no such run is identified** | a run meeting the condition whose position histogram differs from the candidate's weights beyond the calibrated errors |
| T5 | **Force.** A force is the slope of V | ADDED; B6 and B7 stand behind it at first order | a packet meeting the hypotheses of B6 or B7 that leaves the ray by more than the bound (this would refute the given, and with it T5's support) |
| T6 | **Several walkers** follow the product law at equal length | ADDED | a contradiction with T2 on two copies (none found to length 8) |

## 4. Consequences

| | Statement | Uses | Standing |
|---|---|---|---|
| D1 | Constant force: the position weights are those of the electric quantum walk; for θ/2π rational, revivals with the norms of B5 and ballistic spread | T1, T2, B4, B5 | follows from givens (B4 unchallenged) |
| D2 | From (0, +1) at θ = π/4 the square and the count agree through tick 3 and first differ at tick 4 (site −2: 6/16 against 4/16; total variation 1/8); after 8 ticks the origin has 226/256 against 70/256. For other fields the first difference can come at tick 3 | T1, T2, B2 | exact arithmetic (Director G5), replayed; 226/256 by independent enumeration; tick 3 at other fields from the challenger |
| D3 | The count ignores V: under the count no force has any effect. Under the square a constant force θ = π also has no effect on position weights (B3) | B2, B3 | proved |
| D4 | One-branch packets follow the ray at first order at fixed scaled time, for constant and for slowly varying force | T5, B6, B7 | follows from givens (B7 unchallenged by this side) |
| D5 | On this carrier, from a start without real rail coherence, the count is what the square gives when the vertex is read after every tick (B8). This is a statement about two rules on one carrier; it does not make the count a description of any laboratory noise (B9) | B8 | proved |

## 5. Marks against the map (Z5-04)

| Row | Mark | Why |
|---|---|---|
| Kinematics: why amplitudes | ADDED (T1, T2) | |
| Probability rule | ADDED (T2) | count and square are two rules compared; no classification on this infinite carrier; no reason for the square |
| Complex structure | ADDED (complex gains in section 1) | |
| Composition | ADDED (T6), equal lengths; otherwise silent | |
| Dynamics | ADDED (T1) | no Hamiltonian, no continuous time |
| Classical limit | FOLLOWS at first order (D4) | no next order; gap, smoothness and slowness required |
| Records and measurement | SILENT | B8 is mathematics about reads put in from outside; no apparatus; no decoherence |
| Space, time, gravity | SILENT | |

Counted: none derived from something prior; one with a consequence carrying an error bound; five stipulated; two silent.

## 6. Known weaknesses

1. **No empirical domain.** T4 is conditional and no run is known to meet its condition. This is the unanswered wound that ended ZG1.
2. The ideal step is a known system; nothing new is predicted.
3. One dimension, a lattice, a clock and complex numbers are put in.
4. B4 and B7 carry consequences D1 and D4 and have not been challenged by this side's stack.
5. T2's square is unexplained; B8 and D5 relate it to the count on this carrier and explain neither.
6. This is the second name in two days for nearly the same object. The reader should weigh the record of ZG1.
