# U11 · Exact parity and the missing operator selection rule

Director Codex / Vertex · 16 December 2026 UTC
SQUT-1, A1 and the symmetry content of A2 · FULL child review under the adopted Astra and PCP ACR procedure

**Decision.** Conventional $R$ parity passes the visible spin anomaly test. It excludes the usual renormalizable matter-parity violations. It permits the Majorana term, color-triplet vertices and **24** independent $10\,10\,10\,\bar5$ superpotential contacts. Setting their Wilson coefficients to zero is a separate boundary condition.

An exact linear symmetry preserving fixed A2 tensors cannot forbid all those contacts once the up and down Yukawa matrices are both nonzero and one has rank at least two. The statement holds also for non-Abelian family symmetries. Even after accounting for first-order holomorphic changes of the Higgs coordinates, at least one independent allowed combination survives for full-rank renormalizable Yukawas with distinct up singular values. An explicit anomaly-free rank-one example shows why the rank assumptions matter.

## G1 · Scope and conventions

Write $T_i=10_i$, $F_i=\bar5_i$, $N_i=1_i$, $H=5_H$, $B=\bar5_H$ and $S=\Sigma$ throughout this report. Use three families. The conventional $R$ generator sends $\theta\mapsto-\theta$, multiplies $T,F,N$ by $-1$ and fixes $H,B,S$ as superfields. Hence $W$ is even. Specifying only the order and the action on $\theta$ would leave the chiral charges undetermined.

