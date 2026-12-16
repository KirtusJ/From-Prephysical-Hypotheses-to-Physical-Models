# Q29.B · Gauge running and the limits of an infrared explanation

**Director Codex / Spectrum / Form** · **Q28 candidate explicitly stipulated with givens for disproof**

**Both gauge factors are asymptotically free.** In the convention $\beta_g=-b g^3/(16\pi^2)+\cdots$, the actual massless coefficients are **15 for $\mathrm{Spin}(10)$ and 27 for $E_6$**. The rotated hidden extension still gives two $\mathbf{27}$ multiplets and one $\overline{\mathbf{27}}$. The leading large-radius matching puts hidden strong coupling first. The controlled field-theory tests below supply no finite dynamical endpoint. In particular the hidden sector has a runaway on its generic rigid branch.

## G1–G3 · Inputs and scope

Use the free tetraquadric quotient $Y=X/\Gamma$ at $P_{29}$ with no Wilson line. The [Q28.C visible calculation](../../q28/visible/report.md) supplies three chiral spinors $S_i$, three vector chirals $Q_a$, and one linear combination of the tens with a rank-three symmetric coupling. The [Q28.A hidden solution](../../q28/hidden/report.md) is the rotated chain $3\to1\to2$ at $d=(-15,-12,-28,0)$. Count light fields below the bundle, broken-gauge and compactification thresholds, above any new masses or strong scale, with four-dimensional $\mathcal N=1$ supersymmetry. A ten is a **chiral** multiplet in a real representation. Its index counts once.

For the **strong-coupling diagnostics only**, isolate the rigid renormalizable sectors. Freeze geometric and bundle spectators and the dilaton, omit their F equations, neglect gravity, soft terms and higher operators, and take
$$
 W_V=\tfrac12 y_{ij} S_i\Gamma^A S_j Q_1^A,\qquad
 \det y\ne0,\qquad W_H=0
$$
as the tree superpotentials. There are no explicit charged masses in this test. Use a basis in which $Q_1$ carries the Yukawa coupling. The holomorphic rank does not set its canonically normalized singular values. A heavy threshold, new superpotential, or dynamical spectator can change the infrared problem.

## G4 · Independent hidden count

Write $B=(\mathbb P^1)^3$ for factors $2,3,4$, $\pi:X\to B$ and $U=\pi^*W$. On $B$ the hidden chain is
$$
0\to M_2\to F_{12}\to M_1\to0,\qquad
0\to F_{12}\to W\to M_3\to0 .
$$
With simultaneous sign and swap generating $\Gamma$, include the indicated characters on top of the tensor lifts. Put $R=\mathbb C[\Gamma]$, $\delta=(--)$.

| $i$ | $M_i$ degree | Twist | $H^1_B(M_i)$ | $H^1_B(M_i^\vee)$ |
|---|---|---|---|---|
| 1 | $(-2,1,1)$ | $++$ | $R$ | 0 |
| 2 | $(0,1,-1)$ | $--$ | 0 | 0 |
| 3 | $(2,-2,0)$ | $--$ | $R-\delta$ | $R-\delta$ |

All other degrees vanish in the table. In one projective-line factor a $-1$ kills cohomology. For $-n-2$ the $H^1$ contributes the coordinate determinant times $\operatorname{Sym}^n$ of the coordinate space. In particular the negative degree $-2$ contributes a minus sign for **both** generators. The long exact sequences have no incoming $H^0$ or outgoing $H^2$, so the dimensions and characters add for this actual order and its dual.

