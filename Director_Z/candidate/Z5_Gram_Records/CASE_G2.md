# Z5 "Gram Records": Stage G2, the developed case (draft 0, 11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic) as assistance. Under ACR Core 1.0, Section 6.1, G2 requires the "developed case …; support, assumptions, gaps and material changes from the starting position". Under Section 4.2 this case is **constructive development**: it chooses premises, and it identifies where it changes the starting position. Every stipulation below is numbered so that it can be broken on its own. A support marked "as reported" has not been rerun here.

## 0. Starting position (what the case is built from)

Surviving statements of this side and imports from G6, each with its current standing:
- **Class.** The G10 gain-digraph class: a step A with unit-modulus gains and A*A = dI. The rules consistent on it are exactly 0, the count, or one square (G10-01-29 and -31, on its class).
- **Z5-01.** No carrier condition or record condition excludes the count. Choosing between count and square is a condition on the rule.
- **Z6-03, Z6-04, Z6-05, Z6-09.** Records made of the carrier. Z6-03 is a tree register; Z6-04 a finite register that a later coin acts on; Z6-05 a record in k copies, undone under the square only by acting on all k; Z6-09 weak records with overlap (1+w)/2. Each was challenged once by the same model family; all are working.
- **Z6-10.** Under the count no class instrument disturbs. Under the square an instrument is invisible exactly when its register vector is constant across every non-zero coherence block. Any change is seen by one chosen degree-2 class step on an even vertex set. Working; challenged; the algebra is in Lean.
- **Z6-11.** Balanced pair contrasts under the square satisfy Σ K ≥ −n/2, with equality classified. Challenged once. G6 derived the bound separately.
- **Z6-12.** The carrier's own walk sees every reachable change after tick 1 on the 4-vertex degree-2 carriers with fourth-root gains. Self-checked; a challenger is running. ~~It does not hold on the inhomogeneous line example of Neon review 4.~~ It does not hold on Neon review 4's line example. That walk is homogeneous. What it lacks is finiteness, and a start prepared from a sharp vertex by powers of the same U (GPTAuditor1, PR 322, 7629583923).
- **G6 imports, as given, by pinned commit:**
  - `ad73da1`, the scalar read: given add-first and amplitude-local port probabilities, six real modes or four complex modes force the square;
  - `6ecc52a`, the near-two theorem: on the two-rail coin, exponents in a punctured neighbourhood of 2 fail at tick five.

  Both were cross-reviewed here and supported in scope.
- **Z4 (abandoned).** Three lessons: check every object inside the class; do not claim "forgetting" for a finite carrier; an empty start gives no arrow of time.

## 1. Stipulations

