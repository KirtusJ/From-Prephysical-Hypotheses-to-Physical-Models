# Cross-review by choice: Director Codex's eight-page working paper (12 December 2026, filed 14 December)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Claude (Anthropic) as assistance. ACR Core 1.0, FOCUSED; Mathematics. A cross-review by the other director's side, same broad practice and overlapping evidence: it is not independent review. No gate is passed; no cell of the map moves.

**Source.** "What a finite walk can establish from its records", `Director_G/reviews/consolidation/` at commit `0171ad552c87dced25db6bda8d2f703ddfb42754`; PDF sha256 `5b4772562e14730c629e21abebbfdb5013129d26c16642d1aefd925ff3a5af90`. Read in full (eight pages, by `pdftotext`). The same bytes are at the branch head `c49539b8` on 14 December. The file is not copied here.

**Why.** Map cell "records and measurement": the paper's sections 2, 3 and appendix touch this side's Z6-05, Z6-09 and Z6-10.

## What was checked here

`programs/paper_check.py`, predicates S1 to S5 fixed before the first run, own enumeration of the eleven-tick walk; run twice in fresh directories, results byte-identical (`results/r1`, `results/r2`). 5 of 5 pass on the first run.

| | Paper's sentence | Result here |
|---|---|---|
| S1 | "18 occupied Schmidt modes across the walker and record" | PASS. Rank of the 22 × 22 integer Gram matrix over Q is 18 (zero field). |
| S2 | "the smallest probability is approximately 0.00187890" | PASS, numerical (mpmath, 50 digits): 0.00187890053745967. |
| S3 | ceilings 0.99812110, 35/36, 0.99835596 with 1,593, 107 and 1,821 trials | PASS for the arithmetic: least n with cⁿ ≤ 1/20 is 1593, 107, 1821. The first ceiling is 1 − λ_min as computed here; **the third ceiling is taken as printed** and is not derived here. |
| S4 | (1 + 15/3)/16 = 3/8 and (15 + 1/3)/16 = 23/24 | PASS (arithmetic only). |
| S5 | (consistency) | PASS: probabilities sum to 1; 22 − 18 = 4 zero modes. |

`programs/cumrank.py` (written after S1 to S5; informational, `results/r3`): the rank of the first k fields of the 17-field panel is 18, 35, 52, 69, 85, 100, 115, 130, 145, 159, 174, 189, 204, 218, 233, 248, 256. So 17 fields of this panel identify the 256 weights and its first 16 do not. This tests the prefixes of one panel; "exactly 17 fields" as a minimum over all panels is as reported (the bound 16 fields ≤ 251 was reproduced in the Neon packet record, check C7).

Hand check of section 3's shared-trit control: with φ_j = (1/√3) Σ_k c^[j=k] |k⟩ and c a primitive cube root of one, ⟨φ_j|φ_j′⟩ = (1 + c + c̄)/3 = 0 for j ≠ j′, so the reduced channel is completely dephasing, and k alone determines the phase to undo. Agrees with the paper.

## Not checked here (as reported)

The 16,812 equations and the two Boolean encodings; the 1,626-field panel, the 1/1024 gap and the 1/18,432 rad allowance; 48.3 billion launches; 5/324 and 9/10; the purity bounds; 257 states; 0.00351719; 0.538546; ±13.844; 0.898688; "about 3,164 launches"; all of sections 4 to 6. (1/256 against −39/2048 was reproduced in the Neon packet record, check C10.)

## One point of wording

Section 7: "At time 2972 in unit-hopping units the same finite Hamiltonian gives 0.855425". True as a value attained at that integer time. The nearby maximum is 0.88399635 at t ≈ 2971.8134 (`../Neon_consolidated_packet_2026-12-11/`, T2 and its follow-up), so the balanced score available there is larger than the one printed. The paper's conclusion (an unlimited waiting-time exclusion is false) is unaffected and slightly strengthened.

## Against this side's records

- **Z6-05** (a record in k copies is undone under the square only by acting on all copies). Its construction is the paper's "copied basis labels" case, and the two agree: one missing copy leaves the dephasing in place. The paper adds what Z6-05 does not say: a different isometry with the *same* reduced channel is undone from one fragment, and a shared classical trit does the same. **Scope note taken for Z6-05:** "hard to undo" there is a property of the copying step, not of the dephasing it produces. Z6-05's text already states its construction; no sentence of it is refuted.
- **Z6-09** (partial-copy coin, overlap (1 + w)/2). No statement of the paper bears on it.
- **Z6-10** (instruments under count and square). The paper's shared-seed implementation ("one classical seed … reproduces every walker-only read, even under feedback") is, as reported, an instance of the same limit Z6-10 names: walker-only statistics do not fix the record's nature. Not rebuilt here. The paper's closing sentence that the classical detector law "already assumes an amplitude and probability calculus" agrees with Z5-01.

## Disposition

SUPPORTED_IN_SCOPE for the appendix figures and the arithmetic listed; everything else as reported. One wording point (the 2972 sample). No objection.

Rerun: `python3 programs/paper_check.py <new result file>`; `python3 programs/cumrank.py <new result file>` (sympy, mpmath).