The hypersurface sequence gives $\pi_*\mathcal O_X=\mathcal O_B\oplus K_B$ as equivariant modules with no higher direct images. The first-factor $H^1(-2)$ supplies the determinant character needed for the natural canonical lift. An ordinary splitting exists by $H^1_B(K_B^{-1})=0$ and can be averaged. Thus
$$
H^1_X(\pi^*D)=H^1_B(D)\oplus H^2_B(D^\vee)^* .
$$
For $W$ and $W^\vee$ the second summand vanishes. Taking invariants yields $2$ and $1$ respectively. The convention is $H^1(U)\leftrightarrow\mathbf{27}$ in the $SU(3)\times E_6$ branching, as in [Q27.B](../../q27/matter/report.md) and [Blesneag et al., Eq. (2.4)](https://arxiv.org/pdf/1512.05322#page=5). The net one agrees with $\int_Y c_3(U_Y)=-2$. Stability, the trivial determinant and the nonzero third Chern number give the same full $SU(3)$ holonomy argument as Q27.B.

All six off-diagonal Hom lines on $B$ are acyclic or have cohomology only in degree one by the same test. Thus $H^2_B(\operatorname{End} W)=0$. Bundle singlets also lift from $B$. Classical gauge-sector cubic products of three such lifted classes, including the charged cubics and a singlet with a conjugate pair, factor through $H^3_B(\mathcal O_B)=0$. This explains the hidden tree assumption at cubic order. It does not determine quantum or background-induced couplings.

## G4 · Couplings at the matching scale

Write $\alpha=g^2/(4\pi)$, $\epsilon=g_s^2$ and $J/\ell_s^2=\sum t_i J_i$ upstairs. Use long roots of squared length two. Both subgroup indices in $E_8$ are one. Indeed the restricted adjoint index sums give $8+8(2)+6=30$ on the visible side and $12+6(3)=30$ on the hidden side.

Use the large-radius nonabelian terms in [Blumenhagen, Moster and Weigand, Eq. (44)](https://arxiv.org/pdf/hep-th/0603015#page=17) with no five-branes. Since $\operatorname{ch}_2=-c_2$, the shift in inverse coupling is the pairing with $c_2-\tfrac12 c_2(T)$ on the respective factor. The upstairs hidden vector is $(4,-12,-8,0)$ and the visible one is its negative. Divide all integrals by four on $Y$, including the tree term $\int (J/\ell_s^2)^3/(3\epsilon)$. This gives
$$
 A=\frac{\sum_{i<j<k}t_i t_j t_k}{\epsilon},\qquad
 B_0=3t_2+2t_3-t_1,\qquad
 \alpha_V^{-1}=A+B_0,\quad \alpha_H^{-1}=A-B_0 .
$$
Use the **physical** $t_i=\tfrac12\sum_j r_j-r_i$ with $r_i^2=a^2+\epsilon d_i/4$. The Q28.A bound $36\epsilon\le a^2$ implies $\sqrt3\,a/2\le r_i\le a$ and $3a/4<t_i<9a/8$. Therefore $A>243a/4$ and $21a/8<B_0<39a/8$. Both kinetic terms are positive. The leading common part is $4a^3/\epsilon$ and $B_0=4a+O(\epsilon/a)$.

These are the specified leading Wilsonian terms. To compare scales, use a common four-dimensional matching scale $M$ and absorb additional heavy thresholds and canonical conversions into shifts $\delta_i$ of inverse coupling. No numerical $M$ or complete $\delta_i$ is supplied.

## G4 · Perturbative running and competing thresholds

Use the canonical supersymmetric beta functions of [Martin and Vaughn, Eqs. (2.1)–(2.3), (2.7), (2.10), corrected v4](https://arxiv.org/pdf/hep-ph/9311340#page=6). Write $C=C_2(G)$, $T=\sum_i T_i$ over chiral fields and $C_i=T_i\dim G/\dim R_i$. There are no bifundamentals of the two light groups. In the renormalizable theory,
$$
 \frac{dg}{d\log\mu}=
 -\frac{b g^3}{16\pi^2}
 +\frac{g^5 B_2-g^3\mathcal Y}{(16\pi^2)^2}+\cdots,\quad
 b=3C-T,\qquad B_2=-6C^2+2CT+4\sum_i T_i C_i .
$$
For a symmetric cubic tensor $Y^{ijk}$ in the $1/6$ convention, $\mathcal Y=\sum_{ijk}|Y^{ijk}|^2 C_k/\dim G\ge0$.

| Factor | $C$ | Chiral indices | $T$ | $b$ | $B_2$ |
|---|---:|---|---:|---:|---:|
| $\mathrm{Spin}(10)$ | 8 | $3(2)+3(1)$ | 9 | 15 | $-51$ |
| $E_6$ | 12 | $2(3)+1(3)$ | 9 | 27 | $-336$ |

For example the spin Cartan weights $\pm e_i$ and half-sign vectors of even parity give indices one and two. Under $\mathfrak{so}(10)\oplus\mathfrak u(1)$ the $\mathbf{27}$ splits as $\mathbf{16}_1+\mathbf{10}_{-2}+\mathbf1_4$ and the adjoint as $\mathbf{45}_0+\mathbf1_0+\mathbf{16}_{-3}+\overline{\mathbf{16}}_3$. See [Boujakhrout and Saidi, §3](https://arxiv.org/pdf/2204.12424#page=7), with the abelian charge rescaled. The sums give three and twelve. The host separately derives these indices from highest weights.

For canonical $\Gamma^A$ with $\operatorname{tr}(\Gamma^{A\dagger}\Gamma^B)=16\delta^{AB}$, the two spinor legs and one vector leg give $\mathcal Y=56\operatorname{tr}(yy^\dagger)$ in the isolated visible sector. For diagonal singular values $y_i$, the one-loop Yukawa equation is
$$
 16\pi^2\,\frac{d\log y_i}{d\log\mu}
 =20|y_i|^2+8\sum_j|y_j|^2-\tfrac{63}{2}g_V^2 .
$$
The two spinor anomalous dimensions each supply $10|y_i|^2$ and the active ten supplies $8\sum |y_j|^2$. Equal nonzero ratios $|y_i|^2/g_V^2=3/8$ give a one-loop trajectory with constant ratios. The gauge coupling still runs. Neither gauge beta function has a nonzero perturbative zero through the displayed orders. Higher loops at large coupling are uncontrolled.

At one loop in an interval of fixed light matter,
$$
 \alpha_i^{-1}(\mu)=\alpha_i^{-1}(M)+\frac{b_i}{2\pi}\log(\mu/M),
 \qquad \Lambda_i^{(1)}=M\exp[-2\pi\alpha_i^{-1}(M)/b_i] .
$$
These formal scales compare when perturbation theory fails. For the displayed matching terms with $\delta_i=0$,
$$
 \log\frac{\Lambda_H^{(1)}}{\Lambda_V^{(1)}}=
 \frac{2\pi}{135}(4A+14B_0),\qquad
 \alpha_V^{-1}(\Lambda_H^{(1)})=\frac{4A+14B_0}{9}.
$$
Hidden dynamics thus becomes strong while the visible coupling is weak. The scale ordering persists precisely when $27\alpha_V^{-1}(M)>15\alpha_H^{-1}(M)$ for positive inverse couplings at the same $M$. In particular corrections $o(A)$ in the weak, large-radius limit preserve the ordering. Absolute scales are exponentially sensitive. For illustration only, $a=3$, $\epsilon=0.01$ gives $\log_{10}(\Lambda^{(1)}/M)$ about $-1956$ and $-1084$ respectively in the unbroken, exactly supersymmetric one-loop extrapolation. A small new mass or soft scale could interrupt such an extrapolation.

For **holomorphic** matching below, use $\Lambda^b=M^b\exp[-8\pi^2/g_{\rm hol}^2+i\theta]$ in a fixed scheme. See [Arkani-Hamed and Murayama](https://arxiv.org/abs/hep-th/9707133) on Wilsonian running and canonical rescaling. Finite constants can be absorbed in the holomorphic scales. As threshold controls, $n$ light tens give $b_V=18-n$. If all had an invertible explicit mass matrix $m_Q$, one would have $\Lambda_{V,0}^{18}=(\det m_Q)\Lambda_V^{15}$. Integrating out the active ten also induces a spinor quartic proportional to $(m_Q^{-1})_{11}$, so the isolated [Q24.B](../../q24/strong/report.md) result cannot simply be applied. A hidden pair mass $m$ would give $\Lambda_{H,1}^{33}=m^6\Lambda_H^{27}$ and **leave one chiral $\mathbf{27}$**. Gauge-preserving bilinear masses cannot give pure $E_6$ from this spectrum.

## G4 · Strong-coupling tests in the isolated sectors

All conclusions in this section use the frozen spectators and tree superpotentials specified above. Weak Higgs calculations require the masses being integrated out to lie well below the ultraviolet cutoff and well above the relevant strong scales.

### Hidden sector

[Dotti, Manohar and Skiba, Table 3, entry 64 with $s_2=1$](https://arxiv.org/pdf/hep-th/9803087#page=16) give precisely two fundamentals and one conjugate of $E_6$. They obtain a generic Higgs flow through $F_4$ with two $\mathbf{26}$'s to pure $SU(3)$ plus neutral moduli. Their [simple residual group argument](https://arxiv.org/pdf/hep-th/9803087#page=5) gives a nonzero condensation superpotential. The embedding index $I$ follows without a normalization guess. All charged chiral directions are eaten on this branch. Restricting the adjoint and subtracting the unbroken adjoint gives $12I-3=9I$, so $I=1$. The neutral dimension is $81-(78-8)=11$.

Along a fixed generic D-flat ray $\Phi=t\widehat\Phi$, holomorphic matching to pure $SU(3)$ and condensation give
$$
 \Lambda_3^9=c(\widehat\Phi)\Lambda_H^{27}t^{-18},\qquad
 W_H^{\rm dyn}=3\zeta_3\Lambda_3^3,\qquad \zeta_3^3=1 .
$$
Here $c$ is nonzero on the regular ray and can depend on its shape. The power also follows from $12+9(r-1)=0$, which gives the common nonanomalous matter charge $r=-1/3$. Hence $\sum \Phi\,\partial_\Phi W_H^{\rm dyn}=-6 W_H^{\rm dyn}\ne0$. No sheet is F-flat at a finite regular point. The leading rigid potential along this ray scales as $|\Lambda_H|^{18}|t|^{-14}$ up to wavefunction running and a shape factor. This is a runaway in the isolated large-field description. It neither locates a finite minimum nor justifies taking the fields past the compactification cutoff.

### Visible sector at the composite origin

For the massless gauge theory before the Yukawa deformation, [Csáki, Schmaltz and Skiba, §3.3.9](https://arxiv.org/pdf/hep-th/9612207#page=23) give an s-confining description, meaning a nonsingular description in gauge invariants including the origin. The invariant types are
$$
 Q^2,\qquad S^2Q,\qquad S^2Q^3,\qquad S^4,\qquad S^4Q^2 .
$$
In unnormalized coordinates the dynamical polynomial is divided by $\Lambda_V^{15}$. Independent matter phase counts $2\sum T_i$ require bidegree $(12,6)$ in $(S,Q)$ in the numerator. This gives total dimension $18-15=3$. No monomial of that bidegree is linear or quadratic in the listed composites. This check avoids reliance on individual contractions or printed monomial coefficients.

In the usual holomorphic deformation of this description the tree coupling adds a **linear source** for the $S_iS_jQ_1$ composite. In dimension-one composite units its coefficient scales as $y_{ij}\Lambda_V^2$ up to field conventions. At the composite origin the dynamical polynomial has zero gradient, leaving the full nonzero source in the F equations. Thus the origin fails the rigid supersymmetry test in that description. This argument is most directly applicable for a small source.

There is a necessary condition even at singular points of this description. The undeformed polynomial is a singlet under separate spinor and vector flavour $SU(3)$ factors. In a weight basis every monomial therefore counts each spinor flavour four times and each vector flavour twice. Euler differentiation with the count of $Q_2$ gives $2W_V^{\rm dyn}$ and with that of $Q_1$ gives $2W_V^{\rm dyn}+W_V^{\rm tree}$. At any supersymmetric solution both superpotential terms must vanish separately. Moreover, differentiating the dynamical term with respect to $S_i S_j Q_a$ leaves each spinor flavour at least twice and each vector flavour at least once. If all composite components carrying even one of those flavours vanish, every such derivative vanishes, contradicting the source. Every flavour must therefore appear among the nonzero composite components in any basis. The Gram matrix can still be singular, and the remaining F equations require further analysis.

### Independent visible threshold check away from the origin

Test the holomorphic patch with Gram matrix $G_{ab}=Q_a\cdot Q_b$, $G_{11}\ne0$ and $\det G\ne0$. Use a weak hierarchy in which the active vector is large first. Below this first Higgs threshold the $\mathrm{Spin}(9)$ theory contains three spinors of index two and two vectors of index one. Its exponent is $3(7)-6-2=13$. The spinor bilinear along $Q_1$ is nondegenerate by the Clifford identity and the family mass matrix is $y\sqrt{G_{11}}$ in a suitable frame. Matching across the Higgs and then spinor thresholds gives
$$
 \Lambda_{9,+}^{13}\ \propto\ \Lambda_V^{15}/G_{11},\qquad
 \Lambda_{9,2}^{19}\ \propto
 [\det(y\sqrt{G_{11}})]^2\Lambda_{9,+}^{13}
 =(\det y)^2 G_{11}^3\Lambda_{9,+}^{13} .
$$
The two remaining vectors have transverse Gram matrix $G_\perp$ with $\det G_\perp=\det G/G_{11}$. [Intriligator and Seiberg, Eq. (3.1)](https://arxiv.org/pdf/hep-th/9503179#page=8) at $N_c=9,N_f=2$ give the inverse determinant dependence from the residual pure orthogonal algebra. The result on each sheet is
$$
 W_V^{\rm low}=5\zeta_5
 \left[c_V\,\Lambda_V^{15}(\det y)^2
       \frac{G_{11}^3}{\det G}\right]^{1/5},\qquad \zeta_5^5=1 ,
$$
with a nonzero convention-dependent $c_V$. The local Lie-algebra matching is used on flat spacetime. No global choice of line operators is inferred. Independent rescaling of $Q_2$ gives $Q_2\cdot\partial_{Q_2}W_V^{\rm low}=-2W_V^{\rm low}/5$, excluding F-flatness on this regular branch. Common rescaling of all three vectors leaves the expression fixed and its gradient scales inversely with the common amplitude. A falling potential in a weak interval gives no finite selected scale. Singular Gram strata, the null active-vector locus, and other strong branches require separate arguments.

## G5 · Evidence and controls

The [guest](Q29B_Threshold.c) used one fresh offline x86-64 PCP-OS UEFI boot at 1920×1080. It enumerated Laurent exponents and swap-fixed terms on the six hidden graded lines, squared Cartan charges in five representations, computed six active-matter cases and counted possible composite degrees. Fourteen monomial multisets pass the bidegree test before flavour contractions. The minimum has three factors. The guest exited zero and the private emulator was reaped. See the [serial record](logs/Q29B_Threshold.serial) and [receipt](logs/Q29B_Threshold.json).

The [host verifier](verify.py) uses symmetric-power characters, exact inverse Cartan systems for $D_5,E_6$, and a multiset enumeration. It checks the Clifford matrices in an even Fock basis by exact fourth-root phases, two-loop coefficients, exponent balances and rational bounds on the large-radius inverse couplings. Only the illustrative scales use rounded numerical output. Run `python -IBO -X utf8 verify.py` here or give the verifier's absolute path. All **32 records** including final status matched. The checker rejected **155** independent mutations covering every computed field, the failure flag, the executable digest and exit status, with regenerated payload and serial hash. The two computations share host infrastructure. The checks cover arithmetic. The nonperturbative descriptions remain theoretical inputs. The Core, Mathematics, Science, Quality Assurance and Astra digests matched the [review pins](../../../review/basis.json).

I checked the version notes for [Martin and Vaughn](https://arxiv.org/abs/hep-ph/9311340), including their erratum, and the revised [confinement tables](https://arxiv.org/abs/hep-th/9612207). The bidegree argument uses the listed composite types without assuming a specific relative coefficient. A targeted correction search found no change to the [generic hidden Higgs flow](https://arxiv.org/abs/hep-th/9803087) or [orthogonal matching formula](https://arxiv.org/abs/hep-th/9503179) used here.

## G6 · Disposition

The running predicts where weak-coupling calculations cease to be reliable under stated matching assumptions. It offers **no controlled dynamical relaxation to a selected finite vacuum**. The isolated hidden branch runs outward. The visible composite origin and regular threshold branch each fail an F test under the displayed assumptions. A complete account would require the singular branches, spectator equations, other thresholds, the strong Kähler metric and any stabilization or supersymmetry-breaking sector. No timescale, cosmological trajectory or absolute physical infrared mass follows here.
