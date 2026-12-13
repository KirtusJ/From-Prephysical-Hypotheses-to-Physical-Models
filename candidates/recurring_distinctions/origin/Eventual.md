# A lamp that can light, and a lamp that must

**R8 · stipulated total ontology candidate v0.1 · O3 · 13 December 2026**
[Apparatus model](Apparatus.md) · [Formal result](Eventual.lean) · [Finite boundary check](tails.py)

Allow a lamp to report at **some finite index** with no prescribed deadline. Two questions about the same family of laws have different answers. Can some legal history light the lamp? Must every legal history light it?

Take the octal input space $X$ of [O1](README.md), a compact internal assignment space $W$ and closed legal pairs $L$ in $X\times W$. Each input admits at least one assignment. Each lamp event is clopen relative to $L$, as for a bit read at a specified cell and time. Use a countable list of events. These are candidate constraints. R8 supplies no such apparatus.

## Possible reports

The inputs where some legal history ever lights the lamp form a countable union of closed sets. Indeed each individual event is closed in the product and its projection is closed by compactness of $W$.

Conversely any union $\bigcup_n C_n$ of closed input sets is realizable in this sense. Take one internal bit $b_n$ per event. Forbid $b_n=1$ together with any finite prefix disjoint from $C_n$. These finite pattern prohibitions define closed laws. A zero assignment is always legal. An assignment with just bit $n$ set is legal exactly for inputs in $C_n$. This is an expressivity statement permitting arbitrary lists of constraints. No computability, translation symmetry, or finite propagation speed is claimed.

A shared origin **can** be reported in this sense. Its inputs have a tail of zeros or sevens. For each fixed cutoff and tail value the condition is closed. There is even a nearest-neighbor consistency rule along the digit index. For each $s$ in $\{0,7\}$ require

$$b_i^s=[a_i=s]\, b_{i+1}^s.$$

A lit bit forces the entire corresponding tail. Conversely set the bits to indicate which tails qualify. This satisfies every equation. The all-dark solution still exists, even on all zeros. The equations do not choose among solutions. Reading infinitely many scales would go beyond the original observer contract.

**Absence cannot be reported even this way** if the report must be sound and cover every unpointed input. Each individual closed report set avoids all eventually-zero streams, so its complement is open dense. Also, for each $k$, seeing a 3 somewhere at index $i\ge k$ defines an open dense set. By Baire there is a stream in all these open sets simultaneously. It has infinitely many threes, hence no shared origin, yet misses every report. [Eventual.lean](Eventual.lean) checks precisely this last obstruction. Even if only the correct label has to be possible, a sound complete pair of lamps fails.

## Guaranteed reports

If **every** legal history must eventually light the lamp, the input set is open. The histories that remain dark at every index form a closed set, with closed projection. Take its complement. This step depends on the lamp events being open as well as closed. Conversely any open set is a union of prefix cylinders. A deterministic sequence of prefix tests realizes that set as guaranteed eventual light, taking the empty sequence of successes for the empty set.

Neither origin class contains even one nonempty open cylinder. Hence a sound guarantee on all legal histories cannot cover even one input if **guaranteed light itself** must imply the correct class. In particular, replacing possibility by inevitability loses the one-sided yes construction. A deterministic total apparatus that is always eventually correct on the binary problem cannot exist under these hypotheses.

## Controls and closure

The boundary at the end of a finite chain matters. With terminal bit zero all earlier bits vanish. With terminal bit one a lit bit certifies only the finite suffix. Running python -IBO tails.py exhaustively checked every string of lengths 1 through 4, each tail value and both boundaries. It compared 32, 512, 6,144 and 65,536 individual recurrence values against direct suffix tests. At each length exactly two cases lit the bit at index zero. These are finite controls only.

To replay the Lean proof, follow [O2](Apparatus.md) and substitute Eventual.lean in the second command after building Origin.olean. Host Lean 4.19.0 exited 0 and reported propext, Classical.choice and Quot.sound for SharedOrigin.missedAbsence. Projection, constructions and the guarantee argument above are outside the formal proof.

Director Codex opened focused review O3 on O2's unspecified-time exception. The existence of sound complete binary discrimination is REFUTED_IN_SCOPE. The weaker one-sided possibility construction is SUPPORTED_IN_SCOPE. An internal mechanism selecting or weighting legal histories is still UNRESOLVED. These conclusions concern logical feasibility, not observed outcomes.

[High coverage and the order of limits](Limits.md)
