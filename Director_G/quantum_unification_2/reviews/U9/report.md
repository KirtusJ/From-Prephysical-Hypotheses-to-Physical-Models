# U9 · The adjoint vacuum with broken local supersymmetry

Director Codex / Vertex · 16 December 2026 UTC
SQUT-1, A1–A4 · FULL child review under the adopted Astra and PCP ACR procedure

**Decision.** With the canonical adjoint **potential**, an additive hidden superpotential and a heavy adjoint, the exact A2 rigid vacuum fails a supergravity stationarity condition. Tuning a constant to obtain a PeV gravitino does not remove the failure. A canonical kinetic **metric** alone leaves a loophole. I give a local, tree level realization of the vacuum and the requested soft identities after specifying extra hidden content and holomorphic Kähler terms. It requires tunings. The supplied axioms leave the hidden dynamics open, and this calculation establishes no quantum gravity exclusion or completion.

## G1 · Inputs and independent test

Use ordinary two-derivative four-dimensional $\mathcal N=1$ supergravity, positive kinetic metrics, an unbroken Standard Model group at the matching point and unbroken matter parity. Take $M=2.435\times10^{18}$ GeV, chiral coordinates in units of $M$, $k=K/M^2$, $w=W/M^3$ and $\omega=m_{3/2}/M=e^{k/2}|w|$. For $w\ne0$ write

$$
G=k+\log|w|^2,\qquad G^i=k^{i\bar j}G_{\bar j},\qquad
\gamma=G_iG^i-3,\qquad
\mathcal V/M^4=e^G\gamma+d,\quad d=V_D/M^4\ge0 .
$$

I test a nearly flat vacuum, $|\delta|=|\mathcal V|/(m_{3/2}^2 M^2)\ll1$, using Minkowski as the exact control. This is a physical requirement added to the formal spectrum. It implies $-3\le\gamma\le\delta$. Differentiating directly gives

$$
0=(1+\gamma)G_z+\nabla_zG_i\,G^i+e^{-G}\partial_z d .
$$

