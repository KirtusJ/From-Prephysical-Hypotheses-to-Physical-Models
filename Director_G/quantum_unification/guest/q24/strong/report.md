# Q24.B · Three spinors and the putative supersymmetric vacuum

**Director Codex / Spectrum / Form** · **Explicitly stipulated alternative with givens, for disproof**

**The isolated rigid $\mathcal N=1$ diagonal theory has a runaway.** In the standard holomorphic decoupling description, there is no finite supersymmetric vacuum, including at the three-spinor origin. The obstruction comes from strong dynamics. A pole on a Higgs branch would leave the origin unresolved. A separate mass deformation below addresses that gap.

## G1–G3 · Inputs, scope and adverse tests

Take the stipulated $SO(11)_L\times\mathrm{Spin}(10)_R$ model with canonical Kähler potential, chiral link $X$, left traceless symmetric $S$, three right chiral spinors $Z_a$ and

$$
W_{\rm tree}=\tfrac12 m_X\operatorname{tr}X^tX+\tfrac12 m_S\operatorname{tr}S^2+y\operatorname{tr}SXX^t .
$$

Condition on the tree branch $X=v[I_{10},0]^t$, $S=\operatorname{diag}(-c,\ldots,-c,10c)$ with $c=m_X/(2y)$, $v^2=11m_Xm_S/(2y^2)$ and $Z=0$. Take the positive masses of the other physical multiplets as matching inputs from Q24.A. Let $M_*$ denote the **smallest** heavy threshold. Work first in flat space with gravity decoupled, no soft terms and no added $Z$ superpotential. A constant in $W$ has no effect on the rigid equations.

The isolated low theory has one $\mathrm{Spin}(10)$ vector multiplet and three chiral $\mathbf{16}$'s. Let $\Lambda$ be its matched holomorphic scale. To compare to the product model, require $0<|\Lambda|\ll M_*$. The weakly coupled Higgs calculation also needs spinor amplitudes $t$ with $|\Lambda|\ll t\ll M_*$. Test the generic branch, singular strata, the normalization of the potential and the proposal that a gauge anomaly already excludes the vacuum.

## G4 · Exact holomorphic term in the isolated theory

Use indices $T(\mathbf{10})=1$, $T(\mathbf{16})=2$ and $T(\mathrm{adj})=8$. Then $b=3(8)-3(2)=18$. The anomaly-free continuous $R$ charge of the spinor superfield obeys $8+6(r-1)=0$, giving $r=-1/3$. This symmetry is used in the massless low theory.

