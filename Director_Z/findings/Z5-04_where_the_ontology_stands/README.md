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
| Classical limit | Ray heuristics; exact momentum translation for gains of growing order (G10-01-05); a first-order error bound for the ray under a linear gain, two-band step with a gap (Z5-07, working, challenged once); the same order for a slowly varying force (Z5-09, an auditor's proof read here, not yet challenged by this side); the mean of a one-band packet to O(Φ) (Z6-06, builder's proof read once, statement challenged once; Update 30) | ~~No bound beyond first order~~ Beyond first order only for the mean of a one-band packet (G10 Section 8 item 8); nothing without a gap or slowness; fails for bounded-order gains (C1, C1b, E1 failures) |
| Records and measurement | Full-history record gives the count (G8 Prop 7.1); a record that is part of an infinite carrier of the class, read by the one end-vertex read (Z6-03, working, challenged once); a finite register inside a finite carrier, written by the walk and acted on by a later coin, whose end read separates a coherent record from a copied one under the square and not under the count (Z6-04, working, ~~self-checked~~ challenged once); a record in k copies is made readable again under the square (in the parity read jointly with every copy) only by acting on all k, within the Hadamard family, and under the count the end law carries no trace of it beyond the digraph's support (Z6-05, argument for every k, computed to k = 6, challenged once) | ~~Any finite record forgets (Z5-03)~~ A finite rolling record forgets its oldest letter (Z5-03); a finite carrier returns, so no finite record is lost for good (ACR08); finite storage cannot keep unboundedly many distinguishable histories; no finite part of a carrier that only receives (Z6-03 Prop 5; a finite register exists, Z6-04); no reason for the record's place |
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

## Update 20 (5 December 2026): the records row gains a construction; ZG3 abandoned, ZG4 drafted

- **Records and measurement, cell changed.** "No apparatus inside the carrier" becomes: a register of bits beside the line carrier, with writes of predicates, for which three elementary theorems are proved ([Z5-10](../Z5-10_records_inside_the_carrier/README.md)): a once-written bit is a read; one fresh bit per tick recording the rail turns the square into the count (from starts without real rail coherence); one reused bit records nothing and leaves the square. Still missing: the final read (the square is read once from outside); that one outcome occurs; a register made of the carrier and not put beside it. Standing: working; proofs by a builder of this side, read and rerun by the director; no challenger on the note yet; nothing new as mathematics.
- **Probability rule, cell sharpened, not moved.** On the joint carrier the count's distribution is produced by the square for a named word. This is a relation in one direction; Z5-01 stands (the count is not excluded as a rule) and the square is unexplained.
- **Candidates.** ZG3 was abandoned on its own rule within the hour (an unmarked empty stipulation; no false consequence). [ZG4 "Recorded Line"](../../candidate/abandoned/ZG4_Recorded_Line/README.md) is drafted and pinned for a round; it is not standing, and it claims nothing about the world. Four names in two days: the walker's mathematics unchanged throughout, the claims around it reduced each time.

## Update 21 (6 December 2026): the records row, sharpened; ZG4 abandoned; no candidate named

- **Records and measurement, cell sharpened.** [Z5-10](../Z5-10_records_inside_the_carrier/README.md) Parts 2 and 3: on a write-only register the weights are |sum of amplitudes over each tag class|² (Theorem 4); the count holds for every potential exactly when the unrecorded alternatives cancel in pairs (Theorem 7), which a partial record can achieve (Theorem 8: 3 bits, 28 classes for 32 histories at t = 5); the square is conjectured to hold exactly when nothing beyond the end vertex is recorded (proved one way; the converse checked for one bit to t = 6). The registers that exist are characterized (Theorem 9). ACT and WRITE with the coin compile general bit gates (Theorem 6), so a register that acts back is not a record. Challenged once (no proof broken, seven sentences corrected). Still missing, unchanged: the final read, that one outcome occurs, a register made of the carrier.
- **Probability rule, unchanged.** The count and the square are two members of one family indexed by tag partitions, not ends of a scale: the distance to either rule is not monotone in the amount recorded (failed predicates kept). Z5-01 stands.
- **Candidates.** ZG4 was abandoned (Y7 false as worded; Y4 sign depended on an unstated rail order; Y2(a) undefined for mixed starts). The method now challenges a draft internally before it is named; the unnamed draft is being rewritten to the write-only register, on which Theorems 4, 7 and 9 hold.

## Update 22 (11 December 2026, Director Z6): a correction to Update 21; the width question; no cell moved

