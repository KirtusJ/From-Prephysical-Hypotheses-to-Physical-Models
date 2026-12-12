# Which magnetic fields can the trapped walker distinguish?

**Candidate physical model and measurement.** Keep the two-channel triangle endpoint, a static scalar phase on each directed link of the planar triangular network, and calibrated coherent preparation and readout on the two internal channels. Allow spatially varying link phases. The result below is an inverse problem within this model. The [published junction](https://arxiv.org/pdf/2005.05352) provides the two oriented loop channels. The feasibility of independent phase references in a graphene device remains unverified.

## What is measured

Write H(f) for the product of the three link phases **in the walk direction** around face f. One family of faces is traversed counterclockwise and the other clockwise. The three-tick internal return on either side of a directed link e is diagonal with entries −i H(A) and −i H(B), where A and B are the two triangles containing e. Their loop paths have e as the last link into the analyzed junction. Measuring both Pauli quadratures on an equal input determines the ratio R(e)=H(A)/H(B), with the sign fixed by the calibrated orientation. Each directed edge can be selected by choosing the launch junction and rail.

In terms of physical counterclockwise Wilson phases, R(e) is their **product on the two adjacent faces**. The shared edge cancels. Thus the uniform-field result recovers signed primitive-cell flux phase modulo 2π. For a varying field it measures a rhombus and does not give either individual triangle flux.

## Reconstruction and a counterexample

Suppose two fields agree on all these complex comparisons. Then H′(A)/H(A)=H′(B)/H(B) on each compared edge. Following a path in the connected face-adjacency graph shows H′(f)=K H(f) for one common unit phase K. Conversely, every such multiplier preserves all comparisons. In counterclockwise conventions the change is K on one face family and its inverse on the other. For exact data, a spanning tree of comparisons and one known face phase reconstruct all face phases by multiplication, without choosing phase branches. Extra comparisons test consistency around dual cycles. Disconnected observed regions each require an anchor unless additional field constraints connect them.

On the full simply connected plane this also characterizes the undetermined link assignments. Choose c with c³=K and divide the quotient links by c. Every triangle then has unit product, so every finite closed path has unit product, by cancellation of shared edges on the enclosed triangulation (using inverse phases on backward edges). Products along paths from a basepoint define a site phase g, independent of path. Hence

$$L'_{v\to w}=c\,g(w)L_{v\to w}\overline{g(v)}.$$

With corresponding conventions for phase-sensitive preparations and analyzers, the two step operators differ by site conjugation and a common tick phase. In the special case g=1 the density matrices agree at each fixed tick for *every* preparation and every measurement on the walker, for any fixed coin. This equality follows because every history of t ticks acquires exactly cᵗ. On a torus triangle products can additionally miss two independent winding phases. Anchoring a triangle does not determine them. [Cycle fluxes and site gauge](https://msp.org/apde/2013/6-5/apde-v6-n5-p08-s.pdf) · [Periodic lattice gauge variables](https://doi.org/10.1103/PhysRevD.102.094515)

For an explicit counterexample, multiply every directed link by exp(iπ/6). Each directed loop acquires i. The physical counterclockwise triangle flux phases therefore shift by +π/2 and −π/2 on adjacent faces. All equal-tick walker probabilities are preserved. Even among *uniform* fields, increasing Φ by 2π multiplies both directed triangle products by −1. Resolving the two half-cell fluxes therefore calls for more information than the original signed-flux formula supplies.

## Finite clocks

With the phase alphabet μ_m, any K in that alphabet can be hidden: multiply only east-going links by K. Every directed triangle traverses exactly one east edge. At fixed tick, fixed initial site and fixed final site, every path also uses the same number of east moves, because displacements and total ticks determine all three direction counts. Thus site-local preparation and site-local detection retain this ambiguity at any tick.

If one insists that *both* the site gauge and the common tick phase belong to μ_m, the factorization above requires K to be a cube in μ_m. This condition is also sufficient by the same path construction. For m=6 the cubes are ±1. Choosing K=exp(2πi/6) therefore gives indistinguishable local readouts even though the two assignments cannot be related by sixth-root site phases and a sixth-root tick phase. The distinction is between an allowed rephasing in the stipulated alphabet and the actual information in a measurement.

## An operational way to recover the missing phase

A coherent reference arm that stays at the same junction for three ticks, bypasses the unknown links, and has a known dynamical phase makes one H(f) observable. Interference in two calibrated quadratures determines that complex face phase. This adds a physical control: a second copy of the same three-tick walk would acquire the same hidden multiplier. The anchor plus connected comparisons reconstructs every signed triangle flux, modulo 2π. [Coherent control and implementation-dependent phases](https://arxiv.org/abs/1309.7976)

For a spatially varying 24th-root link field, PCP-OS evaluated both readouts before and after the π/6 link shift. At one analyzer setting the two-loop detector reported 0.893746 for both fields. The triangle-versus-idle detector gave 1.000000 and 0.500000. The guest sums loop phases starting just before the shared link; cyclically rebasing the same scalar products just after that link gives the shared-final-link convention above. An independent complex calculation matched the 384 probabilities to within one part per million. These are simulated detector probabilities under the specified controls. [Guest source, plot and run receipt](flux_reference)

![Relative loop comparison and calibrated triangle reference](flux_reference/flux_readouts.svg)

**Verification.** [Lean](FaceFlux.lean) checks equality up to one common multiplier on a connected comparison graph and uniqueness after anchoring. The [sixth-root reconstruction](face_reconstruction.py) recovers 72 triangle products from 96 exact comparisons and one anchor, detects a deliberately inconsistent comparison, and verifies all six invisible shifts. The planar link classification and finite-clock factorization are written proofs.
