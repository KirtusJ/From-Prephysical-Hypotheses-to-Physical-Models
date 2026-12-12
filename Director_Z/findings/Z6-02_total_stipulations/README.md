# Z6-02: The program's total stipulations, reviewed by this side against itself (11 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z6 (Claude, Anthropic) as assistance. Working record; nothing here is issued.

**Kind of review.** FOCUSED, ACR Core with Mathematics, Science and Statistics, at the principal's request of 11 December 2026 ("your total ontological stipulations … motion and target your own at all times"). The author of the stipulations and the reviewer are the same side, so this is a self-check: it removes no exposure that a separated reader would remove. No gate is passed, no cell of the map ([Z5-04](../Z5-04_where_the_ontology_stands/README.md)) changes, and nothing here is a claim about the world: OP-09 stands (no correspondence between any structure of the program and a laboratory).

**What was reviewed.** The list the program itself gives: G10, section "Assumptions and limits", items "Assumed (1) to (4)" and "Not obtained (5) to (9)" (`edition/PAPERS/G10_…/source/body.tex`, read today), and the map's Update 14, which labels those items STIPULATED and the choice between count and square EMPIRICAL_INPUT conditional on a correspondence. To these the review adds what the list leaves unsaid (H1 to H5 below).

## 1. The ledger

A stipulation is not a claim, so it has no disposition of its own. What is reviewed for each is the sentence the records attach to it. "Tested here" names a predicate of this folder; anything else is the paper's or the map's statement, read today and not rerun.

| | Stipulation | What the records say of it | Tested here | Outside source, and how far it was read |
|---|---|---|---|---|
| S1 | Events are sets of histories | Assumed; "not derived from the carrier" (G10, Assumed 1) | no | none sought |
| S2 | The rule is a sum over end vertices and sees the walks arriving at a vertex only through their gains; in most statements, a function of the modulus of the summed gains | Assumed (G10, Assumed 2); rules of another shape are unclassified (Not obtained 6) | Q3: with the square, Sorkin's third-order sum rule holds on 300 of 300 triples of events and the second fails on 245; with the fourth power the third fails on 208 | Sorkin, gr-qc/9401003: the hierarchy of sum rules and the three-slit test (text extract read). Sinha et al., arXiv 1007.4193: three-path term bounded "to less than 10⁻² of the expected two-path interference" (abstract only; body NOT_INSPECTED) |
| S3 | The carrier: a norm-preserving gain digraph of constant out-degree; the Hadamard line is the worked instance | Assumed (G10, Assumed 3); "nor does anything here select a carrier on which a rule that depends on the gains is consistent" (Not obtained 5) | Q1, Q2 with its follow-ups (section 2) | Aaronson, quant-ph/0401062, Section 2: for p ≠ 2 the linear maps that preserve the p-norm are generalized diagonal matrices (text extract read) |
| S4 | The group and the character; real signs on the signed lift | Assumed (G10, Assumed 4); no selection of complex amplitudes (Not obtained 9) | Q5 (see H1) | Renou et al., arXiv 2101.10873: real and complex quantum theory "make different predictions in network scenarios comprising independent states and measurements" (abstract only; body NOT_INSPECTED) |
| S5 | Count or square | Undecidable on the class (Z5-01); EMPIRICAL_INPUT conditional on a correspondence (map, Update 14) | Q4′: on the Hadamard line the count's variance is exactly t and the square's is above t²/5 for t = 10 to 200 | Bach et al., arXiv quant-ph/0207008, introduction: the walk "spreads with time as t instead of √t" (text extract read; added after Z6-03). Karski et al., arXiv 0907.1565: a walk on the line with single atoms, read out by site-resolved imaging (abstract only; the abstract gives no spreading law and none is taken from it) |
| S6 | What is read is the end vertex, once, at the end | Assumed inside S2; "why end vertices are what is read" is listed as missing in row 1 of the map | no | none |
| S7 | Records are write-only registers placed beside the carrier (B5, Z5-10, Z6-01) | Stipulated apparatus; "no account of an apparatus inside the carrier" (map, records row) | [Z6-01 stipulations](../Z6-01_register_width_staircase/stipulations/README.md): the width t−3 rests on three stipulations together | none |
| S8 | A discrete tick shared by all rails; one coin at every site and tick | A clock is not obtained (G10, Not obtained 9) | no | none |
| S9 | Consistency: ~~the total weight is the same at every length, from sharp starts~~ G10's condition (1) is μ_{j+1}(Ext S) = c μ_j(S) **for every event S of every length j**, an event being any set of walks of one length from one vertex (corrected after ACR07, which was right: what this review tested is the weaker *sharp-start total normalization*, N_p(t) = 1 for the full set of histories) | Supplied, not derived (G9 as cited in G10) | Q2d, Q2e (section 2): what it does and does not force | none |
| S10 | No correspondence | OP-09 open | not testable from here | n/a |

Left unsaid in the list, found by this review:

