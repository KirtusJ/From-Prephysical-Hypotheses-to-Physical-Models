# Adversarial review of the rank question

Focused review · ACR Core 1.0 and Mathematics 1.0 · 22 December 2026

## G1. Target and decision

The primary question is whether one can establish the rank equality for every elliptic curve over the rationals. A proof needs a valid bridge between arithmetic rank and analytic order for every such curve, or a verified demonstration that an existing argument already supplies this. A counterexample must be a genuine curve with both invariants determined rigorously. Inability to derive a bridge leaves the target unresolved. The stronger leading-term question has its own disposition. The research programme's other work and its earlier results are held fixed.

## G2. Construction and calibration

First check the precise scope of the new claim, its statement, dependencies and verification conditions. Keep independent work separate from reliance on those claims. Consult primary mathematical sources and use mathematical physics to test mechanisms and rival predictions. A statistic on a family does not by itself identify a specific rational rank. Record what every computed quantity measures and preserve failed checks.

## G3. Adversaries

1. Replace a leading coefficient by a derivative without dividing by the factorial. Change the period, height pairing or lattice index. Test whether the apparent discrepancy is a convention.
2. Challenge any spectral positivity premise, exchange of limits and extrapolation from a finite number of moments. Require the arithmetic information used to enter explicitly.
3. Distinguish the statement of a theorem from its proof, and both from a change in public prize status. Separate exact local calculations from numerical and conditional deductions.
4. Keep false analogues and reduced statements with their scope. A failure in a more general class need not be a counterexample for elliptic curves.

## G4. Evidence and revisions

The independent work used classical inputs, including modularity, finite generation, the low analytic rank theorem and the stated conductor data. The [formal claim](Formal.md) was isolated from these inputs.

| Challenge | Observed failure or limit | Response |
|---|---|---|
| Deduce vanishing from the number of signs | 990.e2 has two excess signs | Proved a real-zero count with a double transition and enclosed its damping |
| Identify the central order by small coefficients | A split pair can share even symmetry and arbitrarily small quadratic coefficient | Counted zeros in two disks, then tested a movable pair against the Dirichlet condition |
| Use short scales or a finite derivative matrix | A wrong order can pass the bare and height tests through dimension $10^{80}$ at unit scale | Derived a two-sided asymptotic for the failure dimension of the bare test on the analytic family |
| Infer a lower bound from additive rules alone | A formal subtraction respects product relations and all rank-zero and rank-one calibrations | Identified the missing direction of a rank-two anchor |
| Trust a convenient polynomial sign pattern | Four coefficients of the shifted squared modulus are negative | Switched to interval Horner bounds and two root-squaring steps |
| Trust the first algebraic identity | The initial multiplier for an integrality witness failed Lean | Corrected it by division and replayed the identity |
| Equate file identity with formal verification | Named constants may have unchecked dependencies | Compared the serialized interface and kept the external typechecking separate |

### Mathematical physics and current literature

The reports below inform the tests. None is assumed to establish the general conjecture here.

* [Finite-conductor random matrices](https://arxiv.org/abs/1107.4426) and [a family of cusp forms](https://arxiv.org/abs/2407.14526) model statistics of low zeros. Our test counts multiplicity on a single specified curve. A density near the center cannot settle exact coincidence on that curve.
* The [collective contraction preprint](https://arxiv.org/abs/2609.37164), [collision exclusion work](https://arxiv.org/abs/2611.06245) and [Dirichlet heat deformations](https://arxiv.org/abs/2610.27343) motivate checking direction of time, axis of zeros and uniform tails. The real Laplace axis in [this calculation](Heat.md) differs from the Fourier axis in those comparisons. No deformation constant was transferred.
* [Murmurations and BSD invariants](https://arxiv.org/abs/2603.04604) motivate controls for conductor and central value. [Conditional analytic-rank moments](https://arxiv.org/abs/2607.15998) constrain a population under additional assumptions. Neither supplies the missing implication from points on a named curve.
* [Derived Heegner classes and the rank-two CM quotient](https://arxiv.org/abs/2611.09192) illustrate why a comparison of regulators, periods and leading coefficients requires hypotheses beyond equality of ranks. A restricted family and a chosen prime cannot stand in for a general leading-term theorem.

### Reproducibility

The [offline runner](checks/replay.py) was run under optimized Python with and without the Arb extension. It checks exact record agreement and 14 alterations. These cover a duplicate key, a Boolean in place of an integer, invalid polynomial shape and type, failed boundary, phase and counting conditions, two changed Taylor inputs, a zero inverse, an inaccurate quotient, a false point, a rank-deficient character list and an inadmissible prime. The checker requires the intended error, so a different crash does not pass. The [attendance log](Attendance.md) includes all failed submissions. A shared host, common mathematical assumptions and a common model family limit independence.

## G5. Disposition

* **Unresolved by this investigation.** Neither a new general proof nor a counterexample to rank equality was obtained. The external December assertion would settle the rank question if its proof and interpretation hold. The reproduced parts of that assertion are identified in [the evidence record](Formal.md). The stronger general leading coefficient over the rationals remains outside our results.
* **Supported with stated inputs.** The point-rank bounds, six local analytic calculations, real collision, one-scale equivalence, shifted test and failure estimates are mathematical results of differing verification depths. The twelve local Lean statements check selected components. They neither formalize this whole document nor certify the outside theorem.
* **Refuted as general inference rules.** Raw sign count equals central order, and finite success on these tests forces exact vanishing in the wider analytic class. The latter controls cannot change a pair while retaining every required arithmetic property.

## G6. What would change the disposition

For 234446.a1 it suffices to obtain exact vanishing of $A_2$ from arithmetic, or a rigorous exclusion of zero from its enclosure. A kernel replay plus a semantic check of the transitive definitions of the external theorem could also justify using its points-to-vanishing direction. More decimal places without such an exclusion leave the decision unchanged.

For the general question the one-scale route needs a positive bound uniform in polynomial degree on every actual curve, or an explicit arithmetic counterexample. The power of the analytic perturbation is measured only within the surrogate family. A more useful next test would use the exact Euler factors or a geometrically defined pairing to constrain that bound, with no assumption of the vanishing one seeks to prove.