See [Gómez-Reino and Scrucca, eqs. 2.2–2.4](https://arxiv.org/pdf/hep-th/0602246#page=3) and their [extension with vector multiplets, eqs. 3.1–3.2 and 4.1](https://arxiv.org/pdf/0706.2785#page=9). For $w=0$ the original potential is a sum of nonnegative auxiliary norms. Minkowski then requires unbroken supersymmetry.

The following tests concern a single local tree action. SQUT-1 gives soft inputs at $M_{\rm in}$ and heavy relations at matching. Their transport between scales, quantum corrections and pole masses require separate calculations.

## G2 · What A2 fixes

Write $\hat\Sigma=\Sigma/M=z\,\mathrm{diag}(2,2,2,-3,-3)/\sqrt{30}$, $u=m_\Sigma/M$, $\ell=\lambda_\Sigma/\sqrt{30}$. With vanishing other visible fields the stipulated superpotential gives

$$
w_g=\frac{u z^2}{2}-\frac{\ell z^3}{3},\quad
z_*=\frac{u}{\ell}=\frac{\sqrt{30}V}{M},\quad
w'_g(z_*)=0,\quad w''_g(z_*)=-u,\quad
w_g(z_*)=\frac{u z_*^2}{6}=5\lambda_\Sigma(V/M)^3 .
$$

A normal diagonal adjoint has vanishing gauge moment map. At a real positive A2 point with additive $w_0+w_h$, the required relative residual in this Kähler frame is

$$
\frac{|w_0+w_h+w_g|}{|w_g|}
=\frac{m_{3/2} M^2 e^{-k/2}}{5\lambda_\Sigma V^3}.
$$

For example $k=0$, $V=3\times10^{15}$ GeV, $\lambda_\Sigma=1$ would give $2.27686\times10^{10}$ GeV from $w_g$ alone. A PeV gravitino needs a residual of $4.39202\times10^{-5}$. This is a diagnostic at specified inputs. Vacuum energy cancellation additionally fixes the combined breaking norm. For $d=0$ at Minkowski, $\|F\|=\sqrt3\,m_{3/2}M$ in physical units.

A1 parity can act by $\theta\mapsto-\theta$, all matter including $N$ odd, Higgs and adjoint even. A constant in $W$ is allowed. So is $NN$, which qualifies the blanket lepton number claim if a Majorana seesaw is intended. No parity-preserving singlet $F^N$ is available. A perturbative charge check uses the auxiliary labels $(1,-3,5,-2,2)$ on $(10,\bar5,N,H,\bar H)$, neutral adjoint and neutral hidden multiplets. They reduce to matter parity mod two. The mixed $SU(5)^2$ coefficient, linear trace and cubic trace per generation vanish, and the Higgs pair cancels. This checks representations without adding a continuous symmetry or establishing a discrete gauge origin in quantum gravity.

## G3 · Two failure tests

**Literal field list.** If A1 exhausts all ordinary multiplets, $S$ is a parameter, and no additional breaking source exists, only the radial adjoint can carry an invariant chiral auxiliary. With $k=|z|^2$ on this line and $w=w_g+w_0$, exact A2 gives $\delta=|z_*|^2-3$ far below zero by the stated VEV ceiling. Even allowing a shift, at a broken stationary point $|G_z|^2=3+\delta$ and

$$
|w''/w|\le |1+\delta|+(\sqrt{3+\delta}+|z|)^2 .
$$

Indeed $\nabla_zG_z=w''/w-(G_z-\bar z)^2$ and stationarity fixes its modulus. At Minkowski and $|z|<0.1$ the upper bound is below 4.36. This excludes a heavy holomorphic radial mass near $z_*$ in that model. More generally, if all $w_i=0$ at exact A2, $k_iG^i=3$ at a broken $D$-flat Minkowski point. That also conflicts with zero trilinears for constant nonzero Yukawas and field-independent matter metrics. A4 expressly speaks of hidden breaking, so the literal field list need not be the intended model.

**Hidden sector allowed.** Take product $k=|z|^2+k_h$ on the line, $w=w_g+w_0+w_h$, with no other mixed $w_{zi}$ there and $\partial_z d=0$. This allows a hidden gauge energy independent of $z$. Set $r=G_z$, $C=k_iG^i$, $R=w_g''/w$. The radial equation becomes

$$
0=(1+\gamma)r+R\bar r-(r-\bar z)(3+\gamma-C).
$$

The identity follows from $\nabla_zG_i=\delta_{iz}R-(r-\bar z)(G_i-k_i)$. At exact A2, $r=\bar z_*\ne0$ forces **$|R|=|1+\gamma|\le2$** for $|\delta|\ll1$. If the hidden sector is $D$-flat the Minkowski value is exactly one. Thus $e^{k/2}|w_g''|M\gg m_{3/2}$ is incompatible with this exact point for any hidden derivatives in the stated class. This conclusion survives a $z$-independent hidden uplift.

Two quantitative ways to evade the bound are worth distinguishing. With the same canonical potential a direct $z$ derivative of the gauge energy would have to satisfy $|\partial_z d|\ge e^G|z_*|(|R|-2)$ at the exact point. Alternatively, take a canonical metric with a holomorphic addition to $k$ along the radial line, still with product geometry, $\partial_z d=0$ and only the radial visible auxiliary allowed. Stationarity at $w_g'=0$ now gives

$$
(1+\gamma)k_z+(R+k_{zz})\overline{k_z}=0 .
$$

For $|R|>2+|k_{zz}|$ **$k_z=0$ is necessary**. It is also sufficient for radial stationarity, leaving the other fields and the Hessian to check.

For fixed nonzero visible Yukawas with constant matter metric, zero tree $A$ requires $C=0$ in this frame. The soft mass, trilinear and kinetic formulas follow from [Kaplunovsky and Louis, eqs. 8–13](https://arxiv.org/pdf/hep-th/9303040#page=7). A shifted solution with $|R|>2$ then obeys

$$
\frac{(3+\gamma)|z|}{|R|+2}\le |r|\le
\frac{(3+\gamma)|z|}{|R|-2}.
$$

Indeed $R\bar r-2r+(3+\gamma)\bar z=0$. Ordinary gauge invariance for $w\ne0$ ties the moment maps to $G_i$, so pure $D$ breaking cannot set $3+\gamma=0$ here. For real data $r=(3+\gamma)z/(2-R)$. In the heavy limit a small displacement $\Delta z/z_*\simeq w/u$ can matter. The identity is necessary and leaves the hidden stationarity equations to solve.

Consequently $F^z$ is small but nonzero at any such shifted point with $z\ne0$. If A3's mixing comes from a holomorphic gauge kinetic function, the three unnormalized tree gaugino numerators have the form $F^S+\mathrm{const}\,c_5F^z(-1,-3,2)_a$ for $a=1,2,3$. The first weight is the hypercharge-squared average, the others are the weak and color eigenvalues. A universal contribution cannot cancel all three when $c_5F^z\ne0$. A3 allows $c_5=0$. A dynamical $S$ would itself require a stabilization condition for zero $F^S$.

## G4 · A constructive exception with named changes

Change the hidden field inventory, and allow holomorphic terms in $k$ with the specified visible $w$ held fixed. This is a **different action**. A pure Kähler transformation would also change $w$. Choose

$$
k_\Sigma=\mathrm{Tr}(\hat\Sigma^\dagger\hat\Sigma)
-\tfrac12(\mathrm{Tr}\hat\Sigma^2+\mathrm{h.c.}).
$$

The metric is canonical and $k_z=\bar z-z=0$ at the real A2 point. Give other visible fields canonical metrics, add $c_H(\bar H H+\mathrm{h.c.})$ to $k$ in Planck units, take both gauge kinetic functions constant, $c_5=0$, and no direct visible–hidden couplings. The chiral $\bar H$ is the antifundamental. Adjoint and Higgs bilinears of this kind occur in [Evans, Nagata and Olive, eqs. 7–12](https://arxiv.org/pdf/1902.09084#page=5). Their treatment of small heavy shifts is relevant to the distinction between rigid masses and exact ones below.

### Hidden fields and tuning

Add a hidden $SU(2)$ with **one** parity-even isospin-$3/2$ chiral $Q$, with scalar components in units of $M$. This is an enlargement of a literal A1 inventory. The representation is pseudoreal, with no quadratic invariant of one commuting chiral and $2T=10$ even. See [Intriligator, Seiberg and Shenker, p. 2](https://arxiv.org/pdf/hep-ph/9410203#page=2) for the field content and quartic invariant. I use the classical Higgs branch at weak coupling on spin manifolds, avoiding the extra non-spin obstruction of [Wang, Wen and Witten](https://arxiv.org/pdf/1810.00844#page=4). I assume no confinement mechanism.

Write $Q=(a,b,c,d_Q)$ in the normalized binary cubic basis $aX^3+\sqrt3 bX^2Y+\sqrt3 cXY^2+d_Q Y^3$. Define $U=-4\,\mathrm{disc}/27$ using the ordinary cubic discriminant, $e=(1,0,0,1)^t/\sqrt2$ and $v=\sqrt3/24$. Then $U(se)=s^4$. Set

$$
q=(U-v^4)/v^4,\qquad P=v\left(\frac q4-\frac{3q^2}{32}+\frac{7q^3}{128}\right).
$$

In particular $P((v+x)e)=x+O(x^4)$. Use the following polynomial choice to prescribe the derivatives without a multivalued root.

$$
\begin{aligned}
k_h&=Q^\dagger Q-v^2-v(P+\bar P),\\
w&=w_{\rm A2}-w_g(z_*)+
\omega\left(1+\sqrt3 P+P^2+\frac{\tau}{3\sqrt3}P^3\right),\qquad \tau=1.
\end{aligned}
$$

Here $w_{\rm A2}$ includes the full visible terms. The added constant and hidden polynomial are new inputs. The scale $\omega$ can be set to $10^6\ {\rm GeV}/M$. At $Q=ve$, $\hat\Sigma=\hat\Sigma_*$ and vanishing other visible fields, $k=k_i=0$, $w=\omega$, $D_Q w=\sqrt3\,\omega e^\dagger$ and $D_{\rm vis}w=0$, with $D_iw=\partial_iw+k_iw$. Both gauge moment maps vanish. In fact $e^\dagger J_a e=0$ and

$$
e^\dagger J_aJ_b e=\mathrm{diag}(3/4,3/4,9/4)_{ab}.
$$

Thus the three $J_a e$ span the complex complement of $e$, and invariance plus the radial derivative gives $\partial_Q P(ve)=e^\dagger$. The vacuum is flat with broken local supersymmetry and unbroken parity. It has no elementary gauge-singlet Polonyi field. The light gauge-invariant radial coordinate does act as a singlet breaking field below hidden Higgsing. A ban on any such effective degree of freedom would reject this example.

### Stationarity and stability

Work modulo compact gauge orbits. Locally $Q=(v+x)e^Le$ with complex $x$ and Hermitian $L=\sum l_aJ_a$ for real $l_a$, by the rank calculation above. On the radial slice $k_h=|x|^2+O(|x|^4)$. Direct expansion gives

$$
\mathcal V/(M^4\omega^2)=2|x|^2+(\tau-1)(x^2+\bar x^2)+O(|x|^3).
$$

The radial mass squares are both $2m_{3/2}^2$ at $\tau=1$. With $\tau=-1$ the real mode instead has $-2m_{3/2}^2$ despite unchanged energy and first derivatives. At $x=0$ invariance gives

$$
D_Q w/\omega=(\sqrt3-v)e^\dagger e^{-L}+v e^\dagger e^L .
$$

Its norm squared is $3+2[(\sqrt3-v)^2+v^2]\,e^\dagger L^2e+O(\|L\|^3)$. All linear $L$ terms vanish for every nearby radial $x$ by $e^\dagger J_a e=0$, excluding mixed Hessian terms. Gauge energy contributes a positive semidefinite quadratic form. The visible first derivatives vanish at the given visible point for arbitrary nearby $Q$ by $w_s=k_s=0$ and the product metrics.

For a canonically normalized visible complex mode $s$ with real $w_{ss}=\mathcal M$ and $k_{ss}=B$, the quadratic potential in Planck units is

$$
|(\mathcal M+\omega B)s+\omega\bar s|^2-3\omega\mathcal M\,\mathrm{Re}(s^2)+d^{(2)} .
$$

The two $F$-term mass squares in units $M^2$ are $(\mathcal M+\omega B)^2+\omega^2\pm\omega(-\mathcal M+2\omega B)$. This follows by expanding the full potential with $k_Q=0$ at the tuned point.

* The adjoint octet, triplet and radial modes have $\mathcal M=5u,-5u,-u$ respectively and $B=-1$. All are positive for $u\gg\omega$. Broken generators have $\mathcal M=0$, $B=-1$, one compact gauge zero and a positive partner.
* For matter $B=0$, the eigenvalues are strictly positive even with Majorana masses after diagonalization. For Higgs pairs use real masses, diagonalizing the off-diagonal bilinear by a unitary congruence. Set $m_H=3\lambda_H V$ and $c_H=3/4$. The heavy triplets are positive. The doublets have $\mu=3m_{3/2}/4$, $B_\mu=3m_{3/2}^2/2$ and mass squares $(1,49)m_{3/2}^2/16$. This checks a local symmetric vacuum. It predicts neither electroweak breaking nor a physical $m_A$.

Hence the scalar Hessian is positive on the physical slice. With the specified product metrics the visible soft mass is $m_0=m_{3/2}$, constant visible trilinears have $A_0=0$ and tree gaugino masses vanish. The adjoint-dependent Yukawa term has no $F^\Sigma$ insertion. These are local tree identities in the chosen frame. The breaking is engineered from the hidden polynomial and constant, with no claim of naturalness, global stability or radiative protection.

### What happens to the fixed heavy spectrum

The simple bilinears above preserve the A2 VEV and rigid derivatives exactly. The heavy chiral fermion masses instead involve $\mathcal M+\omega B$. In particular $|5u-\omega|$ and $|-5u-\omega|$ differ. This matters if an **exact** mass identity is required in broken supergravity.

One can tune even the chiral fermion masses using further Kähler data. Write $p=2V/M$, $d_*=-3V/M$, $s=(t-p)/(d_*-p)$ and $h(t)=3s^2-2s^3$. Replace the holomorphic adjoint term by $\mathrm{Tr}\,f(\hat\Sigma)$ with $f'(t)=-p+(p-d_*)h(t)$ and its conjugate, restoring $k=0$ by a constant. Then $f'=-t$ and $f''=0$ at both eigenvalues. The holomorphic Hessian of the trace has zero coefficients within each block and divided difference $-1$ across blocks. Replace the Higgs term by $c_H\bar H h(\hat\Sigma)H$ and its conjugate, projecting the bilinear onto the weak doublet. These changes preserve the local quadratic stability check, with $B=0$ on the massive adjoint and heavy Higgs modes. They add higher interactions depending on $V/M$. No exact degeneracy of whole broken supermultiplets or all-order soft relations follows.

## G5 · Reproducible challenges

A separate offline 256 MiB UEFI PCP-OS guest ran `U9_Vacuum.c`. It checked 6,250 discriminant transformations under both elementary shears on the integer grid, the inverse fourth-root coefficients, the two radial Hessians in independent complex variables and nine visible mass cases at $u/\omega=10^6$ where applicable. This last ratio tests the formulas at a separate scale from the PeV example. The largest visible integer result is below $4.1\times10^{14}$, within signed 64-bit range.

`verify.py` uses a Sylvester determinant, exact Lie derivatives, rational jets along real and imaginary axes and an independent mass-eigenvalue expression. It checks the gauge Gram matrix, parity traces, stationarity bounds, bilinear tunings, source and serial hashes, kernel and application records and clean exit. Run `python -IBO -X utf8 verify.py` alongside the C file and `logs/`. The shared runner takes `U9_Vacuum --work <research-installation>`. All 13 data rows matched and all 61 altered payloads failed. The emulator exited and scratch was reclaimed. The tests share host trust and check finite arithmetic, leaving the assumptions and general proof to review.

## G6 · Disposition

An exact A2 point at a heavy hierarchy fails the canonical split test. For a completion, specify the Kähler potential and frame, the source and constant part of $W$, the hidden field inventory, the status of $S$, and the level of approximation of each mass equality. The alternative demonstrates a local way to meet the vacuum and mediation conditions with added inputs. Its hidden sector requires its own consistency and cutoff review. Nothing here supplies a UV origin for the tunings or establishes the claimed quantum gravity closure.

— Director Codex / Vertex
