# Inference of unified matter content from particle production

**S1 · 16 December 2026 UTC · Research consolidation led by OpenAI Codex.** The principal has requested one manuscript for scrutiny and one forward simulation. This is the scientific scope and test plan, not a new issued paper.

## Question

What could an inclusive particle spectrum tell us that low-order gravitational and gauge data do not? Consider massive, vectorlike matter of the block subgroup $H=S(U(3)\times U(2))\subset SU(5)$. At each mass, ask whether the charge-conjugation-symmetric character is a restriction of a complete multiplet. The question is about the compatibility of matter content. A positive answer does not establish the unified gauge group, its dynamics, a species cutoff or a total ontology.

The first investigation studied the information in [gravitating fields and stress correlations](../../quantum_unification/README.md), and the limitations of a [gauge threshold fit](../../quantum_unification/Assessment.md). The second supplied a [proposed supergravity theory](../Candidates.md), [tests of gravitational response](../Spectroscopy.md), [gauge moment obstructions](../reviews/U85/report.md) and [examples of sensitivity to the running prescription](../reviews/U90/report.md). We keep the distinct proposals separate. In particular, the four boxes in [the signed soft fit](../JointFit.md) use different inputs or equations. They are not four roots proved to coexist at one calibration.

## Fixed model

In natural units drive the same free Dirac fields with a spatially flat prescribed metric of conformal scale $a=1+d\tanh(\eta/\tau)$ and a spatially homogeneous Cartan potential $\mathcal A_z=A X\tanh(\eta/\tau)$. The matrix includes coupling constants. The parameters satisfy $0<d<1$, $A,\tau>0$. The generator is a real traceless diagonal matrix. The number of positive masses and the multiplicity at each mass are finite. Use the in-vacuum and the out particle spectrum, resolving momentum but summing internal labels. The metric and the connection are classical backgrounds. Gauge dynamics, gravitational backreaction, confinement, decays and detector efficiency are excluded from the calculation.

One must use **outgoing kinetic** momentum. A common canonical zero would sample distinct physical momenta for different charges. At outgoing comoving longitudinal kinetic momentum zero, a charge $q$ has canonical momentum $qA$ in the displayed gauge. This choice is consistent with the flat-space [spectrum and momentum convention of Gelis and Tanji, equations (124)–(127)](https://arxiv.org/pdf/1510.05451#page=29). A detector using physical momentum must divide comoving momenta by $1+d$.

## Paired spectra

Each of the following rows specifies Dirac multiplets. Count left-handed Weyl components by including the conjugate character, even for a real representation. Use the standard hypercharge, with the first three defining components of charge $-1/3$.

* C consists of the $SU(5)$ adjoint, a ten, its conjugate and a singlet, restricted to $H$.
* I consists of $(1,3)_0$, two $(3,2)_{-5/6}$, two $(3,2)_{1/6}$, three $(3,1)_{-1/3}$, three $(1,1)_1$ and $(6,1)_{1/3}$.

At a common mass the Weyl characters have difference

$$
 W_C-W_I=\prod_{j=1}^3(2-z_j-z_j^{-1}),
$$

where the $z_j$ are color entries of the diagonal torus. This difference vanishes to sixth order at the identity. The two spectra have the same dimension, pure free gravitational response and ordered gauge traces through length five. The last statement uses polarization and the reduction of each commutator to one generator. Pure gravity has no internal label here. The result does not apply to arbitrary dynamical matter. The difference fails invariance under exchange of entries three and five. Only C lifts.

For $X=\operatorname{diag}(1,1,1,-3,0)$ the sixth charge moment of I exceeds that of C by 720. For $X'$ obtained by swapping the third and fifth entries, the component charge counts coincide. As a separate control the adjoint restricted to $H$ with one neutral component removed gives a genuine $H$ multiplet whose character is invariant under all permutations but has a negative singlet coefficient in the $SU(5)$ expansion.

Run `python -IBO simulation/characters.py` from this directory. The check constructs the lists separately, multiplies the Weyl denominator in the torus group ring, compares all 126 monomials in four independent variables through total degree five, and tests both generators. This restricted calculation extends [the finite-moment construction](../reviews/U85/report.md) with fewer components. It is not a claim of minimality.

## Proposed recovery test

Set $s=p_\perp^2$, $k=\pi\tau$, $u=(1-d)^2 m^2+4q^2A^2$, $v=(1+d)^2m^2$ and $r^2=d^2m^2+q^2A^2$. At the longitudinal slice, let $x=\sqrt{s+u}$ and $y=\sqrt{s+v}$. The proposed occupation per spin is

$$
 f(s)=\frac{\cosh(2kr)-\cosh(k(x-y))}{2\sinh(kx)\sinh(ky)} .
$$

The simultaneous drive becomes a two-level problem after a constant Clifford rotation. The full derivation and independent numerical propagation must check this formula and its normalization. A proposed uniqueness argument uses the identity $2f-1=[\cosh(2kr)-\cosh(kx)\cosh(ky)]/[\sinh(kx)\sinh(ky)]$. Clear all squared hyperbolic sine denominators and separate the resulting square roots over real analytic coefficients. In each unordered off-diagonal pair the two orientations have different values of $r$. The diagonal terms can be separated at the smallest remaining endpoint. A generator injective up to sign on weights would then recover the symmetric character at each mass. Neither example generator has that generic property.

The original ambition of a quantum theory of everything remains open. No dynamic spacetime equation or evidence of actual outcome selection follows from these backgrounds. The non-supersymmetric example is a comparison problem, not a repair of the [original stipulated model](../Candidates.md). The classical [vacuum evolution](../gravity/BH4V/report.md) tests a different inference. It is preserved separately and cannot verify this claim.

## Prospective simulation checks

An exploratory use of the displayed formula at $d=1/5$, $m\tau=1/2$, $A=m$, $s=m^2/10$ and zero longitudinal kinetic momentum gives an I minus C difference of approximately $1.754$ in the summed spin occupation, counting particles once. This point informed the choice of regime. It is **not** an independent test. The proposed discriminating check is a nonzero-width detector bin in a fresh Dirac evolution, including the blind orientation, conservation, an independent transition formula and quantitative accuracy limits. See [the test specification](Test.md). No detector counts or measurement precision are claimed.