- **H1. One walker cannot tell a coin state from its complex conjugate** (Q5, exact, three starts, eight ticks; the control with rails exchanged differs). So on this carrier S4's "real signs" is not a restriction that a single walk could expose. The abstract of Renou et al. places the difference in networks of independent sources, which the program does not have (composition is open, map row 4). Disposition of the sentence "the Hadamard walk's end-site law is unchanged by conjugating the start": SUPPORTED_IN_SCOPE (three starts, t ≤ 8; the general statement is one line, since the coin is real, and is not machine-checked).
- **H2. Consistency is tested from sharp starts only.** This is weaker than preserving a norm on all vectors, and the difference is not empty (section 2: leaky coins).
- **H3. Homogeneity.** The same coin at every site and tick. Nothing tested here drops it.
- **H4. One line, two rails, one walker.** Director G6's two-walker notes are the only work beyond it and were reviewed separately.
- **H5. The power form.** Section 2 compares rules of the form |sum|^p only. G10 classifies a wider class on its carriers; this review does not extend that.

## 2. What the tests found about S3, S5 and S9 together

Setting: real 2×2 coin M = [[a, c], [b, d]] (M[to][from], rail + first) on the line, sharp starts (0,+) and (0,−), N_p(t) = sum over end vertices of |sum of arriving amplitudes|^p. "Consistent to T" means N_p(t) = 1 for t ≤ T from both starts. Entries are real numbers, not gains in a group, so only the coins with entries in {0, 1, −1} and the Hadamard coin lie in the class G10 treats; the rest is outside the paper's scope and says nothing against it.

