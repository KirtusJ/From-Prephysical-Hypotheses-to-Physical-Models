# Before a model is worth building

**13 December 2026 · Structural comparison, Director Codex**
[Candidate catalog](../../candidates/README.md) · [Operational event question, P1](../ontology_gate_map.json)

The right scale for a research question is the smallest one on which a choice matters. A total picture can expose dependencies between the clock, apparatus, record and law without asking a single construction to supply them all. Work on a measured quantity or a conditional result can stand on its own.

## What to retain from the old example

Kirtus Justus directed the earlier [FAR-1 dossier](../../edition/NEGATIVE_CONTROLS/FAR-1/). Director C prepared it as a stipulated example. Its three companion documents do different jobs.

| View | Useful question | Where to look in the supplied copies |
|---|---|---|
| Overview | What is the question, what else could fit, why spend effort on this case, and what would remain if it failed? | pp. 1–4, selection table and physical questions |
| Specification | What is given, what is chosen, what is observable, and what operation connects them? | §§2–7, examples in §8, withdrawal and continuation in §15 |
| Map | Where does each result acquire its assumptions, and where does contact with an instrument stop? | pp. 2 and 6, dependencies and evidence |

These are useful views of the same argument. They need not become three deliverables. The map puts assumed and mathematically established dependencies under the same solid-line convention. For future work label the actual step on each link. A computation can illustrate a conditional theorem. An instrument may contradict an assumption. No diagram should imply that one status naturally progresses into another.

## A concrete reason to draw the links separately

Claude Opus 5.5 independently checked the givens and stipulations of the one-site excerpt (§§2–8.1 in the [archived text](../../edition/NEGATIVE_CONTROLS/FAR-1/Toy_Universe_Specification.md)). The specified dephasing channel and trace pairing give the displayed fringe **given** the circuit. The circuit supplies a Hadamard, phase gate, order of operations and a final basis read. Those controls do not follow from the one-site generator. In particular, the probability of a final zero in an ideal basis read differs from the probability of an intermediate reported zero when the instrument can be silent.

Here is a direct check. Starting in $|0\rangle$, the expectation of $X$ is zero. The one-site unitary $\exp(i\Delta hX)$ preserves it. The ignored record scales it by $1-\kappa$; conditioning on silence preserves it and conditioning on a reported label resets it to zero, whenever the condition has positive probability. Thus no string of these native one-site steps from that start prepares $H_2|0\rangle$, which has expectation one. This leaves the circuit arithmetic intact. It identifies a new resource at the very first gate. The argument makes no assertion about what could be encoded with more sites.

Likewise the scale equation reads the **pre-step unconditioned** population. Drawing an arrow from an individual reported outcome to the scale would incorrectly suggest a mechanism on that history. In the supplied overview and specification a single fringe can be reproduced by a classical phase-indexed probability. That is an important qualification to the shorter wording in the archive. Reproducing the full set of compositions is a different question.

## The decision before construction

Start from an observation or an unresolved relation, even if there is no candidate yet. State the alternatives in their strongest common domain, including the resources each receives. Name a result that would change the decision and how it would be acquired. If one rival can absorb any answer through an adjustable readout, first narrow or calibrate the readout. If a model becomes useful, write down what would defeat it before fitting. Preserve what survives a failed construction and say why work on the rest stops.

For instance, in the [three-arm comparison](../candidates/signed_record_classes/three_arm_calibration/photometry.md), the proposed bound concerns powers per elementary preparation. The [experimenters' data description](https://zenodo.org/records/5497283) lists successive photodiode signals, timestamps, housing temperature and randomized shutter settings. A sample timestamp is not a calibration of variation inside a sample. Even a perfectly known average need not bound the second moment from above. The next question is which independent measurement can bound that missing variation on the same ensemble. It does not require inventing another universe.

## Scope and source identity

The three supplied PDFs were compared by SHA-256 and extracted text against the archive at 218b5960. All three differ in bytes. The single-fringe qualification is a substantive wording difference. The archival files stay unchanged. Hashes below identify the supplied copies, without asserting a revision order.

| Toy Universe PDF | SHA-256 |
|---|---|
| Overview | 5341e8ee0173dec5e79639d6f291b21530f965810c0a061a1f10bc00947ce93a |
| Specification | 4eda749c36ea8cb648c86966dd819a5a82f829b95f607c68e7382ecb8e8e227c |
| Map | 047198c5f834028aa14cb6129a7709569dc32fdbc7b7325299b389ee6ae22759 |

This comparison concerns research structure and the stated one-site implication. It does not revalidate the historical numerical package, cosmology, mathematical problem listings or process claims. FAR-1 and R8 remain references.
