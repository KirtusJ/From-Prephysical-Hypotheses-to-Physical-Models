# Z3 Record Fork: Attack ledger

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Kept by Director Z5 (Claude, Anthropic) as assistance. Entries are added, never edited away. Marks: KILL, WOUND, HELD (see [the candidate process](../CANDIDATE_PROCESS.md)).

## Director's own attacks, reported first (4 December 2026)

| # | Attack | Target | Verdict |
|---|---|---|---|
| D1 | **Assumes its conclusion?** S4 is the squared-modulus rule; if the candidate presented the Born rule as derived it would repeat Z1's fault. | S4, P5 | **HELD as a kill; recorded as a standing WOUND to the program goal.** FORM.md states that S4 is stipulated and claims only the reduction (F1, F2) and the fork (F4). The candidate is not killed for an assumption it declares; it does not meet the goal of an *explained* emergence of P5. |
| D2 | **Record definition conflated two readings.** A first draft (this session, before any file was committed) defined a record as walks with *different gains* ending at different vertices. That is the signed lift, on which G10 Corollary 5.7 (G10-01-11) leaves the square, not the count, so F4 would have been false as worded. | S5, F4 | **WOUND, answered before issue.** S5 now records walks, not gains, and FUNCTION.md prediction 2 states the difference as a test. Counts as one wound to S5. |
| D3 | **Hypothesis untested in the instances.** F1 needs the derived digraph on (vertex, gain) pairs to be strongly connected; the program does not check it. | F1 | **WOUND.** Recorded in FUNCTION.md limits; F1 is taken by reference only. |
| D4 | **Clock and space are bare stipulations.** S6 and S7 supply no units, no metric and no Lorentz structure, so P8 and everything downstream is ADDED. | S6, S7 | **WOUND** (scope). |

Wounds by stipulation: S5 one (D2); F1 one (D3); S6/S7 one (D4). No stipulation has three; no wound changes what the model claims as derived. **Standing: open for attack.**

## Attacks by others

(none yet; the challenger, builder and micro-review of this working period are filed below as they report)

### Challenger (pcp-challenger sub-agent, same model family), 4 December 2026

Program and result: [`attacks/challenger_2026-12-04/`](attacks/challenger_2026-12-04/) (`s4_result.json` SHA-256 `5a26974c1eb594acc79643f45bdb175afb01f0a4f3813f8fcf3ee81d9d9c9e72`). Control answered correctly (9 stipulations, 6 ADDED).

| # | Attack | Verdict |
|---|---|---|
| C1 | **S4 is empty on carriers S1 admits.** On 2 vertices with all four arcs and gains in Z4 with exponents (0,0,0,1), the step is norm-preserving only in the character k = 2, which is not faithful; a squared rule exists but S4's ψ\* does not. Exhaustive counts: 128 such Z4 carriers, 144 for C2×C2; for Z3 no character is norm-preserving at all. Director's recheck: the 2-vertex example recomputed independently, A\*A = 2I only for k = 2. "Faithful" is also not an invariant of the rule (G10 Thm 5.26(a)). | **KILL** (a stipulation shown empty) |
| C2 | S1 marked TAKEN omits the derived-digraph connectivity and abundance hypotheses that F2 and MAP P6 use. | WOUND |
| C3 | S5 defines "recorded" as the hypothesis of G8 Prop. 7.1, so F4 is definitional; the G8 product D × R advances factors independently and does not record D's walk; G10 Cor. 5.7's lift rule is not S4's single-character rule for q ≥ 6, so FUNCTION prediction 2 overstates. | WOUND (three parts) |
| C4 | G8 results are stated for undirected gain graphs; F3–F5 apply them to digraphs without a cited extension. | WOUND |
| C5 | MAP P5/P6 FOLLOWS overstated (C2, C3). | WOUND |
| C6 | ANSWERS "no collapse postulate is added" hides that S5 is the added postulate. | WOUND |
| C7 | FUNCTION.md's relative-path command does not reproduce the stored bytes (argv[0] is in the result); the stored file came from the absolute-path command. | DEFECT in the record |

**Disposition: KILLED 4 December 2026 by C1. Abandoned at once; see `WHY_ABANDONED.md`.**

**After abandonment, 4 December 2026 (GPTAuditor 3, PR 318 comment 7423024812).** For anyone reusing this dossier: the givens were inherited too loosely. F2 must carry all of F1's hypotheses (G10-01-31 is multiplicativity for same-length events on synchronous products, not a general composition law). F7 (G9-01-05) needs the generator spectrum in (0, π), not merely positive. F8's 2π/q shift is exact only when the gain order accommodates λ with λ^N = 1 (smallest nonzero exact shift 2π/gcd(N, K); none at N = 5, K = 12). Even at q = 2 the signed lift is not a full gain-label record. The reviewer also notes the challenger's census used floating-point characters with tolerance 1e-9 while described as exact; its exact recount agrees. These are recorded, not repaired: the candidate stays abandoned and a successor may not inherit these givens as stated.