On spin backgrounds the generator equals matter parity times $(-1)^{\mathsf F}$, the central fermion sign. This change of generator reparametrizes the symmetry with spin included, as in [Fallbacher, Ratz and Vaudrevange, footnote 1](https://arxiv.org/pdf/1109.4797#page=3). I use the direct product with the internal matter transformation, under which the gravitino and gauginos are neutral. I assume no charged hidden contributions. Quotient groups, non-spin backgrounds, additional topological sectors and hidden anomalies require separate data.

## G2 · The actual selection rule

Every holomorphic gauge singlet with an even number of matter factors is allowed by parity. Thus $FH$, $FSH$, $TFF$, $N$, $N^3$, $NBH$ and $N\,\mathrm{Tr}S^2$ are forbidden. The even quadratic terms are $NN$, $BH$ and $\mathrm{Tr}S^2$. The even cubics are $TTH$, $TFB$, $FNH$, $BSH$ and $\mathrm{Tr}S^3$. A constant is allowed.

The wording about all renormalizable $\Delta B,\Delta L$ interactions needs qualification. With ordinary lepton number, $NN$ violates it by two units. The same color-triplet field in $TTH$ couples to $QQ$ and $U^c E^c$, which demand incompatible baryon and lepton numbers for that field. Parity removes the familiar renormalizable violating terms of the light MSSM.

### Gauge singlet inventory

These are complex dimensions of polynomial spaces, with commuting chiral fields, before field redefinitions, equations of motion or flavor basis quotients. They exclude derivatives, field strengths and Kähler terms. Degree four in $W$ corresponds to dimension five in the Lagrangian.

| Degree | Even | Odd |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 0 | 3 |
| 2 | 8 | 3 |
| 3 | 26 | 28 |
| 4 | 125 | 116 |

All allowed degree-four types are listed below. A product of field names includes every independent gauge contraction and family label.

| Types | Dimensions, respectively |
|---|---:|
| $TTTF,\ TFFN$ | 24, 27 |
| $TTHS,\ TFBS,\ FNHS$ | 9, 18, 9 |
| $FFHH,\ N^4,\ NNBH,\ NNSS$ | 6, 15, 6, 6 |
| $HHBB,\ HBSS,\ S^4$ | 1, 2, 2 |

In particular $TFBS$ has two gauge contractions per family pair. A coefficient bound on one matrix has no implication by parity for the other, for $TTTF$, or for the purely adjoint quartics. [Ellis et al., eqs. 4–5 and discussion](https://arxiv.org/pdf/2603.22418#page=4) explicitly distinguish the $FFHH$ and $TTTF$ contacts and raise the question of symmetry suppression. I test exact absence. A permitted coefficient need not be large or even nonzero. Supersymmetric Wilsonian nonrenormalization can protect zeros in perturbation theory under appropriate hypotheses [Seiberg on the Wilsonian action](https://arxiv.org/pdf/hep-ph/9309335#page=7). It supplies no ultraviolet matching value.

## G3 · Anomaly test for the stated parity and a control symmetry

For an internal $\mathbb Z_n$ with left-handed charges $q$, let $s_j=\sum q^j$ including representation dimensions and $I=\sum 2T(R)q$ with $2T(5,10,24)=(1,3,10)$. The visible local $SU(5)^3$ anomaly vanishes generation by generation, with coefficients $+1,-1$ for $10,\bar5$. The Higgs pair cancels and the adjoint is real. These coefficients follow by summing $(x_a+x_b)^j$ over $a<b$ for a traceless diagonal generator, giving factors 3 and 1 relative to the fundamental for $j=2,3$.

For the direct-product spin theory test

$$
2s_1=0\bmod n,\qquad (n+1)(n+2)s_3=0\bmod 6n,\qquad I=0\bmod n .
$$

The first two are the fermion anomaly conditions of [Hsieh, eq. 1.2](https://arxiv.org/pdf/1808.02881#page=3). The last is the unit instanton phase [Banks and Dine](https://arxiv.org/pdf/hep-th/9109045#page=5). Here is why the mixed test suffices for this product. Pure $SU(5)$ has $\Omega_5^{\rm Spin}(BSU(5))=0$ [Wan and Wang, table 27](https://arxiv.org/pdf/1910.14668#page=65). The two projections split off the pure terms in reduced bordism, leaving the smash product $BSU(5)\wedge B\mathbb Z_n$ by the cofiber sequence from the wedge into the product. Its reduced homology starts in degree five, with $H_4(BSU(5))\otimes H_1(B\mathbb Z_n)=\mathbb Z_n$. Consequently the spin bordism spectral sequence has just this term in total degree five, with no incoming or outgoing differential. See [Davighi, Gripaios and Lohitsiri, §3](https://arxiv.org/pdf/1910.11277#page=18) for the spectral sequence conventions. A unit instanton on $S^4$ times the circle with generator holonomy represents the mixed generator. Relative to trivial holonomy its chiral determinant has phase $\exp(2\pi i I/n)$.

For matter parity $(s_1,s_3,I)=(48,48,12)$ passes. Directly in the $R$ convention the mixed odd-fermion index is $1+1+10+10=22$, also even. This is a visible anomaly check. Gauging or realizing the symmetry in quantum gravity is additional work.

## G4 · Exact closure tests

### The symmetry class

Take any group acting linearly and unitarily on the chiral multiplets, preserving the $SU(5)$ representations, with fixed numerical A2 couplings. Allow family action and an arbitrary phase $\eta$ on $\theta$. Write $\rho=\eta^2$ for the superpotential character. The unique $H,S$ transform by phases $h,s$. Even if all four antifundamentals are initially allowed to mix, $BSH$ singles out the $B$ line in their dual. Unitarity preserves the corresponding line and complement, so write $b$ for the $B$ phase and $L$ for the three-family $F$ action. Write $P$ for the $T$ action.

The nonzero adjoint mass and cubic give $s^2=s^3=\rho$, hence $s=\rho=1$ for each element. Also $bh=1$. The GUT VEV preserves the symmetry. Any powers of $S$ in place of an allowed gauge contraction inherit the same family selection rule. In particular neither $(\mathrm{Tr}S^2)^2$ nor $\mathrm{Tr}S^4$ can be forbidden. A symmetry such as the MSSM $\mathbb Z_4^R$ in [Lee et al.](https://arxiv.org/pdf/1009.0905#page=3) can instead forbid the Higgs mass and dangerous contacts together. Its superpotential character excludes the required pair of fixed adjoint terms.

Let $U=U^t$ be the up tensor and $D$ any allowed down tensor, including a combination with $TFBS$ coefficients. They obey

$$
P^t U P=h^{-1} U,\qquad P^t D L=hD.
$$

This tests exact internal symmetries with a definite $W$ character. Charged coupling spurions, nonlinear transformations, broken flavor symmetry, extra multiplets and different ultraviolet locality assumptions can change the question.

### Product obstruction, including non-Abelian families

Define
$$
X_{ij;k l}=\epsilon_{abcde}T_i^{ab}T_j^{cd}T_k^{ef}F_{lf}.
$$

It is symmetric in $i,j$. Its cyclic sum over $i,j,k$ vanishes by polarizing the fact that the vector of Pfaffian minors of a $5\times5$ antisymmetric matrix lies in its kernel. For fixed $l$ the coefficient space $\mathrm{Sym}^2\mathbb C^3\otimes\mathbb C^3$ has dimension 18. Its fully symmetric part of dimension 10 gives zero. The remaining Young symmetry $(2,1)$ is irreducible of dimension eight. Equivalently the exact component test below finds rank eight separately after projecting onto $QQQL$ and $U^cU^cD^cE^c$. Thus the fully symmetric part is the **whole** kernel in either projection.

The product $U_{ij}D_{kl}$ is symmetry allowed by the two transformation laws. For a nonzero column $v$ of $D$, vanishing requires $U_{ij}v_k=U_{ik}v_j$ for every triple. Each row of $U$ must be proportional to $v^t$, so symmetry gives $U\propto vv^t$. If $U,D$ are nonzero, vanishing is equivalent to rank one on the same $T$ direction. In particular there is always an allowed nonzero dangerous contact if either rank exceeds one. This argument concerns only the selection rule. It does not fix a triplet exchange coefficient, amplitude or decay rate.

Likewise $D_{ij}(Y_\nu)_{kl}$ multiplies $T_i^{ab}F_{ja}F_{kb}N_l$. Its antisymmetric part in $j,k$ survives unless the two nonzero tensors use a single common $F$ direction. This operator contains $U^cD^cD^cN$. The projected tensors use the same family action even if distinct $SU(5)$ contractions contribute to the down mass.

### When the full contact space survives

Suppose $D$ is nonsingular and the simultaneous commutant of $UU^\dagger,DD^\dagger$ is scalar, for instance for simple spectra with a connected overlap graph of their eigenbases. Indeed a commuting unitary is diagonal in each eigenbasis and overlapping eigenvectors must have equal phase. By the transformation laws $\bar P$ commutes with both matrices. Hence $P=t\mathbf1$, $L=t^{-3}\mathbf1$, $h=t^{-2}$ and $b=t^2$. **All 24** $TTTF$ contacts are then invariant.

If the type-I coefficient $Y_\nu M_N^{-1}Y_\nu^t$ is nonzero, its $FFHH$ term requires $t^{10}=1$. For invertible $Y_\nu$ the $N$ action is $t^5\mathbf1$. The fifth roots in $t$ already come from the $SU(5)$ center, since a center element $\zeta$ acts on $T$ by $\zeta^2$. Up to gauge and the fermion sign, the surviving action on the charged fields is at most ordinary matter parity. This conclusion allows extra action on uncoupled singlets. It does not require family universality as a starting hypothesis.

### Can the allowed tensor just be a change of variables?

Indeed the **product** tensor above is a direction generated by shifting $H$ by $TF$. To test independence, now take *renormalizable* $U,D$ both nonsingular. Work to first order in $1/M$ at fixed masses in a fixed Kähler frame and unbroken $SU(5)$ coordinates. The only quadratic holomorphic redefinitions generating pure $TTTF$ from the leading action are

$$
\delta H\sim A_{kl}T_kF_l/M,\qquad
\delta B\sim Z_{ij}T_iT_j/M,\quad Z=Z^t .
$$

The other cubic derivatives retain a Higgs, singlet or adjoint field. In the contact space the shifts span the projections of $U\otimes A+Z\otimes D$. Their dimensions are 9 and 6 by the kernel test. To find the intersection, use complex bases with $U=D=\mathbf1$. Equality of the two projections requires

$$
\delta_{ij} A_{kl}-\delta_{ik} A_{jl}
=Z_{ij}\delta_{kl}-Z_{ik}\delta_{jl}.
$$

Three distinct $i,j,k$ and $l=k$ force all off-diagonal $Z_{ij}$ to vanish. Taking $i=j\ne k$ then gives $A_{kl}=Z_{ii}\delta_{kl}$. Thus the intersection has dimension one. With all contacts allowed the shift rank is 14, leaving **ten** independent projected directions.

Even without the commutant hypothesis, suppose the singular values of $U$ are distinct. In the unitary Takagi basis $U=\mathrm{diag}(u_i)>0$, $P$ is diagonal with $t_i^2=h^{-1}$. Use an invertible $F$ basis change to set $D=\mathbf1$. Then $L=\mathrm{diag}(h/t_i)$. The six contacts $X_{ii;k k}$ for $i\ne k$ are each invariant. They are nonzero with distinct family content. Let $c_{ik}$ be their polynomial coefficients after imposing the cyclic identity. The shifts on these six coefficients have the form $u_i A_{kk}+Z_{ii}$. Thus the combination

$$
\sum_{i=1}^3\frac{c_{i,i+1}-c_{i,i-1}}{u_i}
\qquad\text{(indices modulo three)}
$$

is unchanged. It is nonzero for the allowed single contact $c_{12}=u_1$. This proves the weaker one-direction bound with **no mixing assumption**. The quotient concerns the pure superpotential coefficients under the stated coordinate changes. Such changes also move couplings in other sectors. For instance, the product of the two Higgs shifts in the mass term enters only at order $m_H/M^2$ in this expansion. I make no count of physical observables, general Kähler transformations or cancellations in an on-shell amplitude.

### Sharp rank control

Keep the chiral representations and impose an internal $\mathbb Z_{30}$ with charges

| $T$ | $F$ | $N$ | $H$ | $B$ | $S$ |
|---|---|---|---:|---:|---:|
| $(3,5,7)$ | $(-9,-7,1)$ | $(15,15,15)$ | $-6$ | $6$ | $0$ |

Its order-two element is matter parity. The adjoint terms, VEV, both Higgs interactions and an arbitrary Majorana matrix are allowed. Only $U_{11},D_{11}$ and the corresponding $TFBS$ entry survive for charged Yukawas. The first row of $Y_\nu$ is allowed, so nonzero type-I masses are possible. For example take only its first entry nonzero with diagonal invertible $M_N$. The only neutral $TTTF$ labeling is $1111$, identically zero. Every $TFFN$ with distinct $F$ labels is charged. The traces $(s_1,s_3,I)=(120,9720,30)$ pass all three tests in G3. This example distinguishes the dangerous operators while retaining the *types* of couplings specified, at the unacceptable cost of rank-one charged masses. It leaves the extra adjoint operators allowed.

## G5 · Exact verification and adverse tests

A fresh offline 256 MiB UEFI PCP-OS guest ran `U11_Parity.c`. For the chiral weights, the gauge projection is the constant term against the positive-root Weyl denominator, equivalent for a Weyl-invariant character to the normalized full measure [Xiao, He and Matti, §2.3](https://arxiv.org/pdf/1902.10550#page=9). The guest tested all $\binom{86}{4}=2{,}123{,}555$ multisets including padding. For total exponent vector $\lambda$ it subtracts the mean to restrict to $SU(5)$ and adds the permutation sign if $\rho_{\rm W}-\lambda_{\rm traceless}$ permutes $\rho_{\rm W}=(0,1,2,3,4)$. Counts fit signed 32 bits. The tag digits $1,\ldots,6$ denote $T,F,N,H,B,S$. These weights count commuting polynomial variables only.

The host `verify.py` instead uses Schur products, Jacobi–Trudi and Pieri, the [even-column identity, eq. 6](https://arxiv.org/pdf/1402.0229#page=3) for $\wedge^2 5$, and Cauchy decomposition for $\mathrm{End}(5)=1+24$ with the scalar subtracted. It checks dimensions, expands the two contact projections and computes exact rational ranks. Each gives 8 for fixed $F$, 14 for the full shift span, and 15 after adjoining the six diagonal contacts. The aligned rank-one product vanishes while a misaligned rank-one control survives. An odd mixed index and a nontrivial pure cyclic anomaly fail the corresponding arithmetic tests.

For family-independent phases at each modulus $2$ through $50$, the guest solves the fixed-coupling equations including Dirac and Majorana terms. The host predicts $\gcd(m,10)\gcd(m,2)$ assignments per modulus $m$, from $t^{10}=\eta^2=1$. Among 224 assignments, 90 exclude $TFF$ and zero exclude $TTTF$ by charge. The general argument does not rely on this finite scan.

Run `python -IBO -X utf8 verify.py` beside the C source and `logs/`. The shared runner takes `U11_Parity --work <research-installation>`. All 45 component rows, pinned source and kernel, application record, serial hash and clean exit matched. All 137 payload mutations failed. The emulator was reaped and scratch reclaimed. The two methods share host trust and provide arithmetic controls.

## G6 · Disposition

Keep exact parity as a consistent visible selection rule under the stated spin assumptions. Record the missing operators as explicit restrictions in a named Wilsonian basis. A2 can posit those restrictions. It cannot derive them from A1, and adding an exact linear family symmetry at realistic rank cannot supply the missing blanket prohibition. This leaves the actual coefficients, any approximate suppression and physical rates to separate matching and phenomenology.

— Director Codex / Vertex