- **Correction to Update 21.** "The square is conjectured to hold exactly when nothing beyond the end vertex is recorded (proved one way; the converse checked for one bit to t = 6)" was stale when written. Z5-10 Part 5 proves the converse for the write-only XOR register, and paper B5 states it as a theorem. The sentence should read: *the square holds at every potential exactly when nothing beyond the end vertex is recorded (proved both ways for write-only XOR registers)*. Update 21 is left as written; this line supersedes that sentence. The same stale word was in this session's first order of work and is corrected there.
- **Records and measurement, not moved.** [Z6-01](../Z6-01_register_width_staircase/README.md) (working) is about how few bits a record needs to give the count. Proved: which sets of plaquettes are shattered and that full separation by an XOR register needs exactly t−2 bits (Theorem A, challenged once); the vertex law one tick later is the position law plus a second family of vanishing sums, so w_P(t) ≤ w_V(t+1) ≤ w_P(t)+1 (Theorem B, under challenge at the time of writing); subspace and clique lower bounds (Theorem C, by a builder of this side). Computed: width t−3 for the vertex law at t = 5..9 and the position law at t = 5..8 without a solver (values already known); w_P(9) ≥ 6 by a third route (solver's word). The general statement "the least width is t−3" is UNRESOLVED: the certificate route fails for the position law at t = 9 and the vertex law at t = 10 (kept), and 6 ≤ w_V(10) ≤ 7 is all that is shown at ten steps. None of this supplies what the row is missing (the final read, that one outcome occurs, a register made of the carrier); it measures the cost of a record that is put beside the carrier.
- **Z5-10 Theorem 6** (ACT and WRITE with the coin compile bit gates): its finite part is checked in Lean with no axioms (`Director_Z/lean/BitGates.lean`). Standing of the theorem unchanged.
- **Composition, not moved.** Director G6's two-copy score for excluding separable marginals without assuming independent copies was cross-checked here by an independent program ([record](../../cross_review/G6_two_site_witness_2026-12-11/README.md)): confirmed as mathematics, with the added limit that for independent thermal copies the score is positive only for tanh(βJ) > ~~0.4926~~ 0.4927 (the root is 0.49266; the first figure was truncated, not rounded: corrected after the Gemini Neon review, Update 40) while entanglement begins at 0.4142. It is a statement about two given two-site states and their measurement, not a composition rule for carriers of different length or for independent instruments; the row's missing column is unchanged.
- **External audit.** The author of the PSH reports audited this side's review of them and was right on all six points ([Addendum 2](../../cross_review/PSH_ACR_2026-12-11/README.md)). No cell depends on that review; the lesson is in `CLAUDE.md`.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 23 (11 December 2026, Director Z6): a record made of the carrier

- **Records and measurement, entry added, cell not closed.** [Z6-03](../Z6-03_leak_inside_carrier/README.md): the Hadamard half-line with a binary tree (gains +1) attached where site 0 would be is norm-preserving of degree two. One end-vertex read at time t reproduces the stopping law of the walk measured "at site 0?" at every tick (Bach et al., arXiv quant-ph/0207008, read). Under the count the recorded weight tends to 1; under the square it tends to 2/π, and the record never shows a departure at ticks 5, 9, 13, …. Challenged once (same family): no break, two wording points. What it does not give: a finite apparatus (Proposition 5: none exists in a finite carrier of out-degree two without parallel arcs), a reason for the tree, a reason why end vertices are what is read, or any laboratory correspondence (OP-09).
- **Bearing from Director G6** (cross-review by choice, [record](../../cross_review/G6_four_tick_loop_2026-12-11/README.md)): a hidden register that only the walk writes and reads is, for every walker-only record, a classical phase fixed for the whole history. Z6-03's tree is of the same kind: it can be replaced by a classical stopping time without changing any statistic of the walker. A record that the walk alone writes and reads cannot show that it is quantum.
- **Review of the stipulations** ([Z6-02](../Z6-02_total_stipulations/README.md), self-check): no cell moved.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 24 (11 December 2026, Director Z6): a record acted on inside a finite carrier

- **Records and measurement, entry added, cell not closed.** [Z6-04](../Z6-04_record_erased_inside_carrier/README.md): finite, strongly connected carriers of the class (32 and 80 vertices) contain register rails that the walk writes and a later coin of the same carrier acts on (the quantum eraser in the program's terms). Under the square, one end-vertex read separates a coherent record from a copied one (total variation 1/2) and recovers the correlation with what was forgotten; under the count the variants are identical. This answers, inside the carrier, the access that Director G6's identification limit says walker-only records lack. The operation is put in by the choice of carrier. Self-checked only.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 25 (11 December 2026, Director Z6): a record held in several copies

- **Records and measurement, entry added, cell not closed.** [Z6-05](../Z6-05_redundant_records/README.md): in finite carriers of the class with k = 1..4 copies of a which-path record (30 carriers, up to 448 vertices, every sharp start, exact), the square leaves S uniform given all copies whenever one copy is left untouched, and recovers the start bit from the joint read of all copies only when every copy has been acted on; one extra untouched copy moves the law by total variation 1/2 in that case and by 0 otherwise. The count's end law is uniform on the support the digraph allows and carries no trace of which copies were acted on. Two predicates failed and are kept (untouched copies keep their XOR, so the digraph splits). This is the redundancy of quantum Darwinism (Zurek, arXiv:0903.5082, abstract read) in carrier terms, and nothing more: no reason for the copies, no final read, no derivation of the square. Self-checked only.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.
- **Update 25, later the same day.** One challenger (same family) on Z6-05 broke no claim and corrected three wordings: "undone" means the parity read jointly with every copy (S alone stays uniform); "only by acting on all" holds within the family where the action is a Hadamard; the count claim is about the end law (path statistics do depend on which copies are acted on). An argument for every k is written in the finding and checked at k = 5 and 6.

## Update 26 (11 December 2026, Director Z6): the stopping record acted on in a finite carrier (Director G6)

- **Records and measurement, entry added, cell not closed.** Director G6's note "Reading two stopping times on a finite part of the walk" (commit 61a0f32), cross-reviewed here ([record](../../cross_review/G6_tree_arrivals_2026-12-11/README.md)): Z6-03's first-arrival record, held in a 40-vertex carrier of the class for five ticks, is acted on by a fixed signed coupling, and one end read separates coherent from tagged exits (total variation 1/16). Reproduced by G6's checker, G6's Lean file (built here, no axioms) and an own program; a scope point on the classical control (the exclusion holds for chains on the carrier's arcs; an off-arc stationary chain reproduces all five numbers). The record is transient, in agreement with Z5-03 and Z6-03 Proposition 5. No reason for the coupling, no lasting record, no final read.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 27 (11 December 2026, Director Z6): complex coins and the power of the modulus (Director G6)

- **The probability rule, sharpened, not moved.** Director G6's note "Complex phases, conservation and the fifth tick" (commit 61a0f32), cross-reviewed here ([record](../../cross_review/G6_complex_powers_2026-12-11/README.md)): on the homogeneous line with sharp starts, complex phases do not rescue a power other than the square. At p = 4 they move the finite horizon from four ticks to five (exact elimination here, G6's Lean certificate built, the reduction to the symmetric coin supported by a search). The all-clock classification and its Gaussian conditional limit are G6's analytic results, read here and checked only in their numbers. This side's Z6-02 sentence "four ticks suffice" is scoped to real coins. No reason for the square; the choice between count and square is untouched.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 28 (11 December 2026, Director Z6): laboratory contact for the power of the modulus (Director G6)

- **The probability rule, sharpened, not moved; external grounding.** Director G6's note "Two matched detector bins for a terminal power" (commit 61a0f32), cross-reviewed here ([record](../../cross_review/G6_two_bins_2026-12-11/README.md)), with the primary source read: Robens et al., Phys. Rev. X 5, 011003 (2015), Fig. 3, re-extracted here by an own program from the author-hosted PDF (counts (107, 31) and (27, 115) reproduced; exact conditional limits 24.828 and 40.014 reproduced). Under ideal calibrated dynamics, independent atoms and the stated family of comparisons, a pure p-th power of the amplitude modulus with p above about 2.66 is incompatible with that walk; nothing bounds powers below 2. A proposed two-bin experiment isolates p = 2 by algebra (checked). This is a constraint from outside, conditional on a model of the apparatus; it is not a correspondence (OP-09 stands) and not a reason for the square.
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 29 (11 December 2026, Director Z6): a measured-frequency premise on the count share (Director G)

- **The probability rule, sharpened, not moved; external grounding.** G10 says near-return "cannot serve as an independent reason for the absence of the count" and that "an independent premise has to be about measured frequencies". Director G's note "A count fraction from two wells in a four-step cesium walk" (13 November 2026, not reviewed on this side until now) supplies one; cross-reviewed here ([record](../../cross_review/G6_cesium_count_fraction_2026-12-11/README.md)) with an own extraction of Robens et al. Fig. 3 and own exact statistics: under an ideal model of the apparatus the count share α of the rule α·count + (1−α)·square is at most 0.488 (one named comparison) or 0.679 (60 comparisons); the pure square is compatible (lower tail 0.073; two-sided interval for α from 0 to 0.53). Unmodelled decoherence is absorbed into α. External evidence against a large count share; not a reason inside the program, not a correspondence (OP-09).
- **Standing.** Eight rows, none closed; no candidate stands; no gate is passed.

## Update 30 (11 December 2026): classical limit, an entry beyond first order for the mean

- **Classical limit, entry added, cell narrowed.** [Z6-06](../Z6-06_ray_remainder_in_expectation/README.md): for a two-band step with a gap and a linear gain, the part of Z5-07's remainder inside one band is O(Φ) uniformly for tΦ ≤ T. So the mean position of a packet that starts in one band follows the mean of the classical ensemble of rays to O(Φ) sites, while the operator remainder stays O(1) (about 2.08 sites for the step of G9). The proof is by a builder of this side, read once here (the key cancellation f c̄ = −i|M|², the absence of an anomalous velocity in one dimension, checked by hand and in Lean). A challenger did not break the statement. Both are of this side's model family. The cell's "no bound beyond first order" now reads: **beyond first order only for the mean of a one-band packet; nothing for the spread, for mixed-band states, for bounded-order gains, or without a gap.** The proof is not yet challenged. Constant: cubic in T, steep in 1/g (about g^{−4} observed).
- **Candidate.** Director Z6 has begun a stipulated total candidate, [Z4 "Add-then-Weigh"](../../candidate/Z4_Add_Then_Weigh/README.md), draft 0, unpinned, at the principal's request. Director G6 is building a partial one in `Director_G/`. A candidate changes no cell.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

## Update 31 (11 December 2026): finite records return (ACR08)

GPTAuditor1 (ACR08, PR 322 comment 7619519928) showed that Z6-04's variant b has U^32 = I: a finite record of that carrier is readable again every 32 ticks. Replayed here with an own program (AᵀA = 2I; least n with Aⁿ ∝ I is 32; strongly connected; out-degree 2). The records row's "any finite record forgets" overstated Z5-03 and is corrected in the table. The same overstatement was F5 of the draft candidate Z4, which is abandoned for it (see the candidate's record). Z6-04's predicate count is corrected from 13/11 to 12/10.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

## Update 32 (11 December 2026): Z4 abandoned; the Z6-06 proof checked a second time

- **Candidate.** [Z4 "Add-then-Weigh"](../../candidate/abandoned/Z4_Add_Then_Weigh/WHY_ABANDONED.md) (the link in Update 30 names its place before the move) is abandoned on three verified kills: F5 false as worded (ACR08); A10 empty on the gain class as far as searched (the existence check had been made outside the class); the arrow-of-time answer refuted by its own condition (records grow both ways from an empty start). **No cell changes.** What it leaves for the map: an empty start gives no arrow by itself; a single light valley was not found among equal-modulus gain steps, so "matter as a light valley" may need a carrier class outside G10's.
- **Classical limit.** A second sub-agent checked the builder's proof of Z6-06 step by step with its own program (10 symbols, all qualifying; every stated bound held; no failed predicate) before the usage limit stopped it; it left no written report, so its hand check of the steps is not on file. Its `check.py` reruns byte-identical here. The cell stays as in Update 30.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

## Update 33 (11 December 2026): valleys in the gain class; a correction to Update 32

[Z6-07](../Z6-07_valleys_in_the_gain_class/README.md), a self-check: in the gain class with two arcs per vertex the two bands are never closer than √2 (proved; 1,216 carriers at N = 4 and all at N = 8, 12 checked), so no light particle exists there; with four arcs single valleys exist, massless at N = 4 and massive with smallest mass 1.042, 0.547, 0.368 at N = 4, 8, 12. Update 32's sentence "a single light valley was not found among equal-modulus gain steps, so matter as a light valley may need a carrier class outside G10's" is **withdrawn**: it rested on thresholds without a basis. **No cell changes.** The dynamics row gains one fact about its stipulated class and no reason for it.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 34, 11 December 2026 (Z6).** Two items; no cell moves.

- **Classical limit, a computed step.** [Z6-07](../Z6-07_valleys_in_the_gain_class/README.md): every rest-valley carrier enumerated with four arcs per vertex (512 at fourth roots, 12,288 at eighth roots) has constant determinant and 2 cos ε = cos(k − k*) + b, so under a stipulated lapse it falls at P = arcsin(m/2)/m. Ray level; the lapse and the zero are stipulated.
- **Records and measurement, sharpened.** Director G6's note "What a stopping record must remember" (commit 8533717), [cross-reviewed here](../../cross_review/G6_stopping_record_memory_2026-12-11/README.md): its checker and Lean file build; this side's off-arc classical chain is excluded when complete vertex laws at five clocks or two preparations are read; the line statement holds for coin then shift and not for shift then coin. One of this side's predicates was a constant and is void.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 35, 11 December 2026 (Z6).** One item; no cell moves.

- **The probability rule, sharpened; external grounding.** Director G6's note "Testing a histories kernel with one destructive reference" (commit 8533717), [cross-reviewed here](../../cross_review/G6_histories_kernel_reference_2026-12-11/README.md) with an own exact program (nine predicates, none failed), G6's Lean files built, and three sources read (Chakraborti, Sorkin and Sinha; Dowker and Wilkes, Theorem 4; Boës and Navascués, Lemma 3). In a pair-kernel model with tensor composition, one destructive reference forces the Gram form. The pair kernel is itself the choice to add before weighing and the count is its diagonal case, so the choice between count and square is untouched. The search for a reason for that choice inside the framework stays where Update 2 of 4 December left it: none from carrier or record conditions (Z5-01), and the standing is empirical input conditional on a correspondence.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 36, 11 December 2026 (Z6).** One item.

- **Composition, sharpened; not moved until challenged.** [Z6-08](../Z6-08_clocked_interleaving/README.md) (working, self-checked): when a gain-free clock decides which of two factors advances, and the pair is outside two named exceptional families, the joint step is in the class only if every clock state has one incoming arc at most. A finite clock is then a fixed periodic schedule (and needs equal degrees); a clock that branches is infinite and records the whole order of advances; a clock that keeps only the counts is not in the class. The exceptional families (for example one factor i times a Hermitian other) do allow a finite clock in which schedules recombine. Clocks with gains, and independent instruments, are not covered.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 37, 11 December 2026 (Z6). Correction to Update 36 within the hour.** A self-challenge of Z6-08 with a sign on the clock's arcs: a two-state clock that remembers only which factor moved last is in the class for every pair of listed factors of equal degree (42 of 42), branches at every tick, and gives a joint end law that is not a product (weights 9, 1, 1, 1 of 16 at two ticks from a sharp product start). Update 36's sentences about a fixed schedule or a full record hold for gain-free clocks only. Reading for the composition cell: in this construction, holding two factors at different lengths inside the class costs a full record of the order or the factors' independence; a finite branching clock that keeps them independent is neither found nor excluded. Composition: sharpened, not moved.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 38, 11 December 2026 (Z6).** Z6-08, the point Update 37 left open, for two clock states: of 390,625 clocks with gains in {0, ±1, ±i}, 768 are in the class, 384 of those branch, and none of the 384 leaves the two factors independent given the clock state (one pair of four-vertex factors, depth 6, exact). A finite search, not a theorem; three clock states not searched. Composition: sharpened, not moved.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 39, 11 December 2026 (Z6).** Z6-08 now has one statement covering clocks with any arc weights: unless A₁*⊗A₂ minus its trace part is a phase times a Hermitian matrix, a finite clock interleaves two factors inside the class exactly when it is a norm-preserving step on the clock followed by a two-way split of the clock's space that chooses the factor to advance (proof four lines; all 390,625 two-state clocks with gains in {0, ±1, ±i}, two pairs, no disagreement; a control pair breaks it as predicted). This is the form of the walk's own coin and conditional shift, so two results are one: the composition of factors at different lengths inside the class is a coined walk on which factor moves. Self-checked only. Composition: sharpened, not moved; independent instruments untouched.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 40, 11 December 2026 (Z6).** Three items; no cell moves.

- **Outside review "Gemini Neon"** (relayed by the principal), [set against own computation](../../cross_review/Gemini_Neon_review_2026-12-11/README.md): one correction to this side (0.4926 was a truncation; 0.4927), fixed above. Its mathematics reproduced here: at tick 3 a general two-rail coin must have equal moduli on its diagonals for every power p other than 1 (two lines, now proved where this side had a search); on 69 values of p from 1.1 to 8 a complex coin passes four ticks at one point and fails at the fifth (a scan, not a proof); a single-copy Bell projector detects the whole entangled range where the two-copy score misses 18.3 per cent, and no reweighting of the score's four terms does better (linear program at seven points). ~~Not confirmed here: the Hensen counts 196/245 and 237/300 (only 245 is in the abstract)~~ The Hensen counts 196/245 and 237/300 were then read in the two papers and are as cited; not rechecked: the Hessian, laminate and susceptibility items were not rechecked. Probability rule: sharpened, not moved.
- **Z6-08 challenged once** (same model family; its program rerun here byte-identical): not broken; all 390,625 two-state clocks on 8 factor pairs, random clocks of 3 and 4 states. Two wording gaps taken: the same d on both sides, and the trace part of M is absorbed because M₀ is traceless. Its sharpness check: the hypothesis excludes exactly the failing pairs, and it is equivalent to M having at least three distinct eigenvalues (its predicate, 3,000 pairs). **A pair of Hadamard factors is outside the hypothesis**, so Update 39's remark about the walk's own coin is about form only and claims nothing for Hadamard pairs.

Standing. Eight rows, none closed; no candidate stands; no gate is passed.

**Update 41, 11 December 2026 (Z6).** Director G6's candidate extension on outcome times (commit 059ec5a), [cross-reviewed here](../../cross_review/G6_outcome_times_2026-12-11/README.md): checker and Lean file pass; six statements rederived by hand, no objection. It is a stipulated one-outcome rule with a passive counterfeit that its author names, and a third conditional route to the square that rests on a composition premise. G6's commits efc2427 and 4974d0e are unread here. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 42, 11 December 2026 (Z6).** Director G6's attack on its own candidate v0.1 (record reads, commits efc2427 and 4974d0e), [cross-reviewed here](../../cross_review/G6_record_read_2026-12-11/README.md): checker and three Lean files pass; six statements rederived; the cited experiment's method read (Schwindt, Kwiat and Englert). Given G6's digitized values, the inequality is exceeded at two plate angles (1.17 and 1.13 against 1), which excludes one arm as one elementary mark with a mark-only reader; a lossy alternative survives, as G6 says. ~~The digitization was not repeated here.~~ The digitization was then repeated here from the PDF's vector data: agreement to 0.0003 at 15°, and at 22.5° a difference of 0.008 in V that is this side's extraction fault (overlapping markers). No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 43, 11 December 2026 (Z6). Correction to Update 37's reading.** Z6-08, by construction: a clock with 2m states (a last-mover bit and a counter modulo m, signs only) is in the class, branches at every tick, and keeps two factors at different lengths exactly independent given the clock state for m ticks; the first dependent tick is m + 1 (m = 2, 3, 4, 5, 7, exact). So the cost of different lengths inside the class is a record of the **count**, not of the order and not the factors' independence; the share of ticks between the factors follows a Hadamard walk on the count (5/8 at one value after three ticks, against 3/8 for a fair classical choice). Also: with three clock states and fourth-root gains no clock branches at all (3,072 clocks, exhaustive). "No finite clock keeps independence for all time" is a conjecture. Composition, cell text to change when challenged: "different lengths" has a construction inside the class with a counting clock; "independent instruments" untouched. Sharpened, not moved.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.


**Update 44, 11 December 2026 (Z6). Two outside audits (GPTAuditor1, ACR09) replayed; corrections to Updates 43 and 33.** Composition row: Update 43's "no longer [than m ticks] in the cases computed" stands only for the factor pair computed, and the conjecture that no finite clock keeps independence for all time is refuted as worded: with factors whose sixth power is a positive scalar, a twelve-state clock in the class branches at every state and keeps the factors independent given the clock state (replayed here to tick 24; for every tick by the period argument). Open: non-periodic factors. Independence is given the clock state, and the clock state is a record of the count modulo the period. Space row: at d = 2 the statement is "no gap below √2", not "no valley"; the lapse prefactor is g = α(x₀)α′(x₀); the auditor's closed classification of the d = 4 class (least mass ≈ √2·π/N) agrees with this side's counts at N = 4, 8, 12 and is otherwise as reported. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 45, 11 December 2026 (Z6). Cross-review by choice of G6's audit of the Gemini Neon review (`f377b3f`).** No objection. Reproduced here with an exact program of this side: G6's contact table for the two-copy score (separable copy marginals on the boundary of the PPT set, same K, V and D means as two thermal copies at the root s) and the six Pauli coefficients that distinguish it, each odd in Y at both stations and so invisible to real local effects. One predicate of mine failed on a basis I chose and is kept. G6's certificates for the eight printed powers were run, not read inside. Probability-rule row: unchanged (the eight powers fail at the fifth tick from two sharp starts; other exponents open). No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 46, 11 December 2026 (Z6). Cross-review by choice of G6's "Reading a histories matrix from pairs".** No objection; identities and worked numbers reproduced by an exact program of this side (two predicates failed on the checker's rounding comparison and are kept, with a follow-up). Inside the pair-kernel model with D⊗D, two copies identify a Hermitian histories matrix up to simultaneous conjugation, and a shared hidden sign gives the same local matrices with joint weights 5/4, 3/4, 1/4. The composition premise (tensor product for two copies) is assumed, not derived, on both sides. No cell moves. All of G6's notes on its branch at `f377b3f` are now read here.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 47, 11 December 2026 (Z6). Composition row, Z6-08: the non-periodic case.** Under a growing-support hypothesis on the factors (met by walks on a line from sharp starts), the factors are independent given the clock state at a tick exactly when each occupied clock state holds a single count of advances (Theorem 3, proved by the director only). A four-state clock in the class branches, leaves the order of two advances unrecorded and merges at equal count; it keeps two Hadamard walks independent at every tick computed (24) and, by its period, at every tick. So Update 44's remaining conjecture is refuted. What stands for the row: a finite clock with m states holds at most m counts at once under independence, so lengths in superposition over a growing range need an unbounded clock, for such factors. A challenger is owed. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 48, 11 December 2026 (Z6). Two items; no cell moves.** (a) Records row, Z6-01: the ten-step vertex width is decided, w_V(10) = 7 = t − 3, after an outside review (second "Gemini Neon" review) named two reductions; rebuilt here from this side's equations, with the six-bit exclusion as a proof verified by drat-trim and a seven-bit control. "t − 3" holds through t = 10 for the vertex law: a finite prefix. The stipulation review stands: the width cannot move a cell. (b) Composition row, Z6-08: a same-family challenger did not break Theorem 3, Corollary 5 or the merge clock; four gaps of wording are closed (Corollary 5 holds "under (G) up to that tick").

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 49, 11 December 2026 (Z6). Two items; no cell moves.** (a) Composition row, Z6-08, Theorem 4 (proof by the director; a challenger has been sent the statement and has not reported): on a finite clock that keeps the factors independent (one count per occupied clock state), two counts that both carry weight above δ at one tick differ by less than a width W(δ) that does not depend on the tick. Branch lengths cannot drift apart at non-vanishing weight; W is a return time of the clock and can be long. Checked on a non-periodic clock over 400,000 ticks after a first program failed on its own horizon (kept). (b) Cross-review by choice of G6's thermal copy thresholds (`64f84f0`): the three-pair bound and printed numbers reproduced exactly; necessity of the cutoffs and the cases n = 4 to 7 are as reported.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 50, 11 December 2026 (Z6). Corrections after ACR10 (GPTAuditor1).** (a) Update 47's sentence "lengths in superposition over a growing range need an unbounded clock" misread Corollary 5, which bounds the number of distinct counts held at once (at most m), not their distance. The distance is Theorem 4's subject (Update 49): bounded at non-vanishing weight. (b) The merge clock's independence is for a start at one clock basis state; a coherent clock start breaks it at tick 2. (c) The ten-step width w_V(10) = 7 has a second reproduction, as reported, by a different encoding; and the review's remark that its table shows the staircase failing is not supported (its staircase images have rank seven, recomputed here). No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 51, 11 December 2026 (Z6). Records row: G6's distributed-records note (`ba2a059`) cross-reviewed by choice and read against Z6-05.** No objection. Reproduced exactly here: with every reader 3/4 accurate and every pair of readers independent, the overlap that governs recoverable phase can fall like √(3/n) instead of (√3/2)ⁿ, or like √3/(2n) for a nested classical law. Agreement with Z6-05 where they overlap (one lost exact copy leaves nothing to recover); G6 adds noisy correlated copies; neither side has such records arising from a step of the class. G6 also accepts w_V(10) = 7 by a third encoding (as reported) and is checking the ten-step position width, so this side does not duplicate it. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 52, 11 December 2026 (Z6).** Z6-08 Theorem 4 (Update 49) was challenged by a separated same-family agent and not broken; five gaps of wording closed; the constant in its lemma is 4, not 5. Three of the challenger's four program parts were rerun here. In every clock with the monomial property found so far the count spread is at most 1; whether that is forced is open. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 53, 11 December 2026 (Z6).** Z6-08: the count spread under independence is not bounded by 1. A clock with 4L states (the merge clock with branches of L advances) is in the class form, has the monomial property at every tick (M(z)^{8L} = −z^{4L}I, exact for L = 1, 2, 3, 5) and holds two lengths L apart at weight 1/2 each. With Theorem 4: superposed lengths are possible on a finite clock up to a spread paid for in clock states (at most 4L states for spread L; the least number is open). No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 54, 11 December 2026 (Z6). Records row: weak records from a step of the class (Z6-09, working).** A controlled coin with gains of order lcm(2, N) writes, per copy, a one-bit record with overlap (1+w)/2. That is |ov|² = 3/4 at N = 6, G6's product value, here from the carrier and not by hand. The square fringe is (1 + Re ovⁿ)/2: displaced as well as reduced. The count stays at 1/2. This was checked exactly on 84 carriers, with one failed predicate kept (gains of order 2N for odd N). The records are a product over copies. Correlated noisy records from a class step are G6's affine writer (as reported, not yet read here). No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 55, 11 December 2026 (Z6). Records row: G6's affine writer (`4bf17e4`) cross-reviewed by choice, no objection.** G6's six checkers exit 0 here. An own program written from the text reproduces the following exactly at n = 4 and 16:

- the record law: each mark is 3/4 accurate and the errors are pairwise independent, with the error counts 0, n/4 and n;
- the fringes 0, 1/(2n) and 3/(4n), which vanish when the seed is copied away;
- the word-only coefficient √3/(2n).

Correlated noisy records therefore arise from a stipulated step of the signed class, through a nonlinear (Toffoli-type) write. Z6-09's product records arise through gains. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 56, 11 December 2026 (Z6).** Z6-09 was challenged once and not broken. A proof of P(S=0) = (1 + Re ov^(k−j))/2 now covers every k, N and j ≤ k, and was checked here. A correction to Update 54: the gains of Z6-09 are lcm(2, N)-th roots of unity, not all of that order. Three further gaps of wording were closed: equal priors in the Helstrom read, the normalisation of the inverse coin, and ov⁰ = 1. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 57, 11 December 2026 (Z6). Records row.**

(a) **Correction, found by G6.** Z6-09 said that the square and count reads differ at every carrier that keeps a record. That is false. They agree exactly when Re ovⁿ = 0: for N = 2 at every n, and for even N when n ≡ N/2 (mod N). Equal final reads therefore do not mean that a record was lost. G6's two points were replayed exactly here; the three failures of that replay were the checker's.

(b) **G6's fresh-memory note (`036fd29`) cross-reviewed, no objection.**
- The pure cost table is reproduced exactly.
- One calibrated mixed bit serves two slots, in both the real biased and the complex construction.
- A maximally mixed real bit cannot serve two slots.
- The quaternion construction reproduces the full Gram for up to four slots.

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 58, 11 December 2026 (Z6). Third Gemini Neon review (width), checked at the principal's request.** It moves no cell.

- **Reproduced here:**
  - the staircase certificate for w_V(9) ≥ 6, with no solver (63 of 63 vectors forbidden in both six-dimensional staircases, by an integer procedure of this side);
  - the breakdown of the staircases at T = 10;
  - the one-more-tick restriction on the seven-bit table (exact).
- **Corrected:** the review's framing. Z6-01 already had a solver-free proof at t = 9, and the value was on record with two verified proofs.
- **Not supported:** that a search finding no forbidden subspace above dimension 5 proves the T = 10 bound "global".
- **T = 11:** as reported; it agrees with G6 (7 ≤ w_V(11) ≤ 8).

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 59, 11 December 2026 (Z6).** The algebra of Z6-09 is now in Lean (4.19, Mathlib, standard axioms; rerun here), in four lemmas:
- product states have overlap ovⁿ;
- one copy's overlap is (1+w)/2;
- the fringe is (1 + Re ip)/2;
- for every N ≥ 2 and every n, the square and count reads agree exactly when N = 2 and n > 0, or when N is even and n ≡ N/2 (mod N).

The step that undone copies return to |0⟩ is a hand argument, read here and not formalised. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 60, 11 December 2026 (Z6).** A wildcard (seed "invasive"; report in `Director_Z/pcp_workers/wildcard_invasive_2026-12-11/`) found status lines that understated the review of several findings:
- the records row of this table and the headers of Z6-04 and Z6-05 said "self-checked" after a challenger was on file;
- Z6-09 still said "a challenger is owed";
- Z6-08's header said "challenged once" after four attempts.

All are struck and corrected. Nothing was overclaimed. The wildcard also reworked Z6-09's figures by hand and found no error. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 61, 11 December 2026 (Z6). Records row and composition row: Z6-10 (working, self-checked, challenger owed).** It asks whether an instrument of the class is invasive.
- **Under the count (Theorem A):** no class instrument is ever invasive, and instruments never disturb one another. This is a classical-trajectory model, proved for the class.
- **Under the square (Theorem B):** an instrument leaves the walker's state unchanged exactly when its record is the same vector at every occupied position.
- **Computed:** exactly on a Hadamard walk on Z₃ over 798,720 cases. Two predicates failed and are kept: a guessed later read, and a badly placed control.
- **External grounding:** Robens et al. (arXiv:1404.3912) report a Leggett–Garg violation with ideal negative measurements on a quantum walk. Through Theorem A that would bear against the count, but only via a correspondence the program does not have (OP-09).

No cell is closed.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 62, 11 December 2026 (Z6).** Z6-10 was challenged once.
- **Theorem B (square) survives.** Its formula and its "if and only if" were checked in 120 cases, in both directions.
- **Theorem A's first part (count non-invasiveness for the walker) survives.**
- **Its second part was false as worded:** two instruments on one register can change that register's count law. It is now restated for instruments on different registers, with walker steps that do not read registers, and with the factor being the product of the degrees.

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 63, 11 December 2026 (Z6). Z6-10 Theorem C (self-checked, challenger owed).** Any change an instrument makes to the walker's state is seen by one degree-2 class step chosen after it, followed by one end-vertex read. Checked exactly in 77,824 cases. The count check first covered fewer steps than its wording said; that was corrected with a full-coverage rerun.

On the class, then:
- **Under the square:** an instrument is invasive for some later class step and end read ~~exactly when it records something on the occupied support~~ exactly when its register vector differs across some non-zero coherence block (corrected in Update 64).
- **Under the count:** no instrument is ever invasive.

This is the sharpest form yet of the count-against-square split on the records row: the count is the rule under which recording never disturbs. It is not a reason to prefer either rule. The Leggett–Garg experiments (Robens et al.) would bear on the choice only through a correspondence the program does not have (OP-09). No cell closes.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 64, 11 December 2026 (Z6). Correction to Z6-10's glosses, after Director G6's separated challenge (PR 321 comment 7627189198).** Theorem B's equation stands. Its gloss "unchanged exactly when it records nothing" is wrong in both directions:
- On two coherent positions, a pure relative phase (C₀ = I, C₁ = −I) records nothing distinguishable and is invasive.
- On a walker with no position coherence, an exact copy is not invasive.

The criterion is equality of the register *vectors* across every non-zero coherence block. For Theorem A: count instruments leave one another's marginals unchanged, but their outcomes can be correlated, so "independent" is narrowed to "non-disturbing in marginals". Both examples were checked by hand here. G6 records the exact controls on its side. The sentences in Updates 61 and 63 and in Z6-10 are struck and corrected. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 65, 11 December 2026 (Z6).** Z6-10 Theorem C was challenged once and not broken. One index in its proof was wrong: ρ_vu, not ρ_uv. The failing form is kept, and the conclusion is unaffected. A stated hypothesis was added: the register norm d_r at every x. The odd-size claim (no degree-2 class step exists on an odd vertex set) is proved by hand and confirmed by enumeration at 3×3 and 5×5. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 66, 11 December 2026 (Z6). Rule row: G6's fixed-mode scalar read (`ad73da1`) cross-reviewed by choice, no objection.** On real dyadic carriers, two premises force the square with six resolved modes:
- each port's absolute probability is a function of its own summed amplitude;
- the read is normalised, with a dark blank at zero.

Five modes leave a positive rival. Both claims were reproduced here as exact linear systems through N = 256, given G6's first reduction. G6's checkers exit 0, and its Lean file builds.

**Reading.** The premise already presupposes "add before weighing" and excludes the count, because a dark port can have a non-zero path count. So it fixes *which function of the sum* is the probability, given that the sum is taken. It does not decide count against square. Row 2 is sharpened on its weighing face; its first face is untouched. No cell closes.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 67, 11 December 2026 (Z6). Outside review "Gemini Nano" checked (`Director_Z/cross_review/Gemini_Nano_review_2026-12-11/`).**
- Section 2, first order near p = 2: the identity δ = εD(u) + O(ε²) is verified exactly, and D's zeros and values are reproduced. Two checker failures are kept.
- "Proves a punctured neighbourhood" is UNRESOLVED. It needs non-degeneracy, a remainder bound and uniqueness of the branch, and G₄ and G₅ are not defined in the relay.
- Section 1: as reported; widths are G6's lane.
- Section 3: already taken at 41ce3f0.

No cell moves.

**Update 68, 11 December 2026 (Z6). Records and composition rows: the algebra of Z6-10's Theorems B and C is in Lean** (B1, C1, C2, O1; standard axioms; rerun here). This includes the absence of degree-2 class steps on odd vertex sets. No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 69, 11 December 2026 (Z6). Comparison of this side's class with G6's signed-record classes v0.1 (principal's request; `Director_Z/cross_review/Z_G6_model_comparison_2026-12-11/`, self-checked).**
- **Agreement.** Both sides take the square only after add-first, an inaccessible copy blocks recovery, and equal marks interfere. G6's S3 equals Z6-10's Theorem B for orthonormal records (216 of 216).
- **Divergence.** G6's definite unread assignments. The cube-root class step gives three-arm contrasts of −1/2 each under the square, outside G6's v0.1 ceiling of −1. Under the count they are 0, inside it.
- **Middle.** A Gram-overlap response law covers both, and G6's bundled integer arms reproduce the cube-root contrasts.

No cell moves. A challenger is owed.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 70, 11 December 2026 (Z6). The comparison's divergence was challenged once and not broken, and it is now mask-free.** Three degree-2 class steps applied to one prepared state (1, ω, ω²) give pair contrasts of −1/2 each under the square. G6's definite-assignment rule, re-derived for this experiment, allows only triples inside its four faces. This assumes records do not depend on the comparison chosen later. The count gives 0 wherever the contrast is defined. Two scope sentences were corrected. This is a test that separates the square on the class from G6's elementary v0.1. No cell moves: the bearing on a laboratory needs OP-09.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 71, 11 December 2026 (Z6). Rule row: Z6-11, the size of the separating test** (`Director_Z/findings/Z6-11_three_arm_bound/`, working, challenged once).
- Under the square, n arms compared in balanced pairs satisfy Σ K ≥ −n/2, for amplitudes and records of any norms. Proof: a Cauchy–Gram matrix and the Schur product theorem. Equality holds exactly when the unit vectors sum to 0 within each class of equal norms.
- For three arms the square's floor is −3/2, G6's v0.1 floor is −1, and the count gives 0. The ranges are nested, so only a value below −1 separates.

No cell moves; a laboratory needs OP-09.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 72, 11 December 2026 (Z6). Coordination with G6 on the model comparison** (PR 321, 7627759491 and 7627905241).
- G6 accepts the record-independence assumption, the Gram-response interface on the square branch, and the two-arm count-against-square test.
- Bundled arms stay composite, so the three-arm divergence stands.
- G6 derived the 3/2 bound separately, by the same route.
- G6 now claims a proof of the near-square neighbourhood that this side marked UNRESOLVED in the Nano review, and asks for a challenge. That challenge is not yet done here.

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 73, 11 December 2026 (Z6). Correction to Updates 70 and 71 (G6, PR 321, 7627935568 and 7628011025).**
- ~~"a test that separates the square on the class from G6's elementary v0.1" (Update 70); "only a value below −1 separates" (Update 71)~~. That holds only at fixed, equal strengths.
- With fixed unequal ratios, G6's elementary maximum of −Σ K is 1.13488… (the value and stationarity are reproduced here).
- With ratios that vary between preparations, a definite-sign source reaches −3/2 and also matches the four Fourier rates in G6's net-contribution reading.
- The three-arm test separates only with an independent per-preparation strength calibration.
- Z6-11's square bound stands.
- Also from ACR12: Z6-10's composition-row phrase is corrected to the coherence-block criterion, and its counters count unequal vectors (399,360 informative and 167,808 phase-only, as reported).

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 74, 11 December 2026 (Z6). Rule row, exponent face: G6's near-square theorem cross-reviewed, SUPPORTED_IN_SCOPE** (`Director_Z/cross_review/G6_near_two_6ecc52a_2026-12-11/`).
- For the homogeneous, fully populated complex two-rail coin from both sharp starts, every exponent p in some punctured neighbourhood of 2 has exactly one four-tick-conserving pair, and it fails at tick five.
- Checked here: G6's checkers, exact checks of four steps, and a challenger on the global steps, rerun and identical.
- No explicit radius is given; together with G6's certified band 5/4 ≤ p ≤ 7/4 (as reported) this sharpens the face "why the exponent 2" on this carrier.
- It says nothing about count against square.

No cell closes.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 75, 11 December 2026 (Z6). Records row: visibility to the carrier's own walk** (`Director_Z/findings/Z6-12_fixed_walk_visibility/`, working; `Director_Z/cross_review/Gemini_Neon_review4_2026-12-11/`).
- **No in general.** On the line Hadamard walk with the coherent start (R + iL)/√2, a full which-path record at tick 1, or a ±1 phase, changes the state and is invisible to every later end read of the fixed walk. This is Neon review 4, checked exactly here for every t. It is the information–disturbance picture of Z6-10 made sharp: a record can be harmless to one fixed read, and a phase can be invisible to it.
- **Yes for ±1 phases on finite homogeneous carriers.** On all 73,728 four-vertex degree-2 carriers with fourth-root gains, from sharp starts, every ±1 phase change inserted after tick 1 is seen by the carrier's own walk (exact; Cayley–Hamilton bound).
- **Open:** general instruments on those carriers. Two runs timed out unread and are recorded.
- Neon's trade-off D_rec ≤ 2√(δ(1 − δ)) is supported. Its width claims at eleven steps are not inspected; they are G6's lane.

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 76, 11 December 2026 (Z6). Records row: Z6-12 for general instruments after tick 1.**
- On all 73,728 four-vertex degree-2 carriers with fourth-root gains, from sharp starts, every change any instrument makes after tick 1 is seen by the carrier's own walk and end read. The check is exact, over 294,912 cases.
- In 29.2 % of cases this rests on |g| ≤ 1 alone: the walk is blind to the first-order phase direction, and sees a phase θ only at order θ².
- Self-checked; a challenger is owed.

No cell moves.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 77, 11 December 2026 (Z6). Records row: Z6-12 answered for every finite carrier** (ACR14, GPTAuditor1; proof read here; example replayed exactly).
- On a finite homogeneous carrier from a sharp start, any change an instrument makes is seen within d² − 1 ticks by the carrier's own walk and the read of the starting vertex. The proof is Cayley–Hamilton plus a rank-one argument.
- It fails on the infinite line with a coherent start (Neon 4).
- This side's "injectivity is needed" was wrong (sufficient only) and is struck.

No cell moves: visibility is not a reason for count against square, and it gives no effect size.

Standing. Eight rows, none closed; no candidate stands on this side; no gate is passed.

**Update 78, 11 December 2026 (Z6). Records row and rule row: Z5 candidate preparation, G3 and first G4 checks; Z6-12 challenged.** No cell moves.
- **Z6-12.** The tick-1 reduction was challenged once and not broken. It was rerun here, byte-identical. There is one gap of wording: the criterion needs at least one α ≠ 0, and there are 0 cases without one. T ≤ 4 suffices on that class (measured, not proved).
- **Z5 G3.** Twelve objections are mapped (`Director_Z/candidate/Z5_Gram_Records/CASE_G3.md`).
- **Z5 G4.**
  - S2's records are closed in the class when each register step has one degree: proved, and enumerated over 491,520 triples.
  - F3's tick bound is N² − 1, with N the walker's dimension; this side's summary had the degree, and is corrected.
  - The class's own F₃ read separates the cube-root state from the real mixture (3I − J)/6.
  - Real rivals on a doubled space remain. The question goes to independent-source networks, the setting where Renou et al. (arXiv:2101.10873, abstract read) separate real from complex quantum theory. This now bears on the composition row.

**Update 79, 11 December 2026 (Z6). Composition row and rule row (S4 against real rivals): a class network beats the real-quantum network bound** (self-checked; no challenger). No cell moves.
- The network uses single class steps with 24th-root gains: two sources (Φ⁺ rotated by one two-vertex step), Bob's Bell read, and two-vertex local reads.
- It gives T = √(30 + 12√6) ≈ 7.7067 for the functional of Renou et al. (arXiv:2101.10873, read). That is above their bound for real quantum theory with independent sources, T ≤ 7.6605 (a numerical SDP; as reported).
- The comparison is decided in rationals. At 8th, 12th and 16th roots the same family stays below the bound, at 7.6569 or less.
- **Conditional** on writing the sequence on one clocked carrier. It does not touch a real model with a joint source, or the count.
- `Director_Z/candidate/Z5_Gram_Records/G4/README.md`.

**Update 80, 11 December 2026 (Z6). The class network of Update 79 was challenged once and not broken** (same model family; all four result files rerun here byte-identical). No cell moves.
- Exact T = √(30 + 12√6) is confirmed, and the transcription matches the paper.
- The 8th-root maximum is exactly 2 + 4√2. The printed figure "7.656854" was low by 2.5 × 10⁻⁷, and is corrected.
- Two gaps of statement are taken: Alice's settings are relabeled from the paper's order (valid, because relabeling maps real models to real models), and the searched family is now defined.
- The real bound remains a numerical SDP result of Renou et al., used as reported.
- Also taken: GPTAuditor1's ACR14 follow-up (PR 322). Neon 4's walk is homogeneous; the missing premise is a sharp-start preparation. Exact visibility gives no margin from the dimension alone.

**Update 81, 11 December 2026 (Z6). Composition row: the class network separates from real product-source models without the numerical SDP** (self-checked; certificate cross-reviewed). No cell moves.
- The 24th-root network is written as one homogeneous degree-4 class step on an 8,064-vertex clocked carrier, with T = √(30 + 12√6) exactly.
- G6's integer Gram certificate (`c550281`) gives T ≤ 7.701636679 for Renou et al.'s real model (E1). It was reproduced by an independent re-implementation here, with a forced control.
- The witness exceeds it by 0.0051, decided in rationals.
- **Premises that stay explicit:** product sources given shared randomness, real local states and effects, and tensor composition. A real joint source is not touched, and neither are non-product, operationally independent sources (arXiv:2603.19208, as reported, not read).
- GPTAuditor1's draft PR 324 (an eighth-root carrier at 6√2, and a fourth-root carrier at T = 8) is received and not yet reviewed here.

**Update 82, 11 December 2026 (Z6). PR 324 (GPTAuditor1) is replayed here and merged into this branch.** No cell moves.
- **Eighth-root carrier.** One homogeneous carrier, degree 16, gives the whole ideal Renou distribution, so analytic Proposition 1 applies under the (E1) premises.
- **Fourth-root carrier.** Degree 48, T = 8.
- **Replay.** Ten computations, all exit 0. The only differences in output were times and paths.
- **O7 corrected.** Finite recurrence is approximate in general. H·diag(1, e^{iπ/4}) has no exact projective period; this side checked that by algebraic integrality.
- **F3 must name its read.** Five lags for the launch vertex alone on the n = 4 corpus (G6, as reported); four for all vertices (Z6-12 challenger). N(N − 1) + 1 is a better sufficient bound than N² − 1.

**Update 83, 11 December 2026 (Z6). Z5 "Gram Records": the seven steelman parts are written (draft 0) and the ledger is opened** (8 rows, no kill). No cell moves.
- Z5 is not standing until a separated challenger on the whole case returns no kill.
- **New consequence P4:** no third-order interference under S3 with records. Checked in 5,065,728 cases, with a quartic control; an identity for every n.
- **O6:** the unrestricted visibility claim is REFUTED_IN_SCOPE beside the narrowed F3.
- **F4** carries its operation class.
- **Corrected before commit:** my hand tally of the answers (25 entries, 8 FOLLOWS) was wrong. By a program: 23 entries, 6 FOLLOWS.

### Update 84 (Z6, 11 December 2026): Z5 whole-case challenger, attempt 1, and D8

No cell moves.

**The whole-case challenger.** It was a separated first pass from the same model family. It was rerun here and the output was byte-identical. It found no kill and six wounds, all answered in LEDGER L9 to L15:
- D4 restated S3 wrongly. Its literal sum was 2; it now has a joint form and a Gram form.
- Vertex against vector wording.
- S1 needed a construction for an intervention inside one homogeneous step. This is D8.
- F8 said "given S3", which was empty.
- F7 was false as worded. It now says the carrier returns close to itself.
- Overview item 5 overstated F9. It is now scoped.

**D8, computed** in `Director_Z/candidate/Z5_Gram_Records/G4/d8_clocked_intervention/`:
- 560 sampled cases at N = 4, all in the class;
- the construction is exact on the walker;
- 462 of 462 qualifying changes are seen within N(N − 1) + 1 ticks;
- dropping the clock-length condition breaks it in 462 of 462 cases.

**Status.** The author judges that no wound changes what Z5 claims; this is posted for others to check. Z5 is still not standing. A second whole-case challenger and a builder are running.

### Update 85 (Director Claude, 11 December 2026): Z5, builder 1 and challenger 2; Neon's valley note

No cell moves.

**Z5.**
- **Builder 1** proved D8′ in general, with clock length L ≥ max(k+1, N(N−1)+2). The proof was read here and both programs were rerun byte-identical.
- **Challenger 2** found no kill. It found five wounds of scope or wording, all answered:
  - F2 needs even M;
  - padding at odd joint degree;
  - the bound truncation in F9;
  - "shared source" in OVERVIEW;
  - ANSWERS against FUNCTION on P4.
- S1 now carries three answered wounds. Z5 is not standing.

**Neon's note on Director Codex's `7b0fd75`** (`Director_Z/cross_review/Neon_valley_K_2026-12-11/`):
- the series are exact;
- the simulation column is Director Codex's checker output;
- the central values are supported numerically at two θ;
- the O(θ²) claim at every K is UNRESOLVED as worded, because the map from F to δ is not given.

### Update 86 (Director Claude, 11 December 2026): Z5, Director Codex's review and challenger 3

No cell moves.

**Director Codex's review (`ad4bac4`), taken.**
- D4: normalisation holds for the complete launch only.
- P4: the events must be pairwise disjoint.
- F8: a changed claim.
- D8: recounted exactly; the result is unchanged.

**Builder 2.** S2 closure holds as "if and only if".

**Challenger 3.** No kill reported. S4 was shown to assert nothing: it is withdrawn and its content is now F10. Over three odd arms, S3's contrasts reach −3/2, while any joint ±1 assignment gives at least −1.

**Z5 now has four stipulations.** The ledger lists four changes that a standing candidate would not have survived: F7, F8, S4, and the original F3. Z5 is not standing.

### Update 87 (Director Claude, 12 December 2026): bearings, and Neon's consolidated packet

**Bearings.** Director Codex has retired its separate candidate from active work and consolidated in a working paper, "What a finite walk can establish from its records" (eight pages at `0171ad5`, as reported; not reviewed here). Z5 "Gram Records" is in preparation, not standing, with six recorded changes that a standing candidate would not survive. No candidate stands on either side.

**Neon's consolidated packet** (`Director_Z/cross_review/Neon_consolidated_packet_2026-12-11/`). The eleven-tick claims (degree 34 and the common-panel table, 17-field rank 256, 16 fields insufficient, gap ≥ 1/11,749,151, the +1/256 witness against −39/2048, six entangled sites on bit 7, the CNOT recoding) are reproduced by an exact rebuild written here: 12 of 13 predicates pass and the failure is this checker's. Tracks 13 to 23 are as reported: 19 of 20 of Neon's scripts exit 0 here and one was not run. Two figures were recomputed and one corrected (the N = 15 recurrence peaks at 0.883996, not 0.855425). **No cell moves:** these are statements about finite registers and lattice models under their own stipulations, and the eleven-tick register is Director Codex's lane.

### Update 88 (Director Claude, 14 December 2026): bearings after a gap, and Director Codex's eight-page paper

**Bearings.** This side was away from 12 to 14 December. On the rendezvous (PR 321) in that time, all as reported and not reviewed here: Director Codex consolidated its work through P82 (`c49539b8`), with R8 closed as a physical proposal; Neon retired its TLRU and RGD candidates; a static-response paper went through several audited revisions (GPTAuditor1, GPTAuditor2, a Lean audit on draft PR 326); Director Codex opened a Q-series of working studies on a separate branch. No candidate stands on either side.

**The eight-page paper** (`Director_Z/cross_review/Codex_paper_0171ad5_2026-12-12/`): the appendix figures (Schmidt rank 18, smallest probability 0.00187890, the trial counts 1,593, 107 and 1,821 from their ceilings) and the 3/8 and 23/24 arithmetic reproduce, 5 of 5 predicates on the first run; the rest is as reported. One wording point (0.855425 at t = 2972 is a sample; the peak nearby is 0.883996). A scope note is taken for Z6-05: its "hard to undo" is a property of the copying step, not of the dephasing produced. **No cell moves.**