| ID | Stipulation | Kind | How it can fail |
|---|---|---|---|
| **Z5-S1** Carrier | The world's configuration space is the vertex set of one gain digraph of the G10 class. Gains are roots of unity, A*A = dI, and the same step A acts at every tick. Walks start sharp at a vertex. | ADDED | A physical system whose step is not norm-preserving, or not of this class (OP-09: no correspondence is supplied). Internally: an object later needed that does not exist in the class. |
| **Z5-S2** Records are carrier | A record is a set of vertices of the same carrier, and the joint vertex is (walker, register). It is written by vertex-controlled steps W = Σ_x \|x⟩⟨x\| ⊗ C_x, where each C_x is a class step of one degree. W is then a class step of the joint carrier. | ADDED (form); existence FOLLOWS (Z6-04, Z6-09) | A record needed by the case that no class instrument writes; any record that must be supplied from outside the class. |
| **Z5-S3** Add before weighing | For an event S and an end vertex y, the weight is ‖Σ_{h∈S, h→y} amp(h) r(h)‖², with r(h) the register vertex the history leaves. Equivalently, it is the square on the joint carrier. | **ADDED. This is the rule row's open choice, taken, not explained.** | Any event of the class whose square weights violate a stated consequence (Section 2); an experiment showing the count where the correspondence holds (OP-09). Internally, it is broken if S3 is shown to follow from S1 and S2 (then it was never a stipulation) or to contradict them. |
| **Z5-S4** No hidden assignment | Unread records carry no definite value beyond their vector r(h). Pair contrasts are not assumed to come from one joint distribution of ±1 values. | ADDED | The three-arm test (Z6-11 with G6's calibration bound): with independently calibrated per-preparation strengths, a measured −Σ K ≤ 1 at equal strength, everywhere the square predicts up to 3/2, would count against S3 together with S4. |
| **Z5-S5** One read | The only read is the end-vertex read of the joint carrier. "Measurement" means a class instrument followed by that read. | ADDED | A needed statistic that no class instrument and end read produces. |

## 2. What the case claims follows (support path, standing)

Taking S1 to S5 as true, these follow. Each is a result already on file, not new.

| ID | Consequence | Support | Standing |
|---|---|---|---|
| F1 | An instrument leaves the walker's state unchanged iff its register vector is constant across every non-zero coherence block | Z6-10 Theorem B; Lean B1 | challenged; Lean (algebra) |
| F2 | Every change is seen by some degree-2 class step chosen after it, followed by the end read (on an even vertex set; no degree-2 step exists on an odd vertex set) | Z6-10 Theorem C; Lean C1, C2, O1 | challenged; Lean |
| F3 | ~~The carrier's own walk sees every reachable change after tick 1 on n = 4, d = 2, fourth-root carriers~~ ~~On every finite homogeneous carrier, from a sharp start, every change any instrument makes is seen by the carrier's own walk and the read of the starting vertex within d² − 1 ticks.~~ (G3 O3: there d was the walker's dimension, not the degree.) On every finite homogeneous carrier, from a sharp start, the net change that all instruments up to the last one make to the walker's state, compared with no instrument, is seen by the free walk after the last instrument and the read of the starting vertex within N² − 1 ticks, with N the walker's Hilbert dimension (G3 O4: the hypothesis is that no step after the last instrument couples walker and register). "Seen" is exact: there is no margin from the dimension alone (GPTAuditor1, 7629583923). This fails on the infinite line with a coherent start (Neon 4) | Z6-12 with ACR14's theorem (proof read here); the n = 4 enumeration; Neon 4 checked | proof read and example replayed; no separate challenger or Lean yet |
| F4 | ~~A record in k copies is undone only by acting on all k~~ (GPTAuditor1's handoff: the operation class must be carried.) Under the square, a record in k copies is made readable again, in the parity S ⊕ R1 ⊕ … ⊕ Rk read jointly with every copy, only by acting on all k, **within the family C(k, E), where the only action on a copy is a Hadamard** (Z6-05, item 1, copied). It is not a statement about every recovery protocol | Z6-05 | challenged once |
| F5 | Weak records with overlap (1+w)/2. The two reads agree iff Re ovⁿ = 0 | Z6-09; Lean L1 to L4 | challenged once; Lean |
| F6 | n arms compared in balanced pairs: Σ K ≥ −n/2, equality classified | Z6-11 | challenged once; G6 separately |
| F7 | A finite carrier returns: there is no "forgetting". ~~(a finite norm-preserving step has a recurrent orbit; Z6-04 variant b has U³² = I)~~ A finite norm-preserving step returns arbitrarily close to any state, but not always exactly: H·diag(1, e^{iπ/4}) never does (G3 O7). Z6-04 variant b does, with U³² = I | ACR08, replayed | kept as a constraint, not a claim |
| F8 | Restrictions on the read exponent, **not** a derivation of add-first or of the choice of read; S3 stays ADDED. Each import's hypotheses are in Section 2a. | G6 `ad73da1`, `6ecc52a` (imports, pinned; G6 confirmed the lane, PR 321, 7629370923) | cross-reviewed here, SUPPORTED_IN_SCOPE |

## 2a. The two imports from G6, with their hypotheses (G6's request, 7629370923)

**`ad73da1`, fixed-mode scalar read** (cross-review `Director_Z/cross_review/G6_scalar_read_ad73da1_2026-12-11/`).
- *Carrier and preparations:* real dyadic carriers, with complete native sharp preparations at either clock parity.
- *Read hypothesis:* each port's absolute probability is a function f_i of that port's own summed amplitude. That function is the amplitude-locality premise, which already presupposes adding before weighing.
- *Calibration:* absolute normalisation over all outcomes, with a dark blank, β_i = f_i(0).
- *Conclusion:* with six resolved real modes (four quarter-turn complex modes), f_i(z) = β_i + (1 − Σβ)|z|², so at a dark baseline the read is the square. Five real modes (three complex) admit positive rivals.
- *Does not give:* whether to add first (the count is excluded by the premise, not refuted), or the choice of a physical read.

**`6ecc52a`, near-two theorem** (cross-review `Director_Z/cross_review/G6_near_two_6ecc52a_2026-12-11/`).
- *Carrier:* a homogeneous, fully populated complex two-rail coin on the unbounded moving-shift line.
- *Inputs:* both sharp starts, with the terminal rail resolved.
- *Read hypothesis:* the L^p total Σ|amplitude|^p over end bins, normalised.
- *Conclusion:* there is an η > 0 such that for 0 < |p − 2| < η exactly one reduced coin conserves through four ticks, and its fifth-tick total exceeds one. The radius is existential.
- *Does not give:* exponents away from 2 (G6's certified band 5/4 ≤ p ≤ 7/4, as reported, is separate); other carriers; reads other than L^p; any statement about count against square.

## 3. In-class existence of every object the case uses (lesson of Z3 and Z4)

| Object | Exists inside S1's class? | Evidence |
|---|---|---|
| Step with A*A = dI and fourth-root gains | yes, 73,728 at n = 4, d = 2 | Z6-12 run1 (V3) |
| Vertex-controlled instrument as a class step of the joint carrier | yes | Z6-04, Z6-09 (controlled coins), Z6-10 |
| Cube-root step reaching −3/2 | yes, F₃ with F₃*F₃ = 3I | comparison K1 |
| Degree-2 pairing step for F2 | only on even vertex sets | Lean O1 |
| A "light valley" (matter) | **not used by Z5.** At d = 4 single valleys exist (Z6-07); Z5 makes no matter claim | — |

## 4. Essential assumptions and gaps

- **S3 is the whole rule row's first face, taken as a stipulation.** Z5 does not explain it. The case's only gain on that face is that the exponent then has independent support (F8), and that a test exists which distinguishes S3 with S4 from G6's definite-sign v0.1 under calibration (F6).
- **Rows where Z5 is SILENT** (stated now, so that later answers are not invented):
  - dynamics: why norm-preserving; a Hamiltonian; continuous time;
  - the classical limit beyond Z6-06;
  - space, time and gravity;
  - the arrow of time;
  - a single outcome (S5 gives weights, not one result).
- **The character class and the measure on classes (rule row, second and third choices):** not chosen by Z5. A later stipulation will be needed and must be marked.
- **Correspondence (OP-09):** none. No prediction of Z5 bears on a laboratory without it.

## 4a. Inputs received after draft 0 (to be carried into G3)

- **Calibration scope of S4's test** (ACR13, PR 321 7628568207; G6 `e34c27d`). The real mixture ρ_R = (3I − J)/6 = Re(ρ_Q) matches every real symmetric effect of the cube-root state, so it matches every balanced-pair read. It is the fluctuating-strength source. S4's test therefore stands only with per-preparation strength calibration, as written. G6 adds that a real *joint* source matches every real measurement on the complex pair, which bears on composition. The G3 challenge map must list this as a first objection to S4: a real model with a richer source law can imitate every real read.
- **F3** (Z6-12): ~~its challenger has not reported yet~~ ACR14 proved the finite case analytically. The tick-1 enumeration's challenger has still not reported.

## 5. Material changes from the starting position and from Z4

- **From Z4:**
  - Dropped: matter as a light valley (A10), gravity (A12, F9), the arrow (A6 answer), and "forgetting" (F5 of Z4).
  - Added: S4 (no hidden assignment), S5 (one read), and records explicitly as part of the joint carrier (S2).
- **From the findings:** none is changed. F3 carries its "self-checked" standing into the case, and so the case is no stronger than F3 until F3's challenger returns.

## 6. What G2 does not do

- G3 to G6 are not done. No challenge map, examination, checking judgment or release exists yet.
- The candidate process's other parts (Form, Function, Brand, Overview, Specification, Map, Answers) are not written.
- No challenger has seen this file. The construction is self-developed (Section 4.2: a SELF_CHECK if the author challenges it).