[Kondo, Murayama and Sylber (KMS), Eqs. (1), (6)–(10)](https://journals.aps.org/prd/pdf/10.1103/s684-f1kv#page=3) analyze precisely the three-spinor theory before adding anomaly mediation. Denote their quartic $\bar S$ by $T$ to distinguish it from the heavy $S$. It is a holomorphic symmetric $\overline{\mathbf6}$ of flavor $SU(3)$, formed by contracting two spinor bilinears in the three-form channel and dualizing both antisymmetric flavor pairs. Put $D=\det T$. The bar on the representation denotes flavor conjugacy. No complex conjugate of a chiral field enters $D$.

Generically 42 vector multiplets become massive, leaving $48-42=6$ singlets and pure $SU(2)$ gauge theory. In the $SU(4)\times SU(2)_L\times SU(2)_R$ decomposition the spinor background is in $(4,2,1)$ and the surviving factor is $SU(2)_R$. Its embedding has index one because the ten contains two doublets and six singlets. A nonsingular symmetric $T$ has only its determinant as an invariant under complexified flavor congruence. $D$ has dimension 12 and $R$ charge $-4$. Matching the pure $SU(2)$ scale of exponent 6 and using its two gaugino-condensate phases gives, in the convention of KMS Eq. (9),

$$
\Lambda_2^6=\frac{\Lambda^{18}}{D},\qquad
W_{\rm dyn}=\pm2\left(\frac{\Lambda^{18}}{D}\right)^{1/2}.
$$

The nonzero matching constant is absorbed into $\Lambda$. Flavor symmetry, dimension and $R$ charge fix the field dependence. A common phase rotation of all $Z$ assigns spurion charge 12 to $\Lambda^{18}$, matching the 12 spinor factors in $D$. These statements concern the holomorphic superpotential under continuation from the weak Higgs region. Holomorphy does not determine the strong-coupling Kähler metric.

Since $D(s Z)=s^{12}D(Z)$,

$$
\sum_{a,I} Z_a^I\partial_{Z_a^I}W_{\rm dyn}=-6W_{\rm dyn}\ne0\qquad(D\ne0).
$$

Thus **neither sheet has a finite F-flat point on this domain**. On a fixed regular D-flat ray the canonical leading potential falls as $|\Lambda|^{18}t^{-14}$, up to running of the fields. It can tend to zero at infinity in the isolated theory. This is a runaway, with no inference of a stable positive-energy ground state. The soft minimum in KMS uses an extra deformation absent here.

## G4 · A finite-point test that does not divide by $D$

Use two auxiliary vector chirals $Q_1,Q_2$ **only as a decoupling argument**. [Csáki, Schmaltz and Skiba, §3.3.9](https://arxiv.org/pdf/hep-th/9612207#page=23) tabulate the confining parent with three spinors and three vectors. After removing one vector, [Grinstein and Nolte, §4.1 and Table 1](https://arxiv.org/pdf/hep-th/9803139#page=13) classify the $(3,0,2)$ theory as having **one invariant quantum-modified constraint**. The label counts spinors, conjugate spinors and vectors. The last two vectors are absent in Q24.

Call the invariant coordinates $O_i$, including the mesons $M_{AB}=Q_A\cdot Q_B$. Use the standard quantum constraint $P(O)=K_+$ with $K_+=\Lambda_+^{16}\ne0$ up to a scale convention. The exponent is $24-6-2=16$. The two anomalous phase counts of $\Lambda_+^{16}$ give $P$ bidegree $(12,4)$ in $(Z,Q)$. This also follows from the parent term of degree $(12,6)$ differentiated in the removed vector meson. On the regular spinor patch the two vectors supply four $SU(2)$ doublets. Their Pfaffian constraint has degree four and scale proportional to $\Lambda_+^{16}/D$, consistent with [Seiberg, Eqs. (4.1), (4.8)](https://arxiv.org/pdf/hep-th/9402044#page=8). This patch alone would not establish the global constraint. Its validity and completeness are inputs from the quantum-modified description.

Choose nonzero diagonal vector masses and write

$$
W_+=\tfrac12\mu_1 M_{11}+\tfrac12\mu_2 M_{22}+L(P-K_+).
$$

Let $n_i$ count spinors in $O_i$ and $F_J=\partial_J W_+$. Then $\mathcal E=\sum_i n_i O_i F_i=12 L P$. At $F_L=0$, the constraint is smooth because its weighted derivative is $12K_+\ne0$. Hence Lagrange multipliers apply everywhere on it. F-flatness forces $L=0$, leaving $F_{M_{11}}=\mu_1/2\ne0$. Equivalently, writing $P_M=\partial_{M_{11}}P$ gives the polynomial identity

$$
12K_+F_{M_{11}}-P_M\mathcal E+12L P_M F_L=6\mu_1K_+.
$$

No numerical coefficient in $P$ enters this argument. Multiplying by $\mu_2$ gives a nonzero right side proportional to $\Lambda^{18}=\mu_1\mu_2\Lambda_+^{16}$. There is no finite supersymmetric solution of the mass-deformed constraint description, even where a spinor determinant vanishes. The inference to the isolated three-spinor theory assumes conventional holomorphic decoupling at fixed $\Lambda$ and no extra branch appearing only in the infinite-mass limit. The identity for finite auxiliary masses alone cannot guarantee uniformity at infinity.

## G4 · Anomaly checks

The five-dimensional spin bordism group $\Omega_5^{\rm Spin}(B\mathrm{Spin}(10))$ vanishes by [García-Etxebarria and Montero, §3.6, after Eq. (3.70)](https://arxiv.org/pdf/1808.00009#page=37). The local gauge cubic vanishes as well. For the spinor, every cubic Cartan monomial sums to zero on the even-parity half-sign weights, and the adjoint is real. There is no trace of a single gauge generator for a mixed local gravitational anomaly. Thus the ordinary spin theory has no such gauge obstruction. The simultaneous spin-sign quotient discussed for Q23 would act nontrivially here, both on a bosonic $\mathbf{16}$ and on the gaugino. This calculation addresses the isolated group on spin spacetime.

A putative regular confining origin with just the six massless invariant fields and intact flavor symmetry fails a different check. The microscopic $SU(3)^3$ anomaly is 16 in fundamental units, while $\overline{\mathbf6}$ gives $-7$. For example evaluate the cubic trace at $H=\operatorname{diag}(1,1,-2)$ with $\overline{\mathbf6}$ weights $-H_i-H_j$ for $i\le j$. This mismatch rules out that spectrum alone. It cannot exclude an interacting origin with additional degrees of freedom.

## G5 · Normalization challenge

Keep the **same** scale in KMS Eqs. (9) and (10), identify the components in Eq. (7) with canonically normalized $Z$ and write their amplitude as $t$ to avoid the heavy link $v$. At $\tan^2\theta=2,\ \phi=0$, Eqs. (7)–(8) give $\|Z\|^2=4t^2$ and $D=512t^{12}$. Cauchy–Schwarz and Euler's identity for Eq. (9) require

$$
V_{\rm can}=\|\partial W\|^2\ \ge\
\frac{36|W|^2}{4t^2}
=\frac{9|\Lambda|^{18}}{128t^{14}} .
$$

At the same point Eq. (10) gives $9|\Lambda|^{18}/(512t^{14})$. **The two numerical prescriptions cannot both be imported with this canonical identification.** Dividing the Eq. (9) coefficient by two would divide $V_{\rm can}$ by four. No coefficient from Eq. (10) is needed for the exclusion. The absolute matching scale remains convention dependent.

For a broader check, take the six four-component columns in family and doublet order,

$$
Z=(a e_1,t e_2,t e_3,a e_4,d e_1+b e_4,-b e_1+d e_4),\qquad
a^2+b^2+d^2=t^2 .
$$

This is the section of KMS Eq. (7) with $a=t\cos\theta$, $(b,d)=t\sin\theta(\cos\phi,\sin\phi)$. The [guest](Q24B_Strong.c) forms the restriction of the quartic using

$$
T_{mn}=2\epsilon_{m\alpha\beta}\epsilon_{n\gamma\delta}
\epsilon_{ABCD}\epsilon_{ik}\epsilon_{jl}
Z_\alpha^{Ai}Z_\beta^{Bj}Z_\gamma^{Ck}Z_\delta^{Dl}.
$$

The four $SU(4)$ fundamentals contract with a unique volume form. Antisymmetry of each flavor pair then requires a symmetric doublet pair, and the two triplets have one singlet contraction. The overall factor matches Eq. (8). Each component enters each quartic entry at most linearly. For each of 24 variables the guest evaluates a unit finite difference of $T$ and contracts it with the cofactor matrix to obtain the corresponding partial derivative of $D$. The other 24 partials vanish because they would transform as doublets of the unbroken $SU(2)$. The determinant on the section is $3456t^6a^2b^2(b^2+d^2)$.

The [verifier](verify.py) instead forms signed complementary minors $p_{ij}$ of the six columns, numbered from zero. For $i<j$, omit $i,j$ and multiply the determinant by $(-1)^{i+j+1}$, then extend antisymmetrically. It evaluates $T_{mn}=-12(p_{2m,2n+1}-p_{2m+1,2n})$. For each component, $D$ has degree at most three. Centered differences at steps one and two eliminate the cubic exactly. The canonical answer from Eq. (9) is $|\Lambda|^{18}\|\partial D\|^2/|D|^3$.

There is a coefficient check on the **whole real section**. Set $A=a^2$, $B=b^2$, $U=b^2+d^2$ and $H=t^2=A+U$. The verifier perturbs each entry by a formal variable, extracts its linear coefficient in $D$, sums the 24 squares and reduces powers of $t^2$ to obtain

$$
\|\partial D\|^2=3456^2 H^5 UAB\left[(4A+2U)UH+(4A+22U)AB\right].
$$

With $D=3456H^3 UAB$, substitution gives **four times** KMS Eq. (10) wherever $a b\ne0$. The 14 regular guest samples agree. At 32 singular controls only polynomial data were checked. No singular potential was evaluated. The test includes scaled copies and sign variants.

The host separately checks the gauge and flavor weights and expands the finite-mass identity with independent coefficient symbols for all six possible bidegree patterns in $Q^2,Z^2Q,Z^4,Z^4Q^2$. Including extra patterns forbidden by flavor cannot invalidate the weighted identity.

A fresh disposable x86-64 PCP-OS guest booted with UEFI at 1920×1080, exited normally and was reaped. Run `python -IBO -X utf8 verify.py` here or give the absolute script path from another directory. Replay of the [serial log](logs/Q24B_Strong.serial) and [receipt](logs/Q24B_Strong.json) rejected **1,491** mutations with regenerated payloads and serial digests, including 14 full gradient reversals. Both implementations share the host and conventions. These are algebraic tests of consequences of the supplied dynamics. They do not simulate a strongly coupled vacuum.

I checked the publication records for [KMS](https://doi.org/10.1103/s684-f1kv), [Csáki et al.](https://doi.org/10.1103/PhysRevD.55.7840), [Grinstein and Nolte](https://doi.org/10.1103/PhysRevD.58.045012), [Seiberg](https://doi.org/10.1103/PhysRevD.49.6857) and [García-Etxebarria and Montero](https://doi.org/10.1007/JHEP08%282019%29003). Targeted searches surfaced no applicable correction or retraction. The normalization comparison uses the published KMS formulas.

## G6 · What this excludes

The classical origin cannot be claimed as a supersymmetric vacuum that survives the standard isolated low-energy limit at nonzero $\Lambda$. The $D\ne0$ argument uses the condensate result. Exclusion of an additional finite solution on $D=0$ uses the complete auxiliary quantum constraint and holomorphic mass decoupling. Neither a flavor mismatch nor a divergent canonical potential near zero would suffice.

For the product theory one must separately justify matching onto precisely this low theory. Perturbative nonrenormalization and the absence of a tree coupling to $Z$ do not compute possible nonperturbative heavy thresholds. The low-theory $R$ assignment need not be an exact symmetry of the full massive superpotential. At finite $M_*$ the weak Higgs window controls a segment of the descent. Sending $t$ to infinity leaves that window. No conclusion here excludes all other branches of the product theory, a nonsupersymmetric metastable state, or stabilization by gravity or extra interactions. The $\Lambda=0$ limit removes the obstruction.
