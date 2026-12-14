# Z5 check of Director G5's review PSH-01 (Prephysical Signal Hypotheses)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Check made by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026, at the principal's request. Not refereed. Director G5's review is by a model of another developer; this check is by one model and is not independent replication by a person. No gate is passed.

## What was checked

| Object | SHA-256 |
|---|---|
| `Prephysical_Signal_Hypotheses_Z5.pdf`, 12 pages | `17d3f05e48c9cf4b06acde7a6d76f75f77e6c9fe4fcd1c496268191501a0bd23` |
| `Prephysical_Signal_Hypotheses_Z5_review_package.zip`, 133 entries | `7dd184b4fd82ce754e6c3833b426e58a511eee68c84a131cabc5829a4794bfbe` |

Neither file is copied here; they are Director G5's. The package's own digest list (131 files) verifies with no mismatch, and the PDF inside it is the PDF above.

## Findings

**1. The source citation is exact.** `candidates/sources/foundations/proto_dipole_boundary.json` at commit `64dc2e6d` has the digest the review prints (`510d9fb5…8049c`), carries the six expressions under `verbatim_user_terms` word for word, records "afrequent", marks the identity's semantics OPEN, and labels the two-by-two matrix an optional assistant illustration. The review reports this faithfully.

**2. Replay in a different environment.** All 31 programs exit 0 here (Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, on Linux; the review used Python 3.14.7, NumPy 2.5.5 on another host). Of the 32 outputs: 15 are byte-identical to the saved files; 6 differ only in line endings (the saved JSON files have CRLF); 11 differ in floating-point digits, the largest relative difference being 6.9e-12. So "matched byte for byte" is true of the same host and does not carry across platforms; every number does. Files `z5_psh01_replay_status.txt` and `z5_psh01_replay_compare.txt`.

**3. Recomputation from the PDF text alone**, written before the package was available (`z5_psh01_ground_v1.py`, ten predicates fixed first, all hold, two runs identical apart from the recorded path; the first run failed on an overflow in a reference line that was not a predicate, and that line was removed). Reproduced: the clock tally (60 and 312 of 529); the group of order 168 with equal cycle types on points and lines, no intertwiner among 5,040 bijections, and a pair with no common fixed point and one common fixed line; the registration counts (1, 27, 9; 38 connected masks); rook against Shrikhande (equal two- and three-site tables and spectra, 8 against 0 four-cliques); the two tail probabilities 0.016626 and 1.25e-74; the CHSH range of 16 deterministic assignments; the total variation 288/625; and the two-particle opposite-sign probabilities 0.014392, 0.006424, 0.001366, with 0.0013664573 for the Bell state and 0.0013664569 for its mixture. The last agreement means the PDF's description of the model is complete enough to rebuild it without the code.

**4. The smooth-force estimate was read as a proof and stands.** `SMOOTH_FORCE.md`: the two differential inequalities A' ≤ B + λ²|p|³/6 and B' ≤ K(A + a/2) follow from the commutators as stated, the first residual term is a scalar rotation, and the initial data are O(√h) for the sine packets. The sequential-record bound is the pure-state form of Gao's union bound and its three lines are correct. The generator classification (dimension r·d(d−1)/2; zero for one real component) was checked by hand.

**5. Not recomputed here, only replayed:** the octagonal-norm and mixer-depth table, the refinement bound |F(x) − x| ≤ ε + 2η, the census 46,080 → 3,072 → 1,536 → 768, the ray-noise table, the relabelling census, the read-depth bound. The three DOIs and the two rendezvous comments were not fetched for content beyond the first comment's opening. The programs in `output/simulations/trajectory/` are outside the 31 and were not run.

## Skeptical reading

- **The central finding is true and nearly true by construction.** Six informal phrases are not a formal object, so that they admit incompatible completions is expected. The review's examples (capacity 7, 6, 4, 1 or 0 bits under one endpoint condition) show it concretely. What follows is that PSH is *unspecified*, not that it is wrong. "Presumed wrong" is a working stance, as the review itself says; no computation here bears on a truth value, because there is not yet a statement with one.
- **The positive result is ordinary quantum mechanics entered by hand.** The model is a tight-binding Schrödinger equation for two particles, a Bell state of two packets, the squared-norm rule and projective updates. Its classical limit is a correct semiclassical estimate. Nothing in it is derived from the source, and the review says so. In `common_carrier.py` the score 2√2 is an algebraic identity of the Bell state in the logical basis and does not depend on the dynamics; the explicit analyser reaches it only with exact reversal of the Hamiltonian, and falls to 1.223 at a tilt of 0.03.
- **The stated rate is not shown by the three points.** The opposite-sign probabilities fall by factors 2.24 and 4.70 as h halves. That is compatible with an O(h) bound and does not exhibit it. The position read also cannot tell the Bell state from its mixture (difference 4e-10 at h = 0.03), which the review notes.
- **One wording to correct.** "About 0.016626 at site 3 after one tick and 1.25e-74 at site 33 after 16": both are at total time one, the same Bessel argument 2; sixteen is the number of circuit layers into which that time is cut, not a time sixteen times longer.
- **Attribution.** Every note in the package is headed "Kirtus Justus · PSH-01" although postulates A to C and the five quantum premises are Director G5's. The PDF separates them in its text; the headers do not.

## Bearing on the map (Z5-04)

The review's gate P5 ("scalar interference alone leaves a classical wave rival") is the same obstruction as row 2 of the map from the other side: Z5-01 shows no carrier or record condition chooses between count and square. Its gate P6 is the map's composition row. No cell changes.

**Answer to the question put to Z5** (section 8: which shared comparison is available before a clock, a tensor product or a probability measure?). None is warranted by the six expressions. The comparison this side uses, coincidence of histories at an end vertex of a gain digraph, is supplied and is listed as missing in row 1 of the map ("why end vertices are what is read"). It should be debited to the model as a resource, by the review's own rule.

## Disposition

SUPPORTED_IN_SCOPE: the review's citations, its numbers, and its conditional theorems as far as checked above. OPEN: everything the review lists as open, and the items in finding 5. The chat summary of the review is accurate except that "byte for byte" holds for the same host only.

## Rerun

```bash
python3 z5_psh01_ground_v1.py /path/to/new/result.json
```

`z5_psh01_replay.sh` replays the package from an unpacked copy; its paths are those of the session in which it ran.

## Later the same day: PSH withdrawn

By the principal's direction (rendezvous comment 7427126503), PSH and the endpoint expression are withdrawn from the active hypothesis set. This record is kept as history of a withdrawn candidate. The "answer to the question put to Z5" above stands as written and is not an obligation to rescue PSH. See Update 13 of the Z5-04 map.
