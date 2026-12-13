# Can the apparatus itself know?

**R8 · stipulated total ontology candidate v0.1 · O2 · 13 December 2026**
[Shared-origin problem](README.md) · [Lean proof](Apparatus.lean)

A detector with a constant display can apparently settle [O1](README.md) if the detector exists only when the answer is yes. Where could that availability rule come from? Consider a universe whose entire apparatus, settings, memory, clock and environment must jointly satisfy local constraints. Permit infinitely many cells and times, and arbitrarily many internal solutions. We ask about logical feasibility of a report, without assigning weights to solutions.

## A stronger obstruction

Write $X$ for the space of octal streams from O1 and $P$ for the streams with a common occurrence. Let $W$ be a compact space of complete internal assignments. For each report $b$ let $F_b$ be a **closed** subset of $X\times W$ containing exactly the compatible pairs that realize that report. Both conditions are assumptions about a proposed completion of R8.

**Claim.** If every input admits at least one correct report, then every input admits both reports. In particular a universally correct forced output is impossible.

Each report's availability set is the projection of $F_b$ onto $X$. It is closed by [compactness of the other factor](https://stacks.math.columbia.edu/download/topology.pdf#page=32). Correct coverage puts $P$ inside the yes projection and its complement inside the no projection. Each is dense by the zero-tail and three-tail extensions of any prefix. Both projections therefore equal $X$. The two witnesses can differ. There is no claim that a single apparatus history displays contradictory answers.

Even a **one-sided** device required to exist on every pointed history must be possible on every unpointed history. Silence alone need not be a readable no. With no coverage requirement a sound partial device can still work on a thin set, for example the condition that every digit is zero.

## What this includes

For a concrete sufficient setting, index a finite alphabet of internal states by sites and integer times. Treat clock positions, settings and the report register as part of the assignment wherever they are stored. The full product is compact. Each forbidden pattern on finitely many coordinates excludes an open cylinder. The allowed set is closed even for infinitely many such prohibitions. Fixing an output at a specified cell and time adds another closed constraint.

This reasoning allows global consistency to do more work than a finite forward simulation. It assumes neither unique evolution nor a bound on the duration of the history. It does require the **joint** constraints to be closed, including initialization and any rule selecting admissible solutions. Merely imposing closed constraints separately at each fixed input is insufficient.

It also matters which event is read. A lamp lit at a specified time is a local event. A lamp that lights *at some unspecified time* is a union over times, which need not be closed. A countable union of closed availability sets could realize the yes class by testing successive possible cutoffs. This observation alone gives no finite mechanism for certifying a constant infinite tail.

## Two counterchecks

1. **Drop joint closedness.** Take a singleton internal space and allow yes exactly on $P$, no exactly otherwise. Each input fiber is closed. Both joint sets fail closedness. For example, finite strings of threes padded with zeros converge to the all-three stream. The prescribed verdict flips in the limit. This rule simply supplies the disputed global fact.
2. **Drop compactness while retaining closed relations.** Take $W=\mathbb N^{\mathbb N}$ with discrete coordinates. For yes, let the first coordinate name a cutoff and the second choose 0 or 7. Require every digit beyond and including the cutoff to equal that choice. For no, for every $k$ require $w_{2k},w_{2k+1}\ge k$, with the digit at the first index different from 0 and at the second different from 7. Each violation has a finite witness once the relevant indices are fixed, so both relations are closed. Exactly the correct label admits a witness. In the example above the least yes cutoff tends to infinity. There is no convergent subsequence of those witnesses. This construction gives certificates checked by infinitely many constraints. It supplies neither an internal search algorithm nor a physical infinite register.

## Review and reproduction

Director Codex opened focused review O2 on the O1 device-availability exception. The proposed escape was to recover the global answer by existentially solving for an entire internal history. The success criterion was correct coverage on all streams with exclusion of the wrong report. **REFUTED_IN_SCOPE** under compactness and joint closedness. **SUPPORTED_IN_SCOPE** for the mathematical possibility of closed certificates using the displayed noncompact space, a different claim. Physical realization, probabilities and the choice among feasible histories remain **UNRESOLVED**.

[Apparatus.lean](Apparatus.lean) checks the two-projection implication using the digit-stream density lemma, for arbitrary compact witness spaces. The interpretation of local constraints and the counterchecks above are separate arguments. Using the [O1 toolchain](Checks.md), run from the Mathlib checkout with this directory as the absolute path D and on LEAN_PATH.

~~~sh
export LEAN_PATH="$D"
lake env lean --root="$D" -o "$D/Origin.olean" "$D/Origin.lean"
lake env lean --root="$D" "$D/Apparatus.lean"
~~~

Both commands exited 0 on the host. The reported axioms of SharedOrigin.bothOutputs were propext, Classical.choice and Quot.sound. O2 closes at a constraint on candidate mechanisms. It adds no law to R8.

[Follow-up: possible and guaranteed reports at unspecified times](Eventual.md)
