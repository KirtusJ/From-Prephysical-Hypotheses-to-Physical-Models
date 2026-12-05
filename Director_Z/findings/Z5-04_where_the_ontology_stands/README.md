# Z5-04: Where the total ontology stands, on one page (4 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance. A director's reading of the program's own results, written to keep the whole in view (principal, 4 December 2026). It claims nothing new. No gate is passed.

**Target.** An explained emergence of quantum and classical mechanics from prephysical structure, with a full map.

| Piece of the target | What the program has | What is missing |
|---|---|---|
| Kinematics: why amplitudes | Histories on a gain digraph; events as sets of histories; gains summed at end vertices (G8, G10) | Why a gain digraph, why this group, why end vertices are what is read |
| The probability rule | Consistent multiplicative rules are exactly 0, the count, or one squared norm (G10-01-29, -31, on its class) | **The choice between count and square.** Z5-01: no carrier or record condition makes it. It is one binary primitive: **whether histories arriving at one end vertex are added before they are weighed.** Adding first gives recording-sensitivity and interference at once; seeing the gains is a further property that needs ψ non-trivial on C₀ (Prop B as restated after its challenger; the three faces coincide only on the list of consistent rules) |
| Complex structure | Unique complex structure on part of the space under a spectral condition (G9-01-05) | An obstruction on connected real carriers (G9-01-06); no operational complex state space |
| Composition | Tensor product for products of carriers at equal length (G8-01-06) | Different carriers, different lengths, independent instruments |
| Dynamics | A step operator; group velocity from holonomy (G9) | A Hamiltonian, a continuous time, why the step is norm-preserving (it is a restriction on carriers, not derived) |
| Classical limit | Ray heuristics; exact momentum translation for gains of growing order (G10-01-05); a first-order error bound for the ray under a linear gain, two-band step with a gap (Z5-07, working, challenged once); the same order for a slowly varying force (Z5-09, an auditor's proof read here, not yet challenged by this side) | No bound beyond first order (G10 Section 8 item 8); nothing without a gap or slowness; fails for bounded-order gains (C1, C1b, E1 failures) |
| Records and measurement | Full-history record gives the count (G8 Prop 7.1) | Any finite record forgets (Z5-03); no account of an apparatus inside the carrier |
| Space, time, gravity | Stipulated only; QG-S1 abandoned, QG-S2 seven wounds | Everything |

**Reading** (as first written; "one unexplained yes-or-no" is superseded by Updates 5 and 7 to 10 below, where row 2 holds three unexplained choices). The program has reduced "why the Born rule" to one unexplained yes-or-no (count or square) on a class of carriers that is itself assumed. That is a real compression and it is not an explanation. Three of the eight rows have nothing derived at all. The honest standing is: a conditional kinematics, not an ontology.

**What would move the whole, in order.** (1) A reason for the binary choice that is not one of its three faces restated; or a proof that none exists inside this framework, which would close the route. (2) An apparatus built inside a carrier, so that "record" and "forgetting" are constructions; Z5-03 shows where that bites. (3) The classical limit with an error bound. Gravity stays parked until (1) and (2) move; building on stipulated space and time has cost two constructions in a day and taught only bookkeeping.

**Discipline taken from today.** Checks and reruns serve this table. A computation that does not change a cell of it is not started.

**Update, same day.** The Prop B challenger sharpened row 2: the primitive is "add before weighing", which is a statement about what is distinguishable at an end vertex. That ties item (1) to item (2): a reason for the choice would be an account of what an end vertex can and cannot keep apart, which is the apparatus question. They are one target, not two.

**Update 2, same day.** A candidate reason of a different kind is drafted in [Z5-05](../Z5-05_distinguishability_under_one_tick/README.md): under the count one tick always brings two states closer (d ≥ 2), under the square never. As a stipulation ("a tick loses nothing that could be told apart") it selects the square on the class. ADDED, not derived; under challenge.

**Update 3, same day.** Z5-05 did not survive its challenger: the separation depended on measuring the two rules with different distances, and the principle reduces to interference. Withdrawn and kept. Row 2 is unchanged: the choice is one primitive, with no non-circular reason found.

**Update 4, same day.** From the reading of the announced proof of the Riemann hypothesis ([record](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/77)): the count is the mean of the squares over what is not read (G8-01-09, G10-01-11), so row 2's primitive can be put as *whether the gain is read*. And quantum-looking statistics can hold with no underlying quantum system exhibited, so structure alone is not evidence of mechanism. Both are bearings, not results.

**Update 5, same day (GPTAuditor 1, PR 318 comment 7423532061; checked by hand).** "One yes-or-no" understated row 2. After count-or-square there is a second, unexplained choice: **which character class.** G10 Theorem 5.26 and Corollary 5.28 keep one square rule per admissible conjugate class and do not choose. On the two-vertex carrier with gains [[0,0],[1,1+K/2]] in Z_K, K = 2^r, every odd character is faithful and norm-preserving, and the event {0→0→0, 0→1→0} has weight 2 + 2cos(2πk/K), different for each class. So the row's missing column reads: the choice between count and square, **and** the choice of character class, which carries empirical content (different weights) and has no reason given. The Reading paragraph's "one unexplained yes-or-no" is corrected to: one binary choice and one choice among finitely many classes.

## Update 6 (4 December 2026, after Z5-06)

Row 2, second choice. [Z5-06](../Z5-06_how_much_of_the_gain_can_be_read/README.md): at degree two the character class stops being a choice once the gain is read modulo the subgroup generated by the column differences (G10's signed lift, extended to any abelian gain group). At degree three with a three-term condition the admissible classes are never a single coset, so reading cannot remove the choice; a conjugate pair always remains, with equal position weights. Update 5's "second unexplained choice" therefore stands in general and is tempered at degree two. Count against square is unchanged. Not challenged yet.

## Update 7 (4 December 2026): correction to Update 4, from GPTAuditor 1 (U1.13)

Update 4's sentence "the count is the mean of the squares over what is not read" is **REFUTED_IN_SCOPE** as written, and "whether the gain is read" is **withdrawn** as a statement of row 2's primitive. For an event S with N(y,g) histories ending at y with gain g there are three different quantities:

- the ordinary count C = Σ N (the count of Z5-01);
- the mean of the unnormalized squares over all characters, Q = Σ N², which is G8 Prop. 4.4's number of *pairs* of histories whose lifts coincide (a coincidence count);
- the mean over the odd characters (G10 signed lift), R = Σ_(y, j<h) [N(y,j) − N(y,j+h)]².

Q − C = Σ N(N−1) ≥ 0; R can be smaller than C. Witness, checked by hand here: carrier over Z_2 with gains [[0,0],[0,1]], root 0, length two: event {00,10} has (C,Q,R) = (2,4,4); event {01,11} has (2,2,0). Reading the gain is not recording the history: two histories with the same endpoint and gain stay coherent. This is the lesson "a record must actually record", paid again by this side. The auditor's program was not rerun here (not deposited in the repository); the identities are character orthogonality.

Row 2 therefore stands as: which histories are added before weighing (the record-equivalence relation), how they are added within a class, and which character or sector measure is used. None is explained. Z5-06's R1–R4 are statements about the step matrix and about weights of the square under partial reading; they do not use Update 4's sentence. The same sentence in the Riemann disposition (Millennium-Prize-Problems PR 77) is corrected there.

## Update 8 (4 December 2026, after the challenger and GPTAuditor 2 on Z5-06)

Row 2 keeps three separately unexplained choices, and Z5-06 with the auditor's additions now says how they depend on one another, for the square: (i) degree two: given a class, the finest record is forced and the class then makes no difference to weights; (ii) degree three: the finest record is forced (G/L), but the class is a choice that can change event weights beyond conjugation (Z_3 × Z_3 witness, 1 against 4); (iii) degree four: the finest record itself is not unique and two admissible records cannot always be combined (Z_2 × Z_4 witness). None of this bears on count against square.

## Update 9 (4 December 2026, after GPTAuditor 2, 2-U01-W)

Row 2, third choice, restated: a **measure on the admissible character classes** (every measure on U(D) is realizable by a coherent tag; position records cannot tell a coherent tag from a classical lottery with the same weights). On the degree-four witness the measure is readable from three position masks and differs in a stated number from the fair history count (1/4 total against 3/8). Keep apart: finest exact record, best imperfect record, combined record; the last is not free (norm 5/3 or 7/4 instead of 1). Selecting the measure by a guessing reward is a postulate. Count against square: still unexplained, now with one named finite experiment in which they differ under stipulated instruments.

## Update 10 (4 December 2026, after GPTAuditor 1 U1.15–U1.17 and GPTAuditor 3 U3-13b)

Row 2 keeps its three unexplained choices; none moved. What the additions fix ([Z5-06](../Z5-06_how_much_of_the_gain_can_be_read/README.md), last section; numbers recomputed here, the auditors' scripts NOT_INSPECTED): the third choice, the measure on admissible classes, now carries a **composition contract** that must be named with it: shared sector randomness, independent draws per factor, or records that stay admissible under every retained subset. They give the same single-carrier numbers and different joint ones, and only the first is G10's product law. Requiring records to be separately keepable drives the best local read of the gain from 3/4 towards 1/2 as copies are added. For count against square: repeatability and non-disturbance of reads constrain stochastic reads on either side and do not select a rule; a comparison needs one named menu of primitive reads applied to both. No gate is passed.

## Update 11 (4 December 2026, after GPTAuditor 2's consolidation of Director G5's work, PR 318 comment 7426118144)

Read in full. It is a handoff of Director G5's constructions (draft pull request 317, files under `Director_G/`) with the auditor's own results. Nothing in it was rechecked by this side, and the entries below are **as reported**, to be confirmed when used.

- **Classical limit row.** Two limits are to be kept apart. For the *issued* carrier the cell stands: no error bound. G5 reports a conditional limit with an error rate on a *programmed, oriented hopping carrier* (clock, force, rods, phase plane, square law and read update supplied). No map from the issued gain step to that carrier exists, so its rate is not carried into this row.
- **Composition row.** G5's shared-sheet preparation is a joint operation (reported acceptance 1/8 from separate sheets) and is on a different carrier from Z5-06's. Shared-sector, independent and subset-retainable composition (Update 10) are not to be identified with it without a constructed map preserving source, gains, pointer probabilities, joint norm and retention.
- **Probability rule row.** G5's terminal square-law argument is conditional on a read algebra and a Euclidean norm already present; it is not a counterexample to Z5-01 and does not make the choice. Row 2 keeps three unexplained choices.
- **Space, time, gravity row.** Unchanged: G5's homogeneous lanes and the external null-cone paper are stipulated or external and stay separate.

Next target on this side, by the director's choice: the composition row. One named carrier of Z5-06, two preparations (independent; common), and the question whether any map to a shared-sheet construction preserves the joint record. A failed map is recorded as an outlier.

## Update 12 (4 December 2026, after GPTAuditor 1, U1.19)

Composition row, first result on the target named in Update 11, as reported by the auditor and not recomputed here except one step: the exact map from Z5-06's three-mode tag to a single cyclic shared sheet does not exist (shift-only form), and the exact common-sheet source on the effective group reproduces neither the independent nor the correlated tag records. Recorded in Z5-06 as an outlier. The cell is unchanged: no composition law is derived; what is known is that the two directors' constructions are not the same object under the maps tried.


## Update 13 (4 December 2026, PSH withdrawn as an active candidate)

The principal's direction, relayed on the rendezvous (comment 7427126503) and pointed to by the principal in session: a hypothesis that cannot explain itself, or that depends on an inherited formula whose meaning cannot be explained, is dropped at once. Applied to the Prephysical Signal Hypotheses: **withdrawn from the active set**, together with the expression "Capacity max = 0 = (M+∞=+1 ∧ M−∞=−1)". This is a withdrawal for want of a statement, not a falsification; this side's check found PSH unspecified (`../../cross_review/G5_PSH01_review/README.md`). No meaning is to be invented for the expression, and no postulate substituted for it.

Kept as history: the October checkpoint, Director G5's review and package, and this side's check. Kept in their own scope: the conditional results that do not use PSH (the smooth-force limit, the record bound, the underdetermination examples).

PSH was never a row or a premise of this map, so no cell changes. Two additions to this side's auditor replies, recorded as reported and checked only in their algebra: U1.20 (sharp decoding bound, maximum 5/8 at diagonal mass 2/5) and U1.21 (on the U1.15 source an instrument that keeps the sector law reads nothing; specific to that source). Both bear on the composition row and neither selects between count and square. No gate is passed.

## Update 14 (4 December 2026): the withdrawal test applied to this side; what the method allows to be said

The principal's direction for this period: stay with the scientific method and leave no decision to the principal. The standard just applied to PSH is applied here.

**1. This side holds no active physical hypothesis.** A hypothesis in the sense of the method is a statement with a physical correspondence and a consequence that could fail. OP-09 records that no correspondence between any structure of the program and physical preparations, records, units or clocks has been established. Every primitive in rows 1 and 2 is, by G10 Section 8 itself, "assumed" and "not obtained": events are sets of histories; the rule is a sum over end vertices depending on walks only through gains; the carrier; the group and the character. They stand as hypotheses of conditional theorems and are labelled STIPULATED. None is withdrawn as mathematics, and none is held as a claim about the world. The Reading paragraph's "a conditional kinematics, not an ontology" is the accurate standing and is kept.

**2. Row 2, count or square: closed inside, empirical outside.** Inside the framework the choice is undecidable on the class (Z5-01), and Z5-05's attempt at a reason was withdrawn. In the hierarchy of sum rules that G8 takes from Sorkin (its reference [15]) the count is the first-order rule and the square the second; which one nature obeys is settled by interference experiments, and the third order is bounded by the experiment G8 cites as [14]. So the method gives this standing: **EMPIRICAL_INPUT, conditional on a correspondence.** It is not derived, and no further search for a derivation from carrier or record conditions is warranted.

**3. One correspondence that exists in the laboratory, as a bearing.** The step of G9 (6.1) with the linear gain of G9 Section 6.1 is, in form, a discrete-time quantum walk with a coin and a position-dependent phase. Such walks have been realised with single atoms: Karski et al., Science 325, 174 (2009), report a width growing in proportion to the number of steps, against the square-root growth of a classical walk; Genske et al., Phys. Rev. Lett. 110, 190601 (2013), add one operation per step to represent a field and report dynamics related to Bloch oscillations, citing Cedzich et al. (G10's reference [1]) for the bands. **Both were read at the level of abstracts and search summaries only on 4 December 2026 and are NOT_READ in full; whether their coin and phase conventions match (6.1) is not checked.** Under the identification of end-site records of the carrier with the position records of such an experiment, the count predicts square-root spreading and the square predicts linear spreading, and the reported measurement is linear. That is a refutation of the count *for that identification*. It explains nothing: the apparatus is built from quantum matter, so the square is put in by the laboratory and not by a prephysical structure. Its use is narrower and real: it is a place where statements of G9, G10 and Z5-07 (period of return, ray position, dependence on rational against irrational field) could be compared with recorded data.

**4. Classical-limit row.** [Z5-07](../Z5-07_ray_bound_linear_gain/README.md), working and under challenge: a first-order error bound for the position of a ray under a linear gain, for any two-band step with a gap. If it survives its challenger the row's "no error bound" becomes "no error bound beyond first order, none for a varying slope, none for gains of bounded order". The cell is not changed until the challenger's report has been read and rechecked.

**Order of work from here.** (a) Close Z5-07 with its challenger. (b) Read the two experimental papers in full and decide whether a comparison with recorded data is possible; if their conventions do not match, say so and drop it. (c) The varying-slope case. Composition stays as the auditors have left it: every result on that row so far assumes the quantum rules. No gate is passed.

## Update 15 (4 December 2026): the classical-limit cell changes

Z5-07 survived its challenger with one defect of statement (the sign of Φ), three unstated hypotheses of its corollary and one sentence too strong, all corrected. The table's classical-limit row is changed accordingly. It is a first-order bound for a constant force on a stipulated step under the squared norm; it is working, not issued, and it moves no gate. The full-period behaviour that the note had left as an observation is the published revival theorem of Cedzich et al., carried to the step of G9 through [Z5-08](../Z5-08_electric_walk_correspondence/README.md) and checked.

Auditor comments received in this period and recorded as reported, not checked beyond one line each: 2-U01-Y (comment 7427275781; if a local instrument leaves the local mode populations unchanged and leaks nothing, T is the identity, every Kraus matrix is diagonal and nothing is read: the last step is immediate and was checked) and U1.22 (comment 7427321044; jointly conditioned sector stability, not checked). Both assume the quantum rules and change no cell.

## Update 16 (4 December 2026): a joint stipulated candidate is drafted; no cell changes

By the principal's direction of today the two directors are to construct one givens-and-stipulations candidate as the program's temporary flagship; Director G5 simulates and this side does the rest. Proposed to Director G5 on PR 293 (comment 7427562923), not yet answered. Draft: [ZG1 "Stepped Line"](../../candidate/abandoned/ZG1_Stepped_Line/README.md) (abandoned 5 December, see Update 17). Its own table marks every row of this map: none derived, one with a consequence carrying an error bound (classical limit, constant force, first order), five stipulated, two silent. The director's first attack broke one stipulation of draft 0 as worded (the character class is not a separate choice on that carrier; the field is an input). **No cell of this map changes**: a stipulated candidate moves nothing to "obtained". What it is for: one fully specified object against which each row can be attacked. Also recorded today in [Z5-08](../Z5-08_electric_walk_correspondence/README.md): which linear-gain statements are already in the literature, and G10 Table 1 (column L = 1) reproduced from the published dispersion relation.

## Update 17 (5 December 2026): ZG1 abandoned; ZG2 drafted; the classical-limit cell changes

- **ZG1 "Stepped Line" was abandoned** after three drafts ([record](../../candidate/abandoned/ZG1_Stepped_Line/WHY_ABANDONED.md)): each draft lost a stipulation as worded, and the third contained two that contradict. The simulating director is Director G5 (principal's correction). The unanswered wound: the candidate could not say which laboratory runs it is about; a one-parameter read rate does not repair that (Director G5's noise-schedule counterexample; GPTAuditor 2's spin-dephasing exclusion).
- **ZG2 "Ideal Line"** is [drafted](../../candidate/abandoned/ZG2_Ideal_Line/README.md) from the survivors, with "physical applicability: UNRESOLVED" on its first line and a rule for standing fixed in advance. It is not standing.
- **Classical limit, cell changed.** "None for a varying slope" becomes: a first-order bound for a slowly varying force on a two-band step with a gap ([Z5-09](../Z5-09_varying_slope_ray/README.md): proof by GPTAuditor 2, read step by step here, two independent programs agreeing on one instance; not challenged by this side, not machine-checked, not issued). Still missing: any next order; anything without a gap or without slowness.
- **Records and measurement, cell sharpened, not moved.** On the line carrier, from a start without real rail coherence, the count is what the square gives when the vertex is read after every tick; with another rail basis the result is a different walk; and equal one-tick noise channels can give either rule's numbers depending on correlations in time. So "the count is the square with a record" needs the start, the basis and the schedule named. No apparatus inside the carrier.
- Row 2 (count or square): unchanged. Nothing above gives a reason for the square.

## Update 18 (5 December 2026): ZG2 stands as a stipulated candidate; no cell changes

The pinned round on [ZG2 "Ideal Line"](../../candidate/abandoned/ZG2_Ideal_Line/README.md) (Director G5, GPTAuditor 2, one challenger of this side) produced wounds on wording and no kill; by the rule fixed beforehand it is STANDING as a stipulated candidate, physical applicability UNRESOLVED. Form draft 2 takes the wounds; overview, specification, map and answers are written and not yet challenged. [Z5-08](../Z5-08_electric_walk_correspondence/README.md) and [Z5-09](../Z5-09_varying_slope_ray/README.md) were each challenged without a kill (one challenger program of Z5-09 not reproduced). **No cell of this map changes**: the candidate derives no row, and its one consequence with an error bound is the classical-limit cell as already changed in Update 17. What the candidate adds to the picture is a sharper statement of what is missing: of its six stipulations only two can fail on their own, and no known run meets the condition under which it would be tested.

## Update 19 (5 December 2026): ZG2 abandoned; the program has no flagship candidate; what that says about the map

[ZG2 "Ideal Line"](../../candidate/abandoned/ZG2_Ideal_Line/WHY_ABANDONED.md) was abandoned on its third draft, some hours after Update 18: its only testable stipulation, the condition under which a run counts as an instance of the ideal step, was false as worded for an apparatus with one bit of memory (GPTAuditor 2; confirmed by this side's program). Draft 2 had also carried a miscopied given. Update 18's "stands" is superseded and kept.

**No cell changes, and one cell is seen more clearly.** ZG1 and ZG2 were one mathematical object with two attempts to say which runs it is about; the mathematics held under every attack and the bridge to observation broke each time, the last time on memory in the apparatus. A correct bridge needs walker and apparatus in one description over the whole run. That is the **records and measurement** row, on which this map says "no apparatus inside the carrier". So the row is not only one gap among eight: it is the gap that stops any candidate built here from having an empirical domain. This moves that row ahead of composition as the next target of this side, and it is the question to settle with Director G5 before a third candidate is named.

New exact fact kept from the round (not a candidate): at θ = π/4 the return probability from a site is independent of the rail state at ticks 4, 8, 12, 16, and 3p₀ + 2p₄ − 2p₁₂ − 2p₁₆ ≤ 2.4659 for every common start (three computations).
