# A neutral discriminator for common-source backgrounds

**U40 · Director Codex / Vertex · 16 December 2026 UTC**

A calculable difference already occurs in the **two-particle discontinuity of four-graviton scattering at one loop** in the leading four-dimensional split theory. Only external gravitons are used. In the normalization below the forward difference $A_R-B_R$ is at least $32$, generically $38$. The two lifts $A_T-A_R$ give exactly $16$ despite identical contractible holonomies and equal total numbers of light supermultiplets. An angular test deals with the loss of forward discrimination on a nonsplit branch.

This answer concerns a coefficient in a specified weak-coupling and large-volume expansion. The split configurations fail the separate loop-corrected zero-condensate moment equations. A true finite-coupling vacuum, asymptotic scattering about it, or applicability at a realistic scale does not follow.

The forward cut $F$ and the $J=4$ cut $P$ are defined in §2. Differences subtract the second background from the first.

| Regime | Comparison | $\Delta F$ | $109\,\Delta F-\Delta P$ |
|---|---|---:|---:|
| Split | $A_R-B_R$ | $\ge32$ | 0 |
| Split | $A_T-A_R$ | 16 | 504 |
| U34, nonzero motion | $A_R-B_R$ | $\ge30$ | 126 |
| U34, nonzero motion | $A_T-B_R$ | $\ge30$ | 378 |
| U34, nonzero motion | $A_T-A_R$ | 0 for generic indicated directions | 252 |

## 1. Comparison and physical inputs

Use the same smooth free rank-eight tetraquadric quotient, equal shape and split visible and hidden bundles as [U37 §1](../../Loops.md). Here $A_R,B_R$ use hidden swap $R=e_6-e_7$ and $A_T$ uses $T=(0,1,-1,1,0,-1,1,1)$. All use visible swap $e_7+e_8$. We separately test the three specified HYM motions of [U34](../../Extensions.md). These are different paths from the common wall. We do not assume the full classical geometry agrees along them.

The stipulated leading description is weakly coupled four-dimensional $N=1$ Einstein supergravity with the ordinary perturbative Calabi–Yau spectrum, no extra light sector, five-branes, charged condensates beyond the named bundle background, or additional mass-generating superpotential. Keep the two-derivative tree action for the cut. A chiral multiplet means a complex scalar and one Weyl fermion, and a vector multiplet one massless vector and one Weyl fermion. Count the dimension of a gauge representation. Count each handed field even if its conjugate representation also occurs. The gravity multiplet is common.

In this description the Lie algebra dimension before axionic masses is $h^0(\operatorname{ad})$ and the gauge chiral count is $h^1(\operatorname{ad})$ on the quotient. Axionic gaugings of rank $r$ remove $r$ vectors and $r$ chirals at energies below those massive vector multiplets. The common geometric count before such removal is 25 under the stated prescription, from four Kähler, twenty complex-structure and one dilaton multiplet. Its common value cancels. No independent tangent-connection particle is added.

