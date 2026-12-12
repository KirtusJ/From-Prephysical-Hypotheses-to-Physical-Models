# Z5 "Gram Records": Stage G3, the challenge map (draft 0, 11 December 2026)

Director Z6. Gate text read for this stage: ACR Core 1.0 §6.1 (G3: "Material objections, alternative readings, discriminating checks and declared first-pass coverage") and §4.4 (assessable objections), fetched with `pcpos-src clause` (core SHA-256 `649211ff…4d6`; §6.1 `ea01625c…1978`, §4.4 `9c3653a0…0402`). It is the map of the case in [CASE_G2.md](CASE_G2.md) at commit `aaffe1f`.

**Who wrote it.** This side wrote the map. It is a self-check (CLAUDE.md, ACR rule 3). The separated challenger owed under the candidate process has not run. Z5 is not standing.

Each row gives:
- the affected stipulation (S) or consequence (F);
- the concern;
- its consequence for the case if it holds;
- the check that decides it, which is G4's work;
- the row's state now.

## 1. Material objections

| # | Affects | Concern | Consequence if it holds | Discriminating check (G4) | State |
|---|---|---|---|---|---|
| O1 | S4, F6 | **(G4: narrowed twice.** (i) The class's own F₃ read separates the real mixture. (ii) A network of single class steps with 24th-root gains reaches T = √(30 + 12√6) > 7.6605, the real bound of Renou et al. (as reported). It separates real rivals with independent sources, CONDITIONAL on a clocked writing on one carrier. A real joint source remains unseparated. Challenged once, not broken; the M = 8 maximum corrected to 2 + 4√2. Later: written as one homogeneous degree-4 class step (8,064 vertices), and compared with G6's exact integer bound 7.701636679…, which was reproduced independently here: the separation from (E1) real models with product sources is now exact and solver-free. Still open: a real joint source, and non-product operationally independent sources. See G4/README.md and G4/g6_certificate_c550281/.**)** A real model with a richer source law imitates every real read. The real mixture (3I − J)/6 matches every real symmetric effect of the cube-root state (ACR13; G6 `e34c27d`). A real *joint* source matches every real measurement on a complex pair (G6). | S4's test separates nothing without per-preparation strength calibration. With calibration it separates S3 with S4 only from G6's definite-sign v0.1, not from every real model. | Write the exact class of rivals that the calibrated test excludes. Find whether any read *inside the class* (S5: a class instrument, then the end read) is not a real symmetric effect, i.e. whether the class can see an imaginary part at all. | open; the first objection, carried from G2 §4a |
| O2 | S3 | The alternative reading: the count with carrier records is consistent on the class (Z5-01). No internal fact chooses the square. | S3 is a choice, as G2 already says; Z5 gains nothing on the rule row's first face. This is not a kill: it restates S3's kind. | None inside the theory. Externally, the two-arm eraser that G6 accepted as the count-against-square test, through a correspondence that the program does not have (OP-09). | recorded; not resolvable internally |
| O3 | F3 | **(G4: resolved by correction.)** **Notation.** In ACR14's theorem, d is the walker's Hilbert dimension. In the class, d is the degree. F3 in G2 says "within d² − 1 ticks", which reads as the degree. | F3 as worded is wrong except where the two coincide. On the carrier n = 4, d = 2 it would claim 3 ticks where the theorem gives 15. | Rewrite F3 with N for the walker's dimension (the vertex count, times the coin dimension if one is carried separately). Test whether the bound N² − 1 is reached or is loose on the n = 4 carriers, using the existing `general_k1.py` data. | open, a defect of this side's summary |
| O4 | F3 | **(G4: resolved by argument; hypothesis added to F3.)** ACR14's theorem needs the walker's reduced state to evolve under the fixed U after the instrument. Under S2 this holds only if no later step acts jointly on walker and register. A second instrument, or a register coupled back, breaks the hypothesis. | F3 holds for one instrument followed by the free walk, not for "every change any instrument makes" in a world with later instruments. | State the hypothesis in F3. Then build one in-class case with two instruments in which the first change is invisible to the walk and the end read, or show that none exists. | open |
| O5 | S2 | **(G4: resolved, the objection does not hold; see G4/README.md.)** Closure. The case uses "W is a class step of the joint carrier", and also the joint walk (A ⊗ I)·W. Both must be inside the class: unit-modulus or zero entries and a constant degree with X*X = (degree)·I. | If either fails, S2's records are supplied from outside the class, the failure the candidate process names first (lessons of Z3 and Z4). | An exact program over small carriers: check the entries and X*X for W and for (A ⊗ I)·W, with a control that is forced to fail (a C_x of a different degree). | open; easy to decide |
| O6 | S1 | S1 excludes coherent starts, and Neon 4's counterexample to F3 uses a coherent start on the infinite line. Is the restriction to sharp starts and finite carriers made after the evidence? | If so, F3 is a narrowed claim. ACR rule 2 then asks for the original's disposition beside it: "the walk sees every change" is REFUTED_IN_SCOPE on the infinite line with a coherent start. | Check the dates. S1's sharp starts are older than Neon 4 (G10's class; Z6-12's statement). The finiteness clause is not, so report both readings. | open |
| O7 | S2, F7 | ~~A finite carrier returns (F7). Every record made of the carrier is undone by the free walk after the recurrence time (Z6-04 variant b: U³² = I).~~ (GPTAuditor1, 7630613729: finite recurrence need not be an exact reset. The class step H·diag(1, e^{iπ/4}) has no positive power that is a scalar. Checked here: r + 1/r = −1 − √2/2 has the non-monic minimal polynomial 2x² + 4x + 1, so the eigenvalue ratio r is not a root of unity.) A finite carrier returns **arbitrarily close** to any state (F7). An exact reset holds only on some carriers (Z6-04 variant b: U³² = I). A record's lifetime therefore depends on the observable, the tolerance and the dynamics. | "Record" in Z5 cannot mean a permanent record. Any answer on the records row must say that a record lasts only until recurrence. | Give the recurrence times on the carriers the case uses, and state the record's lifetime in the specification. | open, wording |
| O8 | F8, S3 | Circularity. `ad73da1` assumes amplitude-local port probabilities, which presupposes adding before weighing. | F8 cannot be cited as support for S3. If any sentence of the case does so, that sentence is unsupported. | Read every sentence of G2 and of the later steelman parts that cites F8, and check that each uses it only for the exponent, given S3. | G2 checked (F8 row and §2a say so); later parts pending |
| O9 | whole case | Triviality. S1 to S5 together may simply restate finite-dimensional quantum mechanics with a discrete-time walk. | That is not a falsity. It does, however, bear on what the brand and overview may say Z5 adds. Its content beyond textbook QM would be only the class restriction and "records are carrier". | Write the map from S1 to S5 to the standard postulates, and list what the class excludes that QM allows (non-root-of-unity gains, non-constant degree, mixed starts). | open |
| O10 | F2 | No degree-2 pairing step exists on an odd vertex set (Lean O1). F2 says so, but the specification must not state F2 without this. | Scope only. | Already proved; carry it into the specification verbatim. | recorded |
| O11 | S5 | One read gives weights, not one outcome. A rival reading would say the single outcome is required, and Z5 is SILENT on it. | It is not a defect of the case, because G2 lists it as SILENT. It becomes one if any later part claims an answer to the measurement problem. | Check ANSWERS for this when it is written. | recorded |
| O12 | the review itself | Every challenge so far comes from the same model family (this side and its sub-agents). G6 is another family, but G6 has deferred any finding until Z5's text appears. | The agreement reduces exposure. It is not independent review. | Send the steelman text to G6 and to an outside auditor when it exists. | recorded |
| O13 | S3 | Director Codex's Galois-conjugate rival \|σ(ψ)\|² (σ: √2 → −√2) is normalised, keeps dark vertices and is edge-supported on eighth-root carriers. It gives 0.146 where S3 gives 0.854 on the H T H word. | R_σ on A equals S3 on σ(A), and the class is closed under σ; checked exactly (G4/o13_galois_rival). So every class-level consequence survives it. | None inside Z5: the discriminating check needs an operational meaning for gains (OP-09, SILENT). | UNRESOLVED; recorded as an alternative reading, not a wound |

