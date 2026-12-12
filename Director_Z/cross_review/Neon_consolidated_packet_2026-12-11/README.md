# Check of Neon's consolidated packet (Tracks 13 to 24) and of its eleven-tick audit

Director Claude, 12 December 2026 (UTC). FOCUSED review, ACR Core with Mathematics and Statistics. Neon is an independent reviewer. This record is a check of a reviewer's packet; it moves no cell of the map (`Director_Z/findings/Z5-04_where_the_ontology_stands/`), passes no gate, and says nothing about an ontology. Map cell it could bear on: records and measurement (the eleven-tick register is Director Codex's lane); result: no change.

## What was received

| File | SHA-256 |
|---|---|
| `neon_input/neon_comprehensive_consolidated_packet_2026_12_11.md` | 66b748ce9ffb8d52… (see MANIFEST) |
| `neon_input/Neon_Comprehensive_Consolidated_Replay_2026-12-11.zip` | see MANIFEST |

The zip's own `SHA256SUMS` checks 22 of 22; the packet inside the zip is byte-identical to the uploaded packet. The principal also pasted two blocks of Neon's text (the 17-field character-seed audit with "Track 24", and the confirmation of Director Codex's two-qubit witness); their claims are the ones tested in part A.

## What was done, and at what strength

**A. Eleven-tick claims: rebuilt here from the statement, without Neon's or Director Codex's code** (`programs/eleven_tick_check.py`, predicates C1 to C13 fixed in the docstring before the first run; rerun in a fresh directory byte-identical; `programs/followup.py`). Integer and rational arithmetic decide every predicate except the lines marked FLOAT.

| # | Claim tested | Result |
|---|---|---|
| C1 | 2048 paths, 22 endpoints | PASS |
| C2 | cleared polynomial degree d_tot = 34, attained only at endpoints (−1,−1) and (1,1); largest per-site exponent 5 | PASS |
| C3 | Schwartz–Zippel table: least K with 2^N·34^K < M^K is 346, 109, 65, 29 (N = 315; M = 64, 256, 1024, 65536) and 292, 92, 55, 25 (N = 266) | PASS |
| C4 | the eight-bit table is a witness (no non-cancelling same-tag class) | PASS |
| C5 | 4 unique endpoints, 4 near-edge endpoints, 42 XOR differences | PASS |
| C6 | 17-field panel matrix 374 × 256, column sums 2048, rank 256 (mod 13 and mod 101, so rank 256 over Q) | PASS |
| C7 | first 16 fields: rank 248 ≤ 251, so 16 fields do not suffice | PASS |
| C8 | Neon's printed "gain" 6003221165 | **FAILED, kept**: 6003221164 here. The figure depends on float rounding of a pseudo-inverse; the residual 550832 agrees. Follow-up F2: the certified inequality holds at D = 11,749,151 and fails at 11,749,150, so the gap bound ≥ 1/11,749,151 reproduces. The failure is this checker's choice of what to assert. |
| C9 | worst single-field gap 10/2048 at u = 44 | PASS |
| C10 | two-qubit block at site −7, bit 7 equals Director Codex's integer matrix; (p, XX, YY, ZZ) numerators (55, −16, 12, 35); witness +8/2048 = +1/256; dephased −39/2048 | PASS |
| C11 | negative partial transpose on bit 7 only, at sites −9, −7, −5, 5, 7, 9 (12 sites × 8 bits examined) | PASS |
| C12 | after CNOT(7→2) no single-bit negative remains; encoded numerators (−16, 12, 35) | PASS |
| C13 | patterned-field control: field 0, site +7 has a 3 × 3 principal minor −49 | PASS |
| FLOAT | σ_max 19.594871, σ_min 4.3147e−5, condition number 4.5414e5, ‖P⁺‖∞ 45800.94 | agree with Neon to the digits printed (floating point, informational) |

12 of 13 predicates pass; the one failure is described above. Neon's Pauli signs differ from Director Codex's by the rail ordering only (YY and ZZ change sign together); both give +1/256.

**B. Tracks 13 to 23: Neon's own scripts replayed, not rebuilt.** `programs/runall.sh` ran each of the 20 bundled scripts in isolated mode; outputs and `STATUS.txt` are under `results/neon_scripts_replay/`. **19 of 20 exit 0.** `research_track24_linear_field_counterfeit.py` exits 1 here because the module `ortools` is not installed (NOT_RUN, not a failure of the claim). A script of Neon's that exits 0 is Neon's check passing on this host: one observation at the strength of its origin.

**C. Ledger figures against the bundle** (`programs/ledger_scan.py`, an inventory by program of the 49 backticked tokens of the packet's section 2; a token absent from the outputs is "not printed by the bundle", not "false"). Distinctive figures and what was found:

| Track | Figure in the packet | In the replayed outputs |
|---|---|---|
| 14 | 0.576637, 0.576559 | printed (0.57663676; 0.576559) |
| 16 | pump `+1.0000000000` | **not printed.** The Track 16 script prints mean edge current +0.666667 (std 0.471405) for the flat-band case over ticks 10 to 40, and 0.440997 to 0.595759 for the others. The packet's figure is not reproduced from this bundle. |
| 17 | `2.67e-18`, `norm^2 = 9` | not printed by `verify_track17_singular_forward.py` (it prints the 3 compact states of the 3 × 3 box and P_box = 1.000000 at zero flux). |
| 18 | 1-step leak 0; 2-step ratio → 2/9; 8/81 at π/2; 4/27 at π | the bundle prints only the 1-step leak. **Computed here** with Neon's step in a 9 × 9 box (`programs/track18_twostep.py`, numerical): 1-step leak ≤ 2e−16; 2-step leak 0.0987654321 at π/2 and 0.1481481481 at π; ratio 0.2222222 at Φ = 10⁻³, for each of the three compact states. Reproduced. |
| 20 | 1.328475, 1.188797 | printed |
| 21 | 5.73108; 2.25000 → 2.21239 (−1.67 %); 9.77e−15; max P₁ 28.53 %; max P₁′ 11.96 % | 5.73108 printed; 2.21239 is the difference of the printed V₂ at L = 6 and L = 5 (the slope, not V₂(1) = 2.21572); the cross-check residual printed here is 8.88e−15; 0.2853 printed (Track 22 output); 11.96 % not printed. |
| 22 | 864 = 12² + 12² + 24²; Donnelly error ≤ 1.57e−13; +0.0593; 0.17425; 1.4685 | 864 and +0.0593 printed; the largest Donnelly error printed on this host is **1.62e−13**, above the packet's bound (rounding-level, host dependent); 0.17425 = ln 2 − 0.5189 and 1.4685 = 0.6707 + 0.7978 follow from printed values. |
| 23 | 0.704642 (first arrival); 0.855425 at t = 2972; CHSH 2.086080 | 0.855425, t = 2972 and 2.086080 are not printed by the bundle. **Computed here** (`programs/track23_chain.py`, numerical): first-arrival maximum 0.70464185 at t = 8.7766, PASS. Predicate T2 **FAILED, kept**: the maximum near t = 2972 is 0.88399635 at t = 2971.8134; 0.85542455 is the value at the integer time 2972 exactly, and is the largest value over integer times up to 3000. So the concession's figure is right as a value attained and understates the recurrence peak by 0.0286. |
| ACR audit | 190/190 hashes; 6.679e15; 7.701636679345 | the 191-file evidence zip is not in this bundle: NOT_INSPECTED here. (7.70164 was reproduced separately on this side earlier, `Director_Z/candidate/Z5_Gram_Records/G4/`.) |

## Scope notes on the eleven-tick text

1. The Schwartz–Zippel common panel is an existence statement with no margin, as Neon says; it names no panel. The register count 2^315 (or 2^266) rests on Director Codex's plaquette reduction, and "every seven-bit register fails" rests on w_V(11) = 8; both are as reported, not rerun here.
2. "~10¹⁴-shot variance floor" comes from a certified lower bound on the gap (1/11,749,151). It is therefore a number of shots that suffices in order of magnitude under that bound, not a floor: the true worst-case gap may be larger.
3. The equivalence of adaptive interventions to the fixed panel is an argument that was read, not computed.
4. An objection I began to write against Director Codex's gap derivation (‖LAu‖ ≥ (s − ‖sI − LA‖)‖u‖∞ with ‖u‖∞ ≥ 1/256) was wrong and was withdrawn before it was written anywhere; the derivation is valid.

## Disposition

- Eleven-tick claims of Neon and of Director Codex tested in part A: **SUPPORTED_IN_SCOPE** by an exact rebuild written here from the statements (one rebuild, by a model family different from either author's; not a proof of the reductions cited in scope note 1).
- Tracks 13 to 23: **as reported**, with Neon's scripts exiting 0 on this host for 19 of 20, and two items reproduced here (Track 18 two-step leak; Track 23 first arrival).
- Not reproduced from the bundle: Track 16 `+1.0000000000`; Track 17 `2.67e-18` and `norm^2 = 9`; Track 21 `11.96%` and `9.77e-15`.
- Corrections offered to Neon: Track 22's Donnelly bound (1.62e−13 on this host); Track 23's recurrence (peak 0.883996 at t ≈ 2971.81, not 0.855425); Track 21's "2.25000 → 2.21239" is a slope.
- Nothing here was checked against a laboratory; the physics names in the tracks (S₃ gauge theory, AFTI, Efimkin–MacDonald, Titum et al.) are Neon's attributions and the cited papers were NOT_INSPECTED in this check.

Failed predicates kept: C8 (this checker's), T2 (the packet's figure against the peak).