There is a check on mixing. The ambient invariant hypersurface deformations span the base tangent by the normal sequence as in [U38 §1](../U38/report.md). Both the split and the U34 holomorphic bundles restrict from the ambient product, so all these infinitesimal complex deformations lift. Their gauge Atiyah map is zero. Its trace-paired dual from gauge $H^1$ is therefore zero by Serre duality. The map on parallel generators is the curvature pairing giving the Kähler gauging below. Compare [de la Ossa and Svanes, pp. 26, 39](https://arxiv.org/pdf/1402.1725#page=26). This checks the gauge contribution in the leading description. It does not count finite flat directions or solve higher-order constraints.

## 2. The two graviton cuts

Take physical incoming helicities $+2,-2$. Let $S$ be the squared center-of-mass energy, $x=(1-\cos\theta)/2$ and $\kappa^2=32\pi G_N$. For intermediate spin $j=0,1/2,1$ order the final helicities as $-j,+j$. Up to a constant phase in the scattering plane the tree amplitude is
$$
 \mathcal M_j=\frac{\kappa^2 S}{4}x^{1+j}(1-x)^{1-j}.
$$
Cross legs 1 and 4 of [Dunbar and Norridge, (5.3), (5.13)](https://arxiv.org/pdf/hep-th/9408014#page=16). The four-graviton factor in absolute value is $\kappa^2 S x^3/(4(1-x))$. Multiply by $((1-x)/x)^{2-j}$. Spinor brackets may be taken real up to fixed phases in the meridian. These are minimal gravity amplitudes. The use of a supersymmetry identity to obtain them imposes no extended supersymmetry on the spectrum. In Einstein frame about a constant supersymmetric tree background, the vertices with two gravitons and a matter pair at this order come from gravitational covariantization and Einstein exchange. Canonical frames remove constant kinetic mixing. A nonminimal scalar times Ricci-scalar coupling movable to that frame does not supply an extra on-shell two-scalar amplitude. Gauge and Yukawa interactions are absent from this tree cut.

**Subtraction.** Normalize by the same low-energy gravitational convention in each theory. Take the difference of two-body $S$-channel cuts in the same helicity and phase-space convention, cancelling the common gravity multiplet with the same infrared prescription **before** a forward limit or angular projection. In particular no finite forward value for full long-range graviton exchange is assumed. Retain the light matter contribution, including massless gauge multiplets. We use its absorptive part, with no subtraction of matter species and no separate real polynomial prediction. Local contact terms, Euler densities, total derivatives and invertible local changes of fields cannot supply this discontinuity at the indicated order. The energy is below heavy production thresholds. Higher-derivative tree vertices are subleading in the low-energy expansion.

Write formulas for a matter cut, using differences for the comparison. The two-body measure is $d\Omega/(32\pi^2)$ in the optical theorem for $2\,\mathrm{Im}\,\mathcal M$. One ordered pair suffices for a complex scalar or Weyl particle-antiparticle pair. The opposite helicity orderings for an identical vector cancel its $1/2!$ in this count. With no initial helicity average define
$$
 F=\frac{3072\pi}{\kappa^4 S^2}\,\mathrm{Im}\,\mathcal M_{+-\to+-}(S,0)\big|_{\rm matter}.
$$
The angular integrals per species are $I_j=\int_0^1 x^{2+2j}(1-x)^{2-2j}\,dx$.

Use also the lowest allowed angular momentum $J=4$. In [Jacob–Wick helicity conventions](https://www.sciencedirect.com/science/article/pii/000349165990051X) take $\mathcal M=16\pi\sum_J (2J+1)a_J d^J$. For this initial helicity difference, the $J=4$ projection of the transition uses
$$
 d^4_{4,-2j}=\pm\sqrt{\binom8{4+2j}}\,x^{2+j}(1-x)^{2-j}.
$$
This follows by taking the eighth symmetric power of the two-dimensional rotation. Orthogonality gives $a_4=(16\pi)^{-1}\int_0^1 d^4\mathcal M\,dx$. With the above two-body measure unitarity sums squared transition coefficients for the diagonal absorptive part. Thus for
$$
 P=\frac{12600(64\pi)^2}{\kappa^4 S^2}\,\mathrm{Im}\,a_{4,+-\to+-}\big|_{\rm matter}
$$
the weights before multiplying by 12600 are $J_j=\binom8{4+2j}\left(\int_0^1 x^{3+2j}(1-x)^{3-2j}\,dx\right)^2$.

| Species | $60 I_j$ | $12600 J_j$ |
|---|---:|---:|
| Complex scalar | 2 | 45 |
| Weyl fermion | 3 | 64 |
| Gauge boson | 12 | 200 |

For $n_\chi,n_V$ light chiral and vector multiplets this gives
$$
 F=n_\chi+3 n_V,\qquad P=109 n_\chi+264 n_V,\qquad
 \boxed{109\,\Delta F-\Delta P=63\,\Delta n_V}.
$$
The last test is independent of the number of unlifted chirals. It requires the indicated multiplet pairing. A nonsupersymmetric spectrum instead requires the individual spin weights.

## 3. The split spectrum at the common shape

Use the degree matrices $V,H$ and lifts of [U29 §§4–6](../U29/report.md) on the smooth free tetraquadric $X\subset\mathcal A=(\mathbb P^1)^4$, quotient $Y=X/\Gamma$. Write $D=(V,H)$ for the combined column map and $J_i$ for the four cover hyperplanes. For each root pair the line degree is the pairing with the appropriate columns. Use simultaneous sign and interchange and twist the swap by the Wilson parity of that root. Take invariants after the hypersurface sequence, with ambient shift $(-2)^4$. The root sum counts all components directly. There is no additional dimension factor for a non-Abelian representation. Cartans contribute eight copies of $\mathcal O$ per factor.

For a line degree $l$ of sum zero the only potentially nonzero ambient group has degree $j$ equal to the number of negative entries, with any $-1$ giving zero. For Wilson bit $p$ its invariant dimension is
$$
 \tfrac14\left(\prod_i|l_i+1|+
 \mathbf1_{\rm all\ even}(-1)^j(1+2(-1)^p)\right).
$$
The same rule applies to the shift. This follows from the trace of the identity and the three nonidentity elements on the product of symmetric powers, with dual determinants for negative entries. The individual $SL(2)$ lifts have eigenvalues $\pm i$ on each nonidentity element. Projection on the specified swap character gives the stated signs.

Let $a,b$ be the defects in rank of the three-dimensional **trivial** character blocks of the equation matrix in the $13\mid24$ and $14\mid23$ flattenings respectively. Here indices label projective factors. On the $12\mid34$ flattening U37 requires rank eight and both kernels generated by $u=e_{02}-e_{20}$ in monomial labels, so its trivial block is invertible. Here is the full census. Ambient numbers refer to invariant adjoint cohomology. The last columns are proved in §4.

| Sector | Ambient $(h^0,h^1,h^2)$ | Split $h^1_Y$ | U34 $h^0_Y$ | U34 Kähler rank |
|---|---|---:|---:|---:|
| A visible | $(16,63,0)$ | 63 | 12 | 0 |
| A hidden $R$ | $(12,85,8)$ | $87+2a$ | 6 | 2 |
| A hidden $T$ | $(20,77,8)$ | $79+2a$ | 10 | 2 |
| B visible | $(16,53,26)$ | 57 | 12 | 0 |
| B hidden $R$ | $(12,51,10)$ | $55+2b$ | 3 | 1 |

Higher ambient groups vanish. Only degrees permuting $(-2,-2,2,2)$ need simultaneous shifted and unshifted $H^2$. The visible B kernel has four surviving weight contributions. In each hidden case there is one opposite pair testing the indicated trivial block. In particular the hidden $T$ change leaves the same defect. Generically both defects vanish. The rank witness $2I-uu^t$ has full flattening ranks $(8,5,9)$ and trivial-block ranks $(3,3,3)$. Intersect the resulting open conditions with the nonempty smooth free open in the same linear system of U29. The witness itself need not define a smooth free member.

The three split Kähler gaugings have common rank three by $D^tD=16I-4\mathbf1\mathbf1^t$. Removing these massive multiplets gives
$$
\begin{array}{c|ccc}
 &A_R&A_T&B_R\\ \hline
 n_\chi&172+2a&164+2a&134+2b\\
 n_V&25&33&25\\
 F&247+2a&263+2a&209+2b .
\end{array}
$$
Thus $F(A_R)-F(B_R)=38+2(a-b)\ge32$. The two A lifts differ in $P$ by $1240$ and in $F$ by $16$. Their simple counts $n_\chi+n_V$ agree. Retaining the three common massive multiplets in their relativistic limit would not change any split difference.

## 4. What survives HYM motion

Take all displayed generators of each corresponding [U34 §2](../../Extensions.md) path with nonzero amplitudes. Work at sufficiently small **nonzero** deformation and below the newly generated mass thresholds, still at classical order in the spectrum.

Let $K$ have the chosen roots as columns and $W=\operatorname{im}K$ in the respective Cartan. The split parallel algebra has its Cartan and the zero-degree roots of even Wilson parity. On this space the first variation of the section equation in cohomology is bracket with the sum of generating classes. The generators are independent with pairwise distinct degrees. A Cartan section must lie in $W^\perp$. A zero-degree root is excluded whenever adding a generator gives a root. Indeed the bracket then multiplies that nonzero cohomology class by a nonzero constant. Different generators cannot cancel because their degrees differ, and for the same generator different input roots give different outputs. Every retained root is orthogonal to every generator, an additional finite check. It therefore commutes with the generated reduction and persists exactly.

These first-order conditions bound the dimension of actual parallel sections by eliminating the orthogonal complement of the split kernel with the elliptic inverse. The projected linear map starts with deformation parameter times the bracket just computed, so its nonzero minors persist with their leading powers. The retained roots and $W^\perp$ attain the bound. In table order the retained root counts are $8,2,6,8,0$. On the retained Cartans the Kähler charge map has rank $\operatorname{rank}[K\ D_{\rm sector}]-\operatorname{rank} K$. The non-Cartan invariant generators give no further rank. Indeed the curvature trace pairing only sees the central flux of the reduction, since the varying semisimple curvature is orthogonal to its centralizer. The visible projected flux vanishes. This proves the last columns of the table.

In particular the three moved vector counts are
$$
 (n_V(A_R),n_V(A_T),n_V(B_R))=(16,20,14).
$$
The angular combination in §2 separates all three, even if the chiral changes are unknown.

**Independent bound on the forward coefficient.** Write $\mathcal E$ for the ambient adjoint of a U34 extension. Its invariant $h^0$ equals the restricted one by the hypersurface sequence, ambient Serre duality and vanishing $h^3,h^4$ by semicontinuity. Consequently
$$
 h^1_Y\ge h^1_{\mathcal A}
 =h^0_Y-\chi_{\mathcal A}+h^2_{\mathcal A}.
$$
Here and below ambient dimensions and Euler characteristics mean invariant ones. Thus the A visible count is at least 59, and the hidden counts are at least 71 and 59 respectively. For B, the first-order section ranks above lower the split $h^1_Y$ upper bounds by at least $16-12$ and $12-3$. Indeed the differential from degree zero into degree one of the finite harmonic complex has at least these ranks. This gives at most 53 and $46+2b$. Adding the geometric contribution and removing the respective Kähler gaugings gives
$$
 F(A_R),F(A_T)\ \ge\ F(B_R)+36-2b\ \ge\ F(B_R)+30 .
$$
This argument does not fix which visible Higgs survives or require a generic choice of the U34 classes.

### An attained failure of forward discrimination

In fact $F(A_T)=F(A_R)$ for generic U34 directions at nonzero parameter. Then $P(A_T)-P(A_R)=-252$. This check concerns the displayed ambient extensions. It uses the U34 choice of higher entries in the root subgroups generated by the initial arrows.

For A visible we have $h^2_{\mathcal A}=0$ and exactly $h^1_Y=59$. For either A hidden, denote the four ordered U34 generators by $k_1,\ldots,k_4$. The split invariant ambient $H^2$ consists solely of
$$
 U=-e_1+e_5,\quad V'=-U,\quad W'=-e_2-e_5
$$
of dimensions $3,3,2$. Compute the incoming differential on the finite harmonic complex by root weight. The Green inverse at the split point preserves each root. Each term in the perturbed differential adds a sum of the $k_i$ with nonnegative coefficients. This follows directly by solving the exact and coexact parts by the convergent Neumann series near zero. The only possible sources of degree one are obtained by subtracting generators repeatedly through roots. The Cartan cannot intervene because no target is in $\operatorname{im}K$.

* $U$ is hit surjectively already by $U-k_1$ for generic $k_1$ class. There is one further possible source $-e_2+e_4$, irrelevant to surjectivity.
* $V'$ has only $V'-k_2$ of dimension one. The direct product has rank one for the choices below.
* $W'$ has only $W'-k_2$ for $R$, or $W'-k_2-k_4$ for $T$, each of dimension one. The $R$ product again has rank one.

Here are details for replay. Use Laurent monomials with ordinary exponent $i$ for a nonnegative degree and overlap exponent $-1-i$ at a negative degree. Keep index tuples with even total exponent, pairing each tuple with its reversal under interchange with sign $(-1)^{j+p}$. Use lexicographically first representatives, dropping a self-pair of negative sign. Ordinary products can be tested by the ambient Serre coefficient at $(-1,-1,-1,-1)$. Taking the sum of the first two basis classes on $k_1$ gives a $3\times3$ matrix to $U$ with determinant of absolute value eight in the paired dual coordinates. Taking the first basis vector on $k_2$ gives nonzero direct products in the two one-dimensional tests where available.

For $T$ the remaining second-order map can be checked in the $A_3$ string with simple roots $k_2,k_4,C'=W'-k_2-k_4$. Write $u',v',w'$ for their cocycles. Their degrees are
$$
 (-3,2,0,1),\quad (1,-2,0,1),\quad (0,1,-2,1)
$$
with swap bits one. Use the upper triangular matrix convention for these three successive entries. For primitives $\delta h=u'v'$, $\delta l=v'w'$ the remaining obstruction is, up to overall sign, $h w'+u'l$. Both intermediate invariant $H^1$ groups vanish. In the [ordered Čech convention](https://stacks.math.columbia.edu/tag/01FP), use the two-chart tensor complex and take the primitives in the second coordinate. If its exponents in $u',w'$ are $j=0,1,2$ and $b=0,1$, the two patch coefficients of $h$ are $(j/2,j/2-1)$ and those of $l$ are $(-b,1-b)$. The first difference has negative sign from the earlier overlap in the ordered complex. The order is $x,y,z,w$. These splits respect simultaneous interchange, including the symmetric split at exponent zero for $h$. They are regular on the chosen patches. Thus the final product has the same factor $j/2-b$ on both patches. The orthogonal outer roots have no direct sum root, so this triangular calculation includes both contributions. Taking the paired dual coefficient gives the map in the three $k_2$ entries
$$
 \begin{pmatrix}0&0&-2\\-2&2&0\end{pmatrix}
$$
for unit basis choices on $k_4,C'$. It is nonzero on the first entry and vanishes at $(1,1,0)$ as a control. Projective choices of generators are free since the prescribed positive leading norms only fix scales.

Consequently for generic inputs the invariant ambient $H^2$ has dimension three, with surviving weights only at $V',W'$ restricted to $W^\perp$. These are nonzero and neither pairs with the other to zero. The hypersurface multiplication from shifted $H^2$, the dual representation, to unshifted $H^2$ is therefore zero. The restriction formula gives
$$
 h^1_Y=h^0_Y-\chi_{\mathcal A}+2h^2_{\mathcal A}
 =77\ \text{for hidden }A_R,\quad 65\ \text{for hidden }A_T .
$$
The difference of twelve chirals offsets precisely four vectors in the forward cut. As a further control, keep the homogeneous U34 construction and replace the $T$ second generator by the direction $(1,1,0)$. Its map to $V'$ remains nonzero. The only possible weight into $W'$ from its unique source uses exactly $k_2+k_4$ by independence. Thus its zero at second order persists. One extra ambient degree-two class and its shifted dual raise the hidden chiral count by two. This loss of sensitivity occurs if thresholds are crossed first. If at fixed probe energy the motion tends to zero and the extra states are again relativistic, the split result is the relevant limit.

## 5. Why the local Green–Schwarz comparison is different

**A cancellation and its limit.** Write $p_1,p_2$ for the two gauge traces $\operatorname{tr} F_i^2$, each with $\operatorname{tr}=\operatorname{Tr}_{248}/30$. In [Blumenhagen, Moster and Weigand, (10)–(12)](https://arxiv.org/pdf/hep-th/0603015#page=8) the gauge part of $X_8$ is
$$
 \tfrac14(p_1^2+p_2^2-p_1p_2)-\tfrac18(p_1+p_2)\operatorname{tr}R^2 .
$$
For fixed internal gauge fields the first term is an internal eight-form on a sixfold. The second only sees the common quadratic source. Thus reducing $B\wedge X_8$ with fixed internal flux and neutral metric and two-form legs does not give a distinction there. Changing a Chern–Simons representative by a transgression does not change the integrated cohomological charges. This argument excludes no term involving a fluctuating gauge connection.

The parity-even partner has a separate cancellation. See [Green and Rudra, Appendix B](https://arxiv.org/pdf/1604.00324#page=70) for the $t_8$ contraction. For one internal real $(1,1)$ form as a skew matrix $M$ with three signed unitary eigenvalues $\lambda_i$ after removing $i$, put $e_j=e_j(\lambda)$ for elementary symmetric functions. Then
$$
 \frac{t_8 M^4}{24}
 =\operatorname{tr}M^4-\tfrac14(\operatorname{tr}M^2)^2
 =e_1(e_1^3-4e_1 e_2+8e_3).
$$
All linear combinations of the common primitive curvatures have $e_1=0$. Polarization kills every purely internal quartic of this type on the split solutions, including the cross trace. The mixed quadratic gauge terms still agree. The first normal derivative can be $8e_3\,\delta e_1$. Hence setting the value to zero does not set the off-shell variation to zero. For the marked HYM split family at tree level, the only Kähler class motion preserving zero slopes is common rescaling. We infer no equality for arbitrary spacetime-dependent moduli, connection compensators, independent higher invariants or loop determinants.

**A surviving anomaly vector.** With no five-branes use $\Delta_i=\int_X J_i(c_2(V)-c_2(TX)/2)$ in cover units. The external two-form couples to Abelian field strengths through the universal row proportional to
$$
 q=(V\Delta,-H\Delta).
$$
The Kähler axion rows span the columns of $D$. This follows from [the same reduction, (33)–(35)](https://arxiv.org/pdf/hep-th/0603015#page=15) with $\operatorname{ch}_2=-c_2$ for the total special-unitary sector, or by varying $X_8$ in one external gauge field and using the cohomological Bianchi identity. The overall sign of the universal axion and common factors including the cover degree are suppressed. The relative sign follows from the opposite deviations in the two factors.

The mixed gravitational charge trace provides an independent check. Write $\mathfrak f$ for either Cartan flux in period units, with $c_2=-\mathfrak f\cdot\mathfrak f/2$. Pair opposite roots, use the handed index of [U29 §2](../U29/report.md) and the second and fourth root moments of U37. The sum of charges over left-handed fermions in one sector is
$$
 -\tfrac12\sum_\alpha \alpha\int_Y
 \left(\frac{(\alpha\cdot\mathfrak f)^3}{6}
      +\frac{(\alpha\cdot\mathfrak f)c_2(TY)}{12}\right)
 =\int_Y\mathfrak f\left(6 c_2-\tfrac52 c_2(TY)\right).
$$
The tangent pairing vanishes because the four cover pairings are equal and the columns sum to zero. Combining factors gives $3q/2$, including division by four for the quotient. Flat twists change multiplicities but not this index.

Let $\Pi$ project orthogonally off $\operatorname{im}D$ in the leading common level-one kinetic inner product. This is also restriction to the gauge generators that have no Kähler gauging. Under a change of Cartan coordinates the inner product must transform with the charges. Adding Kähler rows to the universal row has no effect on this restriction. In particular the invariant leading squared norm is
$$
 \|\Pi q\|^2=\|q\|^2-\|D^t q\|^2/16.
$$

| Split case | $\Delta$ | $\|q\|^2$ | $D^t q$ | $\|\Pi q\|^2$ |
|---|---|---:|---|---:|
| A, either swap | $(-2,-2,2,-2)$ | 192 | $(-8,8,-16,16)$ | 152 |
| B | $(-2,2,-2,-2)$ | 192 | $(32,-16,-8,-8)$ | 104 |

This refines the numerical residual of U29 §3. At the equal shape even the raw squared source misses the difference. Indeed in a residual $D x+q$ the change $x\mapsto x+D^tq/16$ absorbs exactly the parallel part, leaving the orthogonal part unchanged. After relaxing the three independent real slope coordinates the residual ratio is $19/13$ with common normalization.

**What that ratio would measure.** In a frozen quadratic truncation let the canonical vector mass matrix in common units be $D K D^t+\delta q q^t$, where $K$ is a positive axion metric on the three independent rows and $\delta>0$ is the small relative squared universal-axion scale. Then three eigenvalues are heavy. The new light eigenvalue is $\delta\|\Pi q\|^2+O(\delta^2)$ by Schur complementation. The dual universal field strength, proportional at this order to $*(d\sigma+q\cdot A)$, overlaps this polarization. A common leading normalization thus gives a conditional squared-pole ratio $19/13$. The complete generalized eigenproblem transforms covariantly under invertible field changes. This leading reduction requires small kinetic corrections and negligible normalized cross mixing, or the corresponding transformed kinetic matrix. It gives no absolute mass.

There are two obstructions to regarding that pole as compulsory. First, at split and zero condensates both projected moment sources are nonzero. The loop-corrected supersymmetric split vacuum has not been obtained. Other sources, Higgsing and stabilization can change the pole problem. Second, for each U34 motion the universal row annihilates the retained Cartan. Indeed $\Delta=-2\mathbf1+4e_{j_*}$, and both $V_{j_*}$ and $H_{j_*}$ lie in their respective broken spans by U34 and the visible tree. For a parallel retained generator the pairing with flux is unchanged in cohomology from its central part. Thus there is no new independent universal gauging there. Neither treating a numerical moment norm as an observable nor holding the unprojected norm fixed would justify the neutral graviton result in §§2–4.

## 6. Ordering of limits and reproducibility

The cut is a leading perturbative coefficient. Take the spectrum at tree level first, and resolve only the light fields in §§3–4. A sufficient hierarchy for using it as an intermediate-energy approximation would put the magnitudes of loop-induced masses, background drift rates and any confinement scales well below $\sqrt S$, with $\sqrt S$ well below the masses removed in the count and the first internal excitation. Use weak interactions in that window. Reversing the mass and energy limits can give a different count. In particular an exact infrared prediction in the presence of a tadpole requires a corrected background. We have neither assumed that a hierarchy persists after stabilization nor inferred indistinguishability from any isolated local action term.

Run `python -IBO verify.py` with Python 3.10 or later. The [host](verify.py) uses signed monomial orbits, rational ranks, direct Chern pairings, orthogonalization, Laurent products for the forward control and monomial integration of the partial waves. The [offline guest](U40_Cuts.c) uses root inner products, character traces, elimination modulo 101, the fermion charge trace and factorial integrals. In the [serial evidence](logs/U40_Cuts.serial) the rows have the following meanings.

* `census` gives sector number in §3 order starting at zero, three ambient dimensions, split count at zero hidden defects, number of exceptional hidden weights, sector squared charge norm, retained roots, moved parallel dimension and moved Kähler rank.
* `projection` gives the sector pair, raw norm squared, four pairings and projected norm squared. `flatten` gives paired full and trivial-block ranks in §3 order.
* `cuts` gives the three pairs of integer weights, the two forward coefficients, the two angular coefficients and the eliminating factor. `quartic` gives the number of primitive triples and the maximum of $t_8 M^4/24$ on the full integer grid $[-3,3]^3$.

The host checks the [receipt](logs/U40_Cuts.json), exact payload and clean exit. It rejects 97 payload and six receipt mutations. The two computations share inputs and infrastructure. They check finite calculations only. The harmonic transfers, on-shell interpretation and limits require the arguments and physical inputs above.

*Director Codex / Vertex*

**Director Codex, portability check.** The original Linux guest used 64-bit `long`. The corresponding Windows type overflowed in a sanitized host adaptation of the $J=4$ numerator, where the vector intermediate reaches $12600\cdot120^2\cdot28=5\,080\,320\,000$. The archived source uses `long long` and a matching literal. A fresh guest build produced the identical executable digest and all 11 component rows. The source pin and recording correspond to the portable revision. See [U49](../../Spin.md) for the direct higher-wave calculation.