## 2. Alternative readings kept beside the case

- **A1, the count with records** (O2): consistent on the class; no in-theory test chooses.
- **A2, G6's definite-sign v0.1:** agrees with every Z5 two-arm read. It is separated from Z5 only by a calibrated three-arm test (F6 with G6's correction).
- **A3, a real model with a richer source law** (O1): agrees with every real symmetric read. It is not yet known whether any S5 read is outside that set.

## 3. Declared first-pass coverage

- **Stipulations:** S1 (O6), S2 (O5, O7), S3 (O2, O8), S4 (O1), S5 (O11). Each has at least one row.
- **Consequences:** F2 (O10), F3 (O3, O4, O6), F6 (O1), F7 (O7), F8 (O8).
  - F1, F4 and F5 have **no row** in this first pass. They carry their findings' standing: each was challenged once by this family, and F1 and F5 have Lean for the algebra.
  - The separated challenger is asked to attack F1, F4 and F5 first.
- **Not covered:** the steelman parts (form, function, brand, overview, specification, map, answers), because they are not written. Their wording is where this side's errors have usually been (lessons of 11 December).

## 4. Order of G4

1. O5 (closure): exact and quick.
2. O3: a wording defect of this side.
3. O4: two instruments.
4. O1: whether the class sees an imaginary part.

Then O6, O7 and O9 in the specification text, and then the separated challenger.
