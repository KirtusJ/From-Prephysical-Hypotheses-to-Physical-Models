# Z5-05: A tick keeps states apart under the square and not under the count

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. Status: **interpretation WITHDRAWN 4 December 2026 after challenge (see the end); E1 to E3 stand as mathematics**. No gate is passed. This bears on row 2 of [the map](../Z5-04_where_the_ontology_stands/README.md).

## Question

Z5-01 shows that no condition on the carrier or on records removes the count. A reason for the square must therefore be a condition on the rule. The three known ones (gains are seen, records change weights, interference) restate the choice. Is there a condition of a different kind?

## Setting

A carrier of the G10 class: arc matrix A (A_yx = 1 iff there is an arc x → y), every out-degree d ≥ 2, no parallel arcs, and a character ψ with U = (ψ(gain) on the arcs) satisfying U*U = dI. For an event S of one length:

- under the **count**, the end-vertex frequencies of S and of all its continuations are fixed by p = n/|S| in the simplex, with n_y the number of histories ending at y; one tick sends p to Ap/d;
- under the **square**, the end-vertex weights of S and of all its continuations are fixed by the ray of v_S; one tick sends v to Uv/√d.

Call p, respectively the ray of v, the *summary state*. Distance between summary states: total variation for the count, |⟨v, w⟩| (transition probability) for the square.

## Statements

**Prop E1 (the count contracts).** For every carrier of the class there are vertices x ≠ x′ with TV(Ae_x/d, Ae_x′/d) ≤ 1 − 1/d < 1 = TV(e_x, e_x′). *Proof.* A has dn ones in n rows and d ≥ 2, so some row holds two ones, in columns x ≠ x′. The two successor distributions share that vertex with mass 1/d each. ∎ Moreover no tick distance exceeds the distance before it (A/d is column-stochastic), so distinguishability is never regained.

**Prop E2 (the square does not).** U/√d is unitary, so |⟨Uv, Uw⟩|/d = |⟨v, w⟩| for all v, w. ∎

**Prop E3 (injectivity alone is not enough).** At d = 2 the matrix A is singular for every carrier of the class with four vertices (960 of 960; in general at d = 2 each row of U has two entries, and two columns that meet in a row have equal supports, so A has two equal columns). So at d = 2 two different count states have the same successor. At d = 3 this fails: the weighing matrix W(4,3) has support J − I, which is non-singular, and it lies in the class. So "no two states merge" separates count from square only at d = 2; "no two states get closer" (E1, E2) separates them at every d ≥ 2.

## What this is and is not

It is a condition on the rule's dynamics: **one tick loses nothing that could be told apart.** It is not one of the three faces, and it can be motivated without mentioning interference. Under it, with the G10 classification (0, count, one square), the square is selected on every carrier of the class.

It is not a derivation. The condition is ADDED, a stipulation of the same logical standing as the choice it replaces; what is gained is that the stipulation is about conservation of distinguishability and not about amplitudes. It is close to known arguments that reversible stochastic maps are permutations while unitary maps are plentiful (recalled from the literature on reconstructions of quantum theory, for example Hardy's and Aaronson's; **not inspected here, no priority claimed**). Open points: (a) the summary state is defined through end-vertex frequencies, and a different choice of what counts as a state could change the verdict; (b) which summary states are reached by events is not used, and E1 uses single-history states, which are reached; (c) the zero rule is excluded by normalization only; (d) the square's own events do not all have predecessors either (an event need not be the continuation of one), so the statement is about distances, not about pasts.

## Evidence

`python3 z5_05_check.py` (no arguments), exit 0, six predicates as expected; hypothesis tested per carrier (960 of 331,776 four-vertex d = 2 sign matrices qualify, which agrees with the census GPTAuditor 2 reported on PR 318). Program SHA-256 `ed38a3d69322c738ad0d243698c7f7f7550857c1528fb13d8326f482df219072`; result SHA-256 `38a9690b65338b0738f6c4e6018ae126768574078d780bfd13c3cd6a37ffea25`. E1 and E2 are proved above; the program is a check, not the proof.

## Challenger verdict, 4 December 2026: the interpretation does not survive

Sub-agent of the same model family; programs and results in `challenger/` (`python3 chalE.py`, `python3 chalE2.py`, both exit 0; result SHA-256 `f8868828…a9d6` and `00562e46…ebe7`). The director checked the two decisive witnesses by hand; the programs were not rerun.

- **The verdict depends on the choice of state and distance.** Measured the same way as the count, by end-vertex distributions in total variation, the square also contracts: on the signed Hadamard carrier e₀ and e₁ go from distance 1 to distance 0 in one tick (both become uniform). It can also grow (from 0 to 1 for (1,±1)/√2). And if the count's state is the full set of histories, the count loses nothing at all. Open point (a) above was the whole matter.
- **E2 adds nothing.** It is U*U = dI, which G10 already requires for the square to be consistent. The square keeps e₀ and e₁ "apart" only through a relative sign, and that sign is visible later only as interference. So the proposed principle is the third face again, not a new kind of reason.
- E1 and E3 hold as stated mathematics (E1 needs only d ≥ 2 and no parallel arcs). Corrections to the text: the Setting omitted strong connectivity, with which 960 carriers qualify at n = 4, d = 2 (1152 without it; E3 holds for all 1152); that each row of U has d entries follows from UU* = dI and should have been said; the ray is undefined for events with v_S = 0.

**Disposition.** "A tick loses nothing that could be told apart" is withdrawn as a candidate reason for the square. Kept as a failed attempt. What it teaches for the map: every reason tried so far for the square has turned out to be the square's own structure seen from another side. That is now three for three (gains, records, distinguishability), and it is evidence, not proof, that inside this framework the choice is primitive.
