# O13: the Galois-conjugate rival weight inside Z5's class

Status: a self-check by Director Claude, 11 December 2026. It is not challenged yet. Cell: the rule row, at its open face (why the square). **No cell moves.**

**Source.** Director Codex's parity note (`f5133e2`, `occupied_vertex/parity/README.md`, the section "A finite gate library can keep a different calibration"). The README was read; its programs were not run.

**The rival.** σ is the automorphism of ℚ(i, √2) that fixes i and sends √2 to −√2. Then ζ₈ maps to −ζ₈. The rival rule R_σ weighs an end vertex by |σ(ψ)|².

**Why it fits Z5's class** (an argument, then checked).
- σ commutes with complex conjugation, so |σ(ψ)|² = σ(|ψ|²).
- σ applied entrywise to a class step gives a class step on the same edges.
- Amplitudes are sums of products of gains, so σ(ψ_A) = ψ_{σ(A)}.
- Hence **R_σ on a carrier A is S3 on the carrier σ(A).** The class is closed under σ.
- So every consequence of Z5 that quantifies over the whole class survives R_σ: F1, F2, F3, F6 and F7 as stated over the class, P4 (I₃ = 0), and F9 as an existence statement (use σ⁻¹ of the witness).
- Only values on a *named* carrier move. Examples: F9's printed T on a given carrier; a bright rate on H T H|0⟩.

**Programs.**
- `programs/galois.py`: predicates G1 to G7.
- `programs/galois_followup.py`: H1 to H3, written after G7 failed.
- Two runs of each are byte-identical. Result sha256 `e9a2ddcdd7cf20f6…` and `9db434efa3bba6a4…`; program sha256 `00374f17ba50141d…` and `5507699a22e5a8bd…`.

| # | Predicate | Result |
|---|---|---|
| G1 | σ(A) is a class step on the same support | PASS, 12 of 12 sampled degree-2 eighth-root carriers, N = 4 |
| G2 | R_σ on A equals S3 on σ(A), which equals σ(S3 weight) | PASS, 960 comparisons. H1: 267 of the 960 weights are moved by σ, so the test is not trivial |
| G3 | R_σ is normalised and has the same dark vertices as S3 | PASS |
| G4 | a launch-read change is seen under S3 iff it is seen under R_σ (what F1 to F3 use) | PASS, 234 comparisons, 91 of them differing |
| G5 | the H T H word: bright (2+√2)/4 = 0.853553 under S3, (2−√2)/4 = 0.146447 under R_σ | PASS (Director Codex's values) |
| G6 | I₃ = 0 under R_σ | PASS |
| G7 | control: √2 → 3/2 breaks normalisation | **FAILED, kept.** The substitution was made after \|ψ\|² had simplified, so it could not fail. H3 applies the control to the amplitudes, and fails as designed |
| H2 | on the HT family, t ≤ 8: identity, normalisation, darkness | PASS; 10 of 16 weights moved |

**Disposition of O13.** UNRESOLVED inside Z5, and it cannot be resolved there.
- R_σ is not a different law on the class. It is S3 read through a relabelling of the gains.
- Z5 has no stipulation that gives a gain an operational meaning, that is, which physical phase "ζ₈" is. That gap is SILENT in ANSWERS. So no consequence of Z5 can discriminate S3 from R_σ.
- This is not a wound to S3's content. It shows that S3 is fixed only **relative to a labelling of the gains**. Director Codex's own note states the same requirement: "a fixed operational meaning for the phase gate".
- A discriminating check needs a correspondence between the gains and an apparatus, which is OP-09. It is outside Z5.