1. **On the Hadamard coin and the coin at π/6 only p = 2 is consistent** among p = 1, 2, 3, 4, 6 (Q1, exact, t ≤ 6). SUPPORTED_IN_SCOPE.
2. **For every p there are consistent coins that are not norm-preserving, and they have no interference.** The leaky coins [[a, 0], [b, 1]] and [[1, b], [0, a]] with |a|^p + |b|^p = 1: one rail keeps what it receives, the other leaks into it, and no end vertex ever receives two histories of nonzero amplitude (Q2d: 40 coins, p ∈ {1, 3/2, 2, 3, 4}, t ≤ 8, 40 digits, largest deviation 4.6e-41, 0 meetings). Funnel coins (a zero row) are the limiting case. These do not contradict Aaronson's Section 2: they do not preserve the p-norm of every vector, only the weight along a walk from a sharp start.
3. **In the search, no consistent coin at p ≠ 2 has interference.** 300 restarts per p, consistent to 6 at residual below 1e-18: at p = 3 and 4 the meeting weight |bc|·max(|a|, |d|) is at most 2.2e-5 (244 solutions) and 3.9e-4 (263 solutions), against at least 0.129 for the 76 solutions at p = 2 that have cancellation above 0.3 (Q2f; ratios 5,931 and 332). At p = 1 all 298 solutions have cancellation below 1.5e-13: 296 have columns of absolute sum 1, 2 are funnels (Q2g). This is a numerical search with a finite number of restarts: it is not a proof that no interfering solution exists. UNRESOLVED as a universal statement; SUPPORTED_IN_SCOPE as a count. (Later the same day: settled on this carrier family by Director G6's classification, checked here: [record](../../cross_review/G6_power_laws_2026-12-11/README.md). With conservation at every tick, destructive interference occurs only at p = 2; at p = 1 histories meet with one sign; ~~four ticks suffice at p = 3/2, 3, 4.)~~ four ticks suffice at p = 3/2, 3, 4 **for real coins**. With complex coins four ticks do not suffice at p = 4: a coin with a genuine phase passes four and fails at five (Director G6, commit 61a0f32; checked here, [record](../../cross_review/G6_complex_powers_2026-12-11/README.md)). Scoped later the same day.)
4. **Three steps are not enough.** For p = 3/2, 3 and 4 there is a rotation-like coin [[A, −B], [B, A]] that is consistent to 3 with two histories of opposite sign meeting, and fails at t = 4 (Q2e; N_p(4) − 1 = 9.4e-4, −1.7e-3, −1.5e-2). The equation it solves comes from the two meetings at t = 3, worked by hand and checked to 40 digits. So "consistency excludes interference at p ≠ 2" depends on the horizon; the search in item 3 used t ≤ 6 and nothing here says 6 suffices in general.
5. **An exact decision at p = 4 was attempted and not obtained.** z3 (nonlinear reals) on the equations to t = 3 with bc ≠ 0 and (a ≠ 0 or d ≠ 0) returned `unknown` after 300 s, and again with the equations to t = 4 (`runs/z3_attempt/NOTE.txt`; exploratory, not counted). `unknown` decides nothing; by item 4 the three-step instance is in fact satisfiable, which the solver did not find.

Reading. None of this is new to the paper. Its remark after the theorem on powers says the merging hypothesis "cannot be dropped" and gives Director G's example, the countable binary tree with gains +1, on which A\*A = 2, no two walks from the root meet and "every p > 0 is consistent"; I found that remark only after writing items 2 to 4, and should have looked first. The paper's Theorem on powers already carries the hypothesis "with a merging pair of walks; without merging walks every rule of the form is the count". Items 2 to 4 are the same fact seen from the other side, on coins outside the paper's class: the square is singled out only where histories meet, and where none meet every power is consistent. That agrees with the paper and adds no reason for the square. ~~It does show that S3 (norm-preserving), S5 (square) and S9 (consistency from sharp starts) are not three independent stipulations: given S9 and the power form, "p = 2" and "histories meet" stand or fall together in every case examined.~~ **Withdrawn after ACR07 (11 December 2026), which was right.** The sentence is false on this review's own cases: the leaky coins at p = 2 (Q2d) conserve with no meeting, and the p = 1 coins of Q2g conserve with meetings of one sign. What the cases support, and what Director G6 has since proved on the line ([record](../../cross_review/G6_power_laws_2026-12-11/README.md)), is narrower: with sharp-start total normalization at every tick, **cancellation** between meeting histories occurs only at p = 2. Meeting, cancellation and non-additivity are three different properties.

## 3. Failed predicates, kept

Fifteen predicates in five programs: 8 pass, 7 fail. Every failure is of the predicate as I wrote it; none refutes a statement of the paper.

| Predicate | Why it failed | Follow-up |
|---|---|---|
| Q2 (`run2`) | threshold 1e-7 on cancellation with no basis; approximate solutions near exact ones have cancellation of the order of the residual to the power 1/p | Q2′ |
| Q4 (`run2`) | "changes by less than 2 per cent" with no basis; the change is 2.7 per cent | Q4′ (pass): a bound, not a rate |
| Q2′ (`followup_run1`) | assumed every solution is near a generalized permutation; funnels are not | Q2″ |
| Q2″ (`followup2_run1`) | constant 10 in a bound with no basis; fails at p = 3 | Q2a to Q2c |
| Q2b, Q2c (`followup3_run1`) | my list of exact solutions left out the leaky coins and, at p = 1, columns with mixed signs | Q2d to Q2g |
| Q2e (`followup4_run1`) | at p = 3/2 the cancellation is 0.0883, under a floor of 1/10 that had no basis; the two other cases pass, and the three deviations at t = 4 are as stated in item 4 | none: the measured value is reported |

Also kept: `runs/run1` (crash while writing the result, CRASH_NOTE). The factor 100 in Q2f was chosen after the solutions of follow-up 3 had been seen, and the program says so; the measured ratios are the result, not the pass.

The repeated failure is one lesson paid three times in an afternoon (thresholds without a basis), and a second one: I predicted the shape of a solution set before looking at it, twice.

## 4. External grounding: what was and was not read

Fetched from arxiv.org today. Read as text extract: Sorkin gr-qc/9401003; Aaronson quant-ph/0401062. Abstract page only: Renou et al. 2101.10873; Karski et al. 0907.1565; Sinha et al. 1007.4193. No search for corrections, comments or retractions of any of the five was made. The journal versions were not opened (APS pages refuse the container). Nothing in these sources is about the program's carriers; each is used only for the general statement quoted in the ledger.

## 5. Where this leaves the director's own target

The stipulations sort into three kinds:

- **Classified inside** (S2 in its power and character forms, S4 on the lift, S5): the paper says what the consistent rules are; no further search from carrier or record conditions is warranted (map, Update 14). This review found nothing that reopens them.
- **Empirical outside** (S5 again, S10): they wait on a correspondence that the program does not have.
- **Never examined as constructions** (S6 the read, S7 the register, S8 the tick): each is placed by hand beside the carrier. These are the records row of the map, and they are where a result could still change a cell.

The leaky coin belongs to the third kind. It is a carrier in which one rail carries away, without return, what the other gives up, and the position at which the outgoing amplitude is found records the tick at which it left. Under the square its law is the geometric law of a classical decay. That is a register made of the carrier and not placed beside it: the object named as next work in the Z6-01 stipulation review. Whether a carrier of the paper's class (unit gains, norm-preserving) can contain such a part, and what the rest of the walk then obeys, is the question this side takes next. It is a question, with no result attached. (Later the same day: taken up in [Z6-03](../Z6-03_leak_inside_carrier/README.md).)

Not chosen: larger t for the register width (closed as a direction by the Z6-01 stipulation review); a derivation of the square (closed by Update 14); gravity (parked by the map).

## 6. Commands

```
python3 programs/check_total.py            runs/run2/result.json
python3 programs/check_total_followup.py   runs/followup_run1/result.json
python3 programs/check_total_followup2.py  runs/followup2_run1/result.json
python3 programs/check_total_followup3.py  runs/followup3_run1/result.json
python3 programs/check_total_followup4.py  runs/followup4_run1/result.json
```

Python 3.13, sympy, numpy, scipy, mpmath; seed 20261211. Each program refuses to overwrite its result. Follow-ups 3 and 4 were rerun in fresh directories (`followup3_run2`, `followup4_run2`): result files byte-identical. Digests: `MANIFEST.sha256`.

## 7. Limits

Self-review by the side that wrote the stipulations. One carrier family (two rails on a line), real coins, sharp starts, horizons 6 to 8. The search is numerical and finite. No Lean. No challenger has read this record; it is entered in the review queue.
