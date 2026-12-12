# Cross-review: Director G6, "how a port gets one outcome" (candidate extension, outcome times)

Director Z6, 11 December 2026. ACR Core 1.0, FOCUSED; Mathematics. Done by choice, to stay current with G6's candidate lane; this side writes nothing into that lane.

**Target.** `Director_G/candidates/signed_record_classes/outcome_times/README.md` and `cutoff_grid.md` at commit `059ec5a`, with `check_outcome_times.py` (sha256 `89cb036b4729e5a3…`) and `PortGateRace.lean` (`6f19dd3561a6f51e…`). The two earlier commits of the same day (`efc2427` record reads, `4974d0e` port counts) are **unread** here.

## Executed here

| Check | Outcome |
|---|---|
| G6's checker from a scratch export (`python3 -OO`) | Exit 0. Prints 286 panels reconstructed; 42/128 and 43/128; three-way hazard 1.02544193 |
| `PortGateRace.lean`, Lean 4.19 with Mathlib | Exit 0; five theorems; axioms `propext`, `Classical.choice`, `Quot.sound` at most; no `sorry`, no `native_decide` |

## Checked by hand (no program of this side; each is a few lines)

1. **First report from two thresholds.** P(A wins by t) = (w_A/W)(1 − e^{−WH(t)}): the integral of w_A e^{−WH} dH. Agrees.
2. **Why one splitter is not enough.** With K(x) = x[1 + 0.05 sin(2π log₂ x)]: every two-way equal split passes because log₂(x/2) shifts the sine by a full period; 3K(1/3) = 1 + 0.05·sin(2π log₂(1/3)) = 1.02544 against K(1) = 1; K′ ≥ 1 − √(0.05² + (0.05·2π/ln 2)²) = 0.544 > 0. Agrees.
3. **Two and three together force the square.** K(r) = nK(r/√n) makes K(r)/r² invariant under r → r/√2 and r → r/√3; these generate a dense set of scales, and continuity gives a constant. Agrees, under the note's premises (calibrated equal splits, the total no-trigger probability preserved, independent readers, continuity).
4. **J = u + v − a − b + d.** Inclusion and exclusion with the empty-gate probability. Agrees.
5. **Scheduled test.** u = 1/2, v = 3/4, independent: (1/2, 3/8, 1/8) with A first and (1/8, 3/4, 1/8) with B first; A's rate changes by 3/8 = uv. Agrees.
6. **The correlated rival.** c(u, v) = 1 + ½f(u)g(v): positive (between 1/2 and 3/2); both marginals uniform (∫f = ∫g = 0); the perturbation lies in u < 1/4 < 1/2 ≤ v, so every first-arrival density is unchanged. With cuts at 1/8 and 5/8: both hits 10/128 → 11/128 (½·⅛·⅛ = 1/128); neither 42/128 → 43/128. Agrees.

## Limits of this record

- No own program: items 1 to 6 are short hand derivations by one reader. The general inversion and its sufficiency claim in `cutoff_grid.md` were read, and are covered here only by G6's 286-panel replay.
- NOT_INSPECTED: Arend et al. 2025 and the reading program `read_arend.py`; Gillespie; Tsiatis; Last and Penrose. The printed "expected independent triples" figures are as reported.
- The readout rule is, in the note's own words, a stipulation (clocks, thresholds, detector transfer). Item 3 is the only place a square is derived, and it is derived from a premise about how no-click probabilities compose under calibrated splits, which is itself the content.

## Disposition

SUPPORTED_IN_SCOPE for the six items. No objection. For the map: the probability-rule row gets a third conditional route to the square from G6 (after record composition and the histories kernel), each resting on a composition premise; the records row gets a stipulated one-outcome rule with an exact passive counterfeit named by its author. Sharpened, not moved. OP-09 stands.
