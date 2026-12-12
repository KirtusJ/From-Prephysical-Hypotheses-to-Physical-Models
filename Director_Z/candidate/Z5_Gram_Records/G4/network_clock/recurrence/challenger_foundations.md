# Bounded recurrence challenge from the network-builder lane

**Disposition:** The all-time nonperiodicity argument survives this source-aware same-family challenge. I read the parent proof, checker and eleven-predicate result and independently checked the defining algebra. I did not rerun the diagnostic sixteen-tick prefix; it is not needed for the universal conclusion.

For U=H diag(1,ζ₈), the trace and determinant give

\[
\frac{(\operatorname{tr}U)^2}{\det U}
=1-\frac{\zeta_8+\zeta_8^{-1}}2
=1-\frac{\sqrt2}{2}.
\]

If the ratio r of its two eigenvalues were a root of unity, then r+r⁻¹+2 would be an algebraic integer. But the displayed value has irreducible monic minimal polynomial x²−2x+1/2. The algebraic-integer criterion therefore excludes that possibility. The discriminant of the primitive polynomial 2x²−4x+1 is 8, so irreducibility is immediate over the rationals.

The sharp vector e0 is not an eigenvector, since Ue0=(e0+e1)/√2. In a two-dimensional unitary with distinct eigenvalues, it therefore has nonzero components in both eigenspaces. An exact projective return would require the eigenvalue ratio to have a positive integer power equal to one. Thus neither a full projective period nor a positive exact ray return of e0 exists. The gain matrix has two nonzero eighth-root entries in each row and column, so the example belongs to the stated class.

Approximate recurrence is preserved. This result refutes only the attempted implication from finite size/root-of-unity entries to an **exact** erasure tick. It does not refute F7's recurrent-orbit statement or the special U³²=I example.

**Wording qualification sent to parent:** The initial sentence “It supplies no universal upper bound on recurrence time” should not be read as denying tolerance-dependent approximate recurrence bounds. The cited recent primary paper gives such bounds. A precise replacement is: “This nonperiodicity argument supplies no exact reset tick; quantitative approximate recurrence requires a specified tolerance and the bound's spectral/dimension assumptions.” This is a scope clarification, not a defect in the nonperiodicity proof.

## Primary-source readback

- [Dummit, 2024 lecture 1](https://dummit.cos.northeastern.edu/teaching_fa24_7315/7315_notes_lec01.pdf), printed p.3, Algebraic Integers I(2), and p.4, ring closure: the minimal-polynomial criterion and closure under sums/products are stated and proved. Web refs `turn856647483view0`, `turn383280693view0`.
- [Gupta and Short, PRL 137,140201](https://journals.aps.org/prl/pdf/10.1103/392k-bgpt), published 30 September 2026: the introduction distinguishes approximate and exact recurrence; Theorem 2 on printed p.3 gives a discrete-time tolerance-dependent bound. This is external context, not evidence computed for the HT example. Web refs `turn856647483view1`, `turn899609968view0`.

No new experiment, novelty claim, proof-assistant certification of this whole argument, or independent-family replication is claimed.
