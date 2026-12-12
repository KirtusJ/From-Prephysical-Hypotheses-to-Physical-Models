# Track 15 independent claim review

The zero-field bulk-gap and trivial band-Chern claims survive. At flux 2π/3 the explicit fiber has three exact double eigenvalues. Consequently the proposed nine isolated bands and their separate integer invariants fail. The six resulting band groups give a consistent numerical replacement.

## Exact results

Take the triangular displacements (1,0),(0,1),(−1,−1), the unitary Fourier eigenbasis of the circulant coin, and source-link Peierls phases as in the attachment. Magnetic momentum k₁ is the phase across a full q-site magnetic cell; k₂ is transverse momentum. The eigenphases below are arguments of the one-step unitary. Reversing the energy convention or the axes changes labels or signs.

At zero field and α=1 the node is a cyclic permutation. The walk U cycles each rail, and the product of its three translation phases is one. Hence U³=I. Projecting the first rail into each cube-root eigenspace gives a periodic, nowhere-zero section of squared norm 1/3. The three resulting line bundles have zero Chern number. Moving to α<1 multiplies U on the right by exp(−iδP), with P a fixed rank-one Fourier-mode projector and δ=2π(1−α)/3. Each eigenangle decreases with speed between zero and one by the unitary Hellmann–Feynman identity. As long as α>0 the three disjoint arcs of width δ remain separated, so homotopy preserves Chern zero. At k=0 the coin eigenvalues attain one limiting pair of arcs. Shifting both momenta by 2π/3 rotates the entire spectrum by a cube root, establishing the same minimum for each global gap. All three gap widths are exactly 2πα/3.

For q=3, α=0 and (k₁,k₂)=(π/3,π/9), let z=exp(iπ/9). The nine-dimensional fiber over the 18th cyclotomic field has characteristic polynomial

    (λ³−z³)(λ³−z¹²)².

The double eigenangles are 4π/9, 10π/9 and 16π/9. Running exact_touch.py checks the entire characteristic polynomial without rounding. No branch cut separates two bands through a common eigenvalue.

## Numerical checks

The independent reconstruction in check.py uses grids of 24, 36 and 60 momenta per direction and searches for a common gap before assigning band labels. At q=2 the cyclic Chern list alternates −1,+1 and the sampled minimum gap is π/6 for each grid. At q=4 the list (1,−3,1,1) repeats three times and the minimum sampled global gap is 0.1192191. These are finite-grid results. For q=3 the 24- and 60-point grids miss the double eigenvalues and return the claimed individual sequence, while the 36-point grid hits the degeneracy and produces inconsistent individual numbers. Grouping the touching pairs and keeping the remaining singletons gives the sequence (−1,+1) repeated three times on all three grids using determinant overlaps for the rank-two groups. Proving all intergroup gaps and a general Diophantine sequence would require further analysis. [Fukui, Hatsugai and Suzuki](https://doi.org/10.1143/JPSJ.74.1674)

## Flux, edges and physical interpretation

The counterclockwise triangular holonomies are exp(iΦ/2) with the specified orientation. The two closed forward-step paths go around opposite orientations and therefore have opposite signed exponents. Increasing Φ by 4π preserves every link, while increasing it by 2π multiplies the link phases by (1,1,−1). On the infinite lattice the latter transformation equals multiplication by exp(iπ/3) per step combined with the site gauge G(x,y)=exp(−iπ(x+y)/3). It shifts Bloch momenta and rotates quasienergies. Localized-source, equal-time comparisons with consistently transformed ports cannot distinguish the two. An independent phase reference can compare an absolute triangle phase. The single unqualified number 1.1434 radians lacks a fiber and spectral-distance definition.

The winding of a specified continuous two-dimensional drive depends on its full micromotion. Zero Floquet-band Chern numbers and one set of strip slopes do not determine its absolute value. A signed crossing count over a complete boundary-momentum cycle or an explicit evolution and its gap winding would test the anomalous-edge interpretation. The boundary scattering matrix, injected packet, spatial bins, defect support and times needed to reproduce the listed strip currents and transport percentages are absent from the attached prose. Those percentages are restricted even on their own terms to the specified finite geometry and single defect. At α=0.85 the reported percentages total 95.55%, leaving 4.45% outside the listed terms. [Rudner et al.](https://doi.org/10.1103/PhysRevX.3.031005)

The comparison to twisted bilayer graphene is physical background. De Beule, Dominguez and Recher treat two co-propagating channels per valley and spin and examine the symmetries that allow a gap. Agreement of the three-rail model's invariants with a transport experiment has not been established. [Network model](https://arxiv.org/abs/2005.05352) · [Effective Floquet model](https://arxiv.org/abs/2011.12989)

Run python exact_touch.py (SymPy), and python check.py (NumPy) from this directory. results.json records the numerical output. All results use an independent reconstruction from the provided text; the two named author scripts were not supplied in this attachment.
