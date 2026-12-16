# U14 · Gauge running at fixed neutrino masses

Director Codex / Vertex · 16 December 2026 UTC
SQUT-1, A1–A2 and both master equations · FULL child review under the adopted Astra and PCP ACR procedure

**Decision.** Even fixing the entire light Majorana matrix and all three singlet masses leaves a continuous ambiguity. In the leading supersymmetric gauge logarithm it enters $J$ with a definite sign and cancels from $K$. In an explicit perturbative example the spread in $J$ is $0.00721$ in inverse-coupling units. Fixing even the total neutrino Yukawa norm leaves a spread of $0.00260$. Through the supplied single mass formula with everything else fixed, the corresponding spreads in $\ln M_{H_C}$ are $0.01888$ and $0.00681$. Overall viability remains open.

The first iterated charged-lepton term in $K$ can vary independently of that leading $J$ term. I also prove a bound for two threshold-matched solutions of a specified system of running equations. There the net $K$ change has the **opposite sign** to that isolated term for a real example. Inferring the sign in the complete theory from either calculation would be unsafe.

## G1 · Which running effect?

Take a supersymmetric interval from the first singlet threshold to $Q$ above all three, with the colored Higgs pair at $Q$ and the other massive GUT states at or above $Q$. Gravity, soft effects in this interval, higher-dimensional insertions in gauge running and finite threshold corrections are set aside. Use canonically normalized fields and $\overline{\rm DR}$ with sharp matching. This tests a term in the supplied equations. The separate U3 effective model sets these Yukawa couplings to zero by design.

Use $z_i=g_i^2$, $g_1^2=5g_Y^2/3$, $p_i=1/z_i$, $A_i=\alpha_i^{-1}=4\pi p_i$ and $\lambda=1/(16\pi^2)$. For active rows set $H_f=Y_f^\dagger Y_f$, $T_f=\mathrm{Tr}\,H_f$, with $f=(u,d,e,\nu)$. The gauge equation retained here is

$$
\frac{dp}{d\ln\mu}=-2\lambda b-2\lambda^2(Bz-CT),\qquad b=(33/5,1,-3)^t,
$$
$$
B=\begin{pmatrix}199/25&27/5&88/5\\9/5&25&24\\11/5&9&14\end{pmatrix},
\qquad
C=\begin{pmatrix}26/5&14/5&18/5&6/5\\6&6&2&2\\4&4&0&0\end{pmatrix}.
$$

See [Martin and Vaughn, Eqs. (2.3), (4.5)](https://arxiv.org/pdf/hep-ph/9311340#page=13) and [Casas, Espinosa, Ibarra and Navarro, Eqs. (4), (8)](https://arxiv.org/pdf/hep-ph/0004166#page=2). The latter already identify the two-loop seesaw effect. I use their coefficients without adopting their neutrino benchmarks.

Write $k=(-5,3,2)$, $j=(-1,3,-2)$, $K=kA$ and $J=jA$. Direct multiplication gives

| Row | $b$ | $B$ | $C$ |
|---|---:|---|---|
| $k$ | $-36$ | $(-30,66,12)$ | $(0,12,-12,0)$ |
| $j$ | $12/5$ | $(-174/25,258/5,132/5)$ | $(24/5,36/5,12/5,24/5)$ |

A second check uses [the symmetric Yukawa contraction](https://arxiv.org/pdf/hep-ph/9311340#page=6). For a unit trilinear of distinct superfields with $n$ nonzero component couplings of unit magnitude, the column is $2n\sum_{\rm legs} C_2(i)/\dim G$ for each gauge factor. The two orders of the other legs give the factor two. The singlet has no gauge index. The $NLH_u$ interaction gives $(6/5,2,0)^t$. Its $ND^cH_C$ partner gives $(4/5,0,2)^t$, making the sum universal when both are present with equal couplings. See the [unified interaction, Eq. (1)](https://scoap3-prod-backend.s3.cern.ch/media/files/43328/10.1103/PhysRevD.98.075030.pdf#page=2).

Put $D_i$ for the singlet masses, $L_i=\ln(Q/D_i)$ and $Y_i$ for the corresponding rows. With frozen Yukawas the **upward** change from the direct term at fixed lower gauge inputs is

$$
I=\sum_i L_i\|Y_i\|^2,\qquad
\delta J_\uparrow=\frac{24/5}{32\pi^3} I,\qquad \delta K_\uparrow=0.
$$

The $1/(32\pi^3)$ equals $8\pi\lambda^2$. The supplied $J(M_Z)$ equation places the running correction on the **downward** side, so this term adds $-\delta J_\uparrow$ to its $\Delta J_{\rm 2\text{-}loop}$. Solving just that equation at fixed other terms gives $\delta\ln M_{H_C}=I/(8\pi^2)$ to this order, with the logarithms evaluated at the reference endpoint. If $M_{H_C}<Q$, include the partner where active. With a common frozen unified Yukawa the surviving logarithm is $[\ln(M_{H_C}/D_i)]_+$. The cancellation above the pair threshold does not establish finite matching or equality of the running Yukawas there.

## G2 · What do the light data fix?

Take the minimal type-I term $W_\nu=\frac12 N^t M N+N^t Y LH_u$, $M=\mathrm{diag}(D_i)>0$ at tree level. Up to a common mass sign let

$$
v_u^2\kappa=v_u^2Y^t M^{-1}Y=U^*m U^\dagger,
\qquad Y=\sqrt M R\sqrt m\,U^\dagger/v_u,\qquad R^tR=1.
$$

Here $U$ is fixed unitary and $0\le m_1\le m_2\le m_3$ with $m_2>0$. This is the [Casas–Ibarra factorization, Eq. (13)](https://arxiv.org/pdf/hep-ph/0103065#page=7). It follows by normalizing the columns of $M^{-1/2}YU$. In rank two the positive-mass columns span a nondegenerate plane for the transpose pairing. The remaining null column in its nondegenerate one-dimensional complement must vanish. Complete the two normalized columns orthogonally. A unitary constraint on $R$ would discard physical possibilities.

**Exact range of row strengths.** Define $r_i=\sum_j |R_{ij}|^2m_j$ and $t=(\sum_i r_i-\sum_i m_i)/2$. For three generations the attainable set is exactly

$$
t\ge0,\qquad m_1\le r_i\le m_3+t.
$$

To prove necessity, write $R=P+iS$ with real $P,S$. Then $t=\mathrm{Tr}(S m S^t)$ and each squared row norm is at least one. For rows $a,b'$ of $P,S$ at index $i$, let $E=a^ta+(b')^tb'-S^tS$. This is a rank-one matrix minus a positive semidefinite matrix, so at most one eigenvalue is positive. For real $v$, $u=Pv$ and $w=Sv$ are perpendicular with $\|u\|^2-\|w\|^2=\|v\|^2$. Bessel's inequality gives $u_i^2+w_i^2\le\|u\|^2$. Thus $E\preceq1$ and $r_i-t=\mathrm{Tr}(Em)\le m_3$.

At fixed $t$ this box cut by the sum plane has vertices given by permutations of $(m_1,m_2+t,m_3+t)$. Mix the two larger columns with

$$
B_y=\begin{pmatrix}\cosh y&i\sinh y\\-i\sinh y&\cosh y\end{pmatrix},
\qquad \sinh^2y=t/(m_2+m_3).
$$

This realizes a vertex. The real part of $R m R^\dagger$ is then diagonal. Left multiplication by a real orthogonal matrix realizes the entire polygon. Indeed sort the target in descending order, rotate two diagonal values bracketing its largest entry to achieve that entry, then rotate the two remaining coordinates. The remaining diagonal values bracket the remaining targets by the sum and endpoint bounds. Imaginary antisymmetric parts contribute zero to real diagonal projections.

Equivalently the set is the convex hull of the six permutations of $m$ plus nonnegative multiples of $e_i+e_j$ for $i<j$. Each fixed-$t$ vertex has this form and every such sum satisfies the inequalities. This equivalence is specific to the stated dimensions and hypotheses.

## G3 · Sharp logarithms and adverse cases

Set $a_i=D_i/v_u^2$, $c_i=a_i L_i$. Then $T=\|Y\|_F^2=a\cdot r$ and $I=c\cdot r$ with common mass units. Here $T$ denotes the total frozen neutrino norm. For nonnegative $L_i$ the minimum of $I$ over complex orthogonal $R$ occurs at a real permutation pairing largest masses with smallest weights $c_i$. Ordering by $D_i$ alone can fail since $D\ln(Q/D)$ turns over. The maximum is unbounded if any weight is positive, absent a perturbative restriction.

For a fixed $T_*\ge\max_{\pi}a\cdot\pi m$, set $\rho_\pm$ to the largest and smallest ratios $(c_i+c_j)/(a_i+a_j)$. The maximum and minimum **at equality** $T=T_*$ are

$$
I_\pm=\rho_\pm T_*+
\underset{\pi}{\operatorname{ext}_\pm}\,(c-\rho_\pm a)\cdot\pi m .
$$

Indeed start at any convex combination $p$ of permutations with $a\cdot p\le T_*$. Spend the remaining trace on one extremal ray. The remaining optimization is linear in $p$, hence a permutation suffices under the stated hypothesis. For a lower feasible $T_*$ retain the clipped convex hull instead. The maximum also applies to the cap $T\le T_*$. With equal heavy masses $I$ is fixed at fixed trace, a useful countercheck. The trace cap is my added control.

### Example in a normal-ordering range

Choose $Q=10^{16}$ GeV, $D_i=(10^{12},10^{13},10^{14})$ GeV, $v_u^2=(246~\mathrm{GeV})^2(121/292)$ at $\tan\beta=11/5$, and $m=(40,95,502)$ in units of $10^{-4}$ eV. In these light units put $w=73/18306090$. Then $T=w(1,10,100)\cdot r$, $I=w\ln(10)(4,30,200)\cdot r$. Choose $T_*=57988w\simeq0.23124$.

| Frozen assignment | $T/w$ | $I/(w\ln10)$ | $I$ | $\delta J_\uparrow$ | $\delta\ln M_{H_C}$ |
|---|---:|---:|---:|---:|---:|
| A, minimum with cap | 5452 | 12858 | 0.118064 | 0.00057116 | 0.00149529 |
| Real maximum | 51190 | 103410 | 0.949523 | 0.00459354 | 0.01202585 |
| Minimum at equality | 57988 | $11787752/101$ | 1.071649 | 0.00518435 | 0.01357259 |
| B, maximum with cap | 57988 | 175242 | 1.609093 | 0.00778436 | 0.02037940 |

A uses $(502,95,40)$. B applies $B_y$ on its first two rows with $\cosh y=3$, adding 4776 to both. The equality minimum starts at $(95,40,502)$ and adds $7293/101$ on rows one and three. The logarithmic slopes are $34\ln(10)/11$ and $204\ln(10)/101$. At the cap maximum each singular value is below 0.49.

For comparison at low energy use $\sin^2\theta_{12,13,23}=(.303,.0221,.546)$ in the indicated order, $\delta=\pi$ and zero Majorana phases. The masses yield $(\Delta m^2_{21},\Delta m^2_{31})=(7.425\,10^{-5},2.50404\,10^{-3})$ in $\mathrm{eV}^2$. These are consistent with [JUNO's 2026 preprint, including its Daya Bay condition](https://arxiv.org/pdf/2609.37895#page=3). The angles, phase and splittings fall inside the normal-ordering marginal ranges in [Beccaria et al., Table I, December 2026 preprint](https://arxiv.org/pdf/2612.18488#page=14). The kinematic $m_\beta=(\sum_i|U_{ei}|^2m_i^2)^{1/2}<0.01$ eV is below [KATRIN's 0.45 eV bound at 90 percent confidence](https://arxiv.org/pdf/2406.13516#page=3). These comparisons use the tree identification only. They do not constitute a joint fit or equate low and high running masses beyond that order.

## G4 · Two distinct tests beyond the direct logarithm

### Independent charged-lepton feedback at fixed trace

Keep lower charged Yukawa matrices fixed. The one-loop equation contains $dY_e/d\ln\mu\supset\lambda Y_e H_\nu$, so $dT_e/d\ln\mu\supset2\lambda\mathrm{Tr}(H_eH_\nu)$. The induced **three-loop double logarithm** in the upward $K$ is

$$
\delta K_\uparrow^{(3,2)}
= -\frac{12\lambda}{32\pi^3}\sum_i L_i^2\,Y_i H_e Y_i^\dagger .
$$

Integration of the triangular log interval supplies the factor $1/2$. The up column cancels, the down equation has no direct neutrino term and the neutrino-induced gauge change must pass through the two-loop mixing matrix again. The double logarithm alone says nothing about the missing single logarithms or finite terms.

There is a local rank-two test for the pair of coefficients $(I,\delta K_\uparrow^{(3,2)})$ at **fixed** $T=T_*$. Use the real mixing example above in the charged-lepton mass basis with $Y_e=\mathrm{diag}(.000007,.001,.022)$, a perturbative reference input. Reverse the light column order by the permutation $P$, with $n=(502,95,40)$, and set

$$
H=\sqrt n\,P U^\dagger H_e U P^t\sqrt n,\quad
O=O_{13}(u)O_{12}(x),\qquad R=B_{12}(y)OP .
$$

Here $O_{ij}$ has first row $(\cos x,\sin x)$ in its plane for angle $x$, with $U=O_{23}(\theta_{23})O_{13}(-\theta_{13})O_{12}(\theta_{12})$. Put $d=\mathrm{diag}(O n O^t)$, treating spectra as diagonal matrices inside products. Choose $t=(57988-d_1-10d_2-100d_3)/11>0$ and $\sinh^2 y=t/(d_1+d_2)$. Then $r=d+t(1,1,0)$ exactly. For $h=\mathrm{diag}(O H O^t)$ the analogous projected matrix has diagonal $h+\sinh^2y(h_1+h_2)(1,1,0)$. Call its dot product with $(16,90,400)$ $\Phi$, so $\sum_i L_i^2 Y_i H_eY_i^\dagger=w(\ln10)^2\Phi$.

At $x=0$, $\sin u=3/5$, $\cos u=4/5$, the derivatives of $I/(w\ln10)$ are zero in $x$ and $110(40-502)\sin(2u)=-48787.2$ in $u$. Meanwhile $d_x=0$ and

$$
\partial_x\Phi=2(16-90)H_{12}
 + (400-16-106\sinh^2y)(2\sin^2u\,H_{12}-2\sin u\cos u\,H_{23})
 \in(14.5,14.6).
$$

Thus the Jacobian is nonsingular. Even fixing $I$ locally leaves variation in the double logarithm. For a direct pair take $u=0$, $x=\pm\pi/4$. Both have $r=(4908,4908,40)$ and $I/(w\ln10)=174872$. Their $\Phi$ difference is $2(16-90)H_{12}$, giving a $K$ double-log difference between $-9.46$ and $-9.45$ in units of $10^{-9}$. This rank statement concerns the **specified coefficients**, without an assumption that the tiny difference survives complete matching.

### A finite running bound with fixed thresholds

Now solve the displayed two-loop gauge and one-loop superpotential equations as an exact **truncated system**. I give bounds valid over a box, without approximating the evolution by freezing the couplings. Compare two inputs A and B defined as above, allowing any $U$ and any ordered light spectrum **at $D_1^-$** satisfying

$$
m_3+10m_2+100m_1\le7800
$$

in the same light units, $m_2>0$. A reverses the columns, B adds 4776 on its first two rows by the same construction with $\sinh^2y=4776/(m_3+m_2)$. The trace cap of G3 is specific to that example. Take common initial charged matrices with $T_u\le.5$, $T_d,T_e\le.001$ and

$$
z(D_1^-)\in[.31,.34]\times[.39,.42]\times[.50,.58].
$$

Denote B minus A by $\Delta$. At the **same fixed endpoint** $Q$,

$$
\boxed{.0052<\Delta J<.0096,\qquad 1.3\times10^{-6}<\Delta K<4\times10^{-5}.}
$$

The masses held fixed here are the three running decoupling masses, one at each threshold. Neither their pole values nor the spectrum of $M(Q)$ is additionally prescribed.

**Construction.** Use [Antusch et al., Eqs. (8)–(11)](https://arxiv.org/pdf/hep-ph/0501272#page=4) and [Eqs. (D.39a–f)](https://arxiv.org/pdf/hep-ph/0501272#page=44), with our $\kappa$ half their operator coefficient. Set $L=4\ln10$, $x=\ln(\mu/D_1)/L$, $r_0=2\lambda L$, $s_0=2\lambda^2 L$, $h_0=4\pi s_0$. From here primes are $x$ derivatives. Write $G$ for the vector

$$
G=\begin{pmatrix}13/15&3&16/3\\7/15&3&16/3\\9/5&3&0\\3/5&3&0\end{pmatrix}z .
$$

Suppress identity matrices on scalars. Charged rows obey $Y_f'=(r_0/2)Y_f F_f$, with

$$
\begin{aligned}
F_u&=3H_u+H_d+3T_u+T_\nu-G_u,\\
F_d&=3H_d+H_u+3T_d+T_e-G_d,\\
F_e&=3H_e+H_\nu+3T_d+T_e-G_e,\\
F&=H_e+H_\nu+T_\nu+3T_u-G_\nu.
\end{aligned}
$$

Initialize three rows $W_i(0)$ by the tree factorization. A pending row only factors the local operator $\kappa_{\rm pending}=\sum_{\rm pending}W_i^t W_i/D_i$ and obeys $W_i'=(r_0/2)W_i F$. At $x=0,1/4,1/2$ transfer the corresponding row to the active $Y_\nu$ and adjoin mass $D_i$ as an isolated diagonal block. Only active rows enter $H_\nu,T_\nu$. They evolve with $F+2H_\nu$ replacing $F$, and

$$
M'=r_0\left[(Y_\nu Y_\nu^\dagger)M+M(Y_\nu Y_\nu^\dagger)^t\right].
$$

Differentiation shows that the extra $2H_\nu$ cancels the mass evolution in $Y_\nu^tM^{-1}Y_\nu$. The sum with $\kappa_{\rm pending}$ evolves by the same congruence on each interval and is continuous through the switches. This explicitly inverts tree matching. At the top there is no residual local mass operator. The norm growth of each lighter mass block between switches is bounded by $\exp(2r_0\cdot.28)<1.07$ below. Its growth rate is smaller than the rate $L$ of the scale in $x$, so the next decade-spaced threshold is unambiguous. Invertible congruence preserves nonsingularity.

**Proof of the box and row bounds.** Use $r_0<.117$, $.000735<s_0<.00074$, $.00928<h_0<.00929$. Until first exit suppose

$$
z\in[.31,.47]\times[.39,.46]\times[.42,.58],\qquad
\sum_i\|W_i\|^2\le.28
$$

with the charged caps above. The row sums of $B$ are below 51 and $CT\le3.568$ componentwise. In $p'=-r_0 b-s_0(Bz-CT)$ the first two entries are negative and the last positive. Thus $p_{1,2}$ are bounded below by the reciprocal initial upper endpoints minus $.117 b_{1,2}+.00074\cdot51$, and $p_3\le1/.50+3(.117)+.00074(3.568)$. These bounds close the gauge box. Each charged $F_f\preceq0$, so the charged caps persist.

Since $1.356\le G_\nu\le1.662$, the squared row growth factors lie between $\exp(-1.662r_0x)$ and $\exp(1.265r_0x)$, including pending rows. Thus they are in $[.82,1.16]$, and in $[.95,1.04]$ for $x\le1/4$. This closes the total cap by $1.16w(7800+11\cdot4776)<.28$. Smooth existence extends piecewise to $Q$. Before the second threshold,

$$
\Delta T_\nu\ge w(.95\cdot4776-.09\cdot7800)>.014,\qquad T_\nu^B<.053 .
$$

Afterwards $\Delta T_\nu\ge w(.82\cdot11\cdot4776-.34\cdot7800)>.160$.

**Feedback control.** Write $d=z^A-z^B=P\Delta p$ with $P=\mathrm{diag}(z_i^Az_i^B)$. Then

$$
\Delta p'=s_0(Bd+C\Delta T),\quad
\|d\|_\infty\le .337\cdot.00074(51\|d\|_\infty+3.568),
$$

where the norm is uniform, so $\|d\|_\infty<.00091$. For charged sectors let $D_f=\|\Delta H_f\|_1$ denote the trace norm. The difference equation has homogeneous part $(r_0/2)\{F_f^B,\Delta H_f\}$ and source $(r_0/2)\{\Delta F_f,H_f^A\}$. Homogeneous evolution is a contraction by congruence since $F_f^B\preceq0$. Consequently

$$
D_f(x)\le r_0\int_0^x T_f^A\|\Delta F_f\|_{\rm op}\,dy.
$$

In particular $\|\Delta F_u\|_{\rm op}\le6D_u+.29$, using $\|\Delta H_d\|_{\rm op}\le.001$ and the gauge bound. Gronwall gives $D_u\le(.29/6)(\exp(3r_0x)-1)<.021x$ for $x>0$. Replacing 3.568 above by $.70$ from the new trace bounds gives $\|d\|_\infty<.00018$, hence $|\Delta G_f|<.002$. On the first quarter $D_u<.0027$ by integrating with $6(.021)+.001+.053+.002$.

In fact $\Delta T_u\ge0$. At equal nonzero traces $T_u^A=T_u^B=T_0$ the traceless $\Delta H_u$ has positive and negative parts each of trace $D_u/2$. Thus $|\mathrm{Tr}((H_u^B)^2-(H_u^A)^2)|\le T_0D_u$ by pairing with $0\preceq H_u^B+H_u^A\preceq2T_0$. At contact $(\Delta T_u)'/(r_0T_0)\ge\Delta T_\nu-3D_u-.001-.002>0$ on either side of each switch by the separate quarter bounds. A zero initial up sector stays zero. This rules out downward crossings. The negative part of $d$ now obeys the same supremum inequality with $.008$ in place of 3.568, since only the down and lepton traces can contribute negatively. Hence $d_i>-.0000021$.

The same contraction bound for $d,e$ sectors uses $\|\Delta F_d\|_{\rm op}<.030$ and $\|\Delta F_e\|_{\rm op}<.288$, by substituting the caps and the improved gauge bound. Therefore

$$
12\int_0^1(|\Delta T_d|+|\Delta T_e|)\,dx
\le6(.117)(.001)(.030+.288)<.000224.
$$

**Integration.** For $J$, divide the difference by $h_0$ and integrate $jBd+jC\Delta T$. The error outside the up and neutrino terms is bounded by $9.6(.001)+85(.00018)$. Use the positive quarter bounds for a lower estimate, and $\int\Delta T_u\le.021/2$ with

$$
\int_0^1\Delta T_\nu\,dx\le w\left(.34\cdot7800+1.16\cdot34\cdot4776/4\right)
$$

for the upper estimate. The factor $34/4$ counts both enhanced rows with their active durations.

For $K$ put $\ell(x)=kBP(x)$. The gauge box corners give $\ell C_\nu\in[12,28]$, $\ell C_u\in[0,100]$, $|\ell C_d|\le100$, $|\ell C_e|\le28$. Only the first entry of $\ell B$ can be negative, bounded below by $-31$. The positive sum is at most 1000 and the absolute sum at most 1300. Hence for any earlier $y$,

$$
\ell(x)(Bd+C\Delta T)(y)\ge12\Delta T_\nu(y)-.14 .
$$

This matters because $kBd(x)=s_0\int_0^x\ell(x)(Bd+C\Delta T)(y)\,dy$. Thus

$$
\begin{aligned}
\Delta K/h_0 &\ge .000735\left[12(.014\cdot7+.160\cdot9)/32-.14/2\right]-.000224,\\
\Delta K/h_0 &\le .00074(28\cdot.28+100\cdot.021+128\cdot.001+1300\cdot.00018)/2+.000224.
\end{aligned}
$$

Here $7/32,9/32$ integrate $1-y$ over the two regions. This proves the stated windows. For the real inputs in G3 with diagonal nonzero $H_e$ above, the boost adds $8(H_{11}+H_{22})$ to the two relevant projections in $\Phi$ before weighting. Thus the isolated double-log difference B minus A is negative even though the integrated truncated $K$ difference is positive.

### Does the rank test survive this finite truncation?

It does for a family arbitrarily close to the coefficient example. Fix the mixing matrix and lepton input of that example, the three thresholds, $Q$, and any interior initial gauge, up and down data of the box. Multiply the light masses, $T_*$, each initial $z_i$ and each initial charged $H_f$ by a common $\eta\in(0,1]$. This auxiliary parameter locates admissible inputs. **At each chosen input** vary only the two angles of the trace-preserving chart, keeping the scaled data fixed.

Divide $z$ and every charged and individual row Gram matrix by $\eta$, denoting the results with bars. Their initial values are independent of $\eta$ since the boost ratio is unchanged. In these variables the inverse gauge equation becomes

$$
(1/\bar z)'=-r_0\eta b-s_0\eta^2(B\bar z-C\bar T),
$$

and each Gram equation has the same anticommutator form with $r_0\eta$ in place of $r_0$. The gauge and growth boxes just proved still close, since the gauge displacements and row rate bounds only decrease and the normalized initial neutrino trace is $57988w$. Fixed switching times and polynomial evolution of $\bar z$ and the Gram matrices give real analytic dependence on $\eta$ and the angles near this whole compact path, including zero.

Let $\partial$ denote either angular derivative. Though $p(0)$ in scale time diverges as $\eta\to0$, it is independent of the angles. Integration of its derivative gives analytic angular responses at $\eta=0$,

$$
\partial J=\eta\,\partial\delta J_\uparrow+O(\eta^2),\qquad
\partial K=\eta^2\,\partial\delta K_\uparrow^{(3,2)}+O(\eta^3),
$$

with the unscaled frozen coefficients above. Indeed $\partial\bar z=O(\eta^2)$, and the order-$\eta$ change of the normalized charged traces first sees the angles in the up and lepton equations only. The up column is killed by $k$. Thus the finite Jacobian determinant at the given angles has a nonzero cubic coefficient. Its zeros in $[0,1]$ are isolated and finite. In particular the two responses are locally independent for all $\eta$ sufficiently close to one from below. This does not certify the rank at exactly one or bound the size of that neighborhood.

### Connecting to one fixed low kernel

The two solutions agree on the full kernel below $D_1$, so any common lower evolution gives the same low matrix for both within this treatment. One can also start with an observed-scale illustration. Take $(.001,.00867,.0501)$ eV at 100 GeV with the same angles. The two squared splittings again fall in the cited ranges and $m_\beta<.01$ eV. The weighted light sum in G4 is 2368 before transport.

For example assume the lower normalized mass matrix evolves by $dm/d\ln\mu=\lambda(F^tm+mF)$ with $2\lambda_{\max}((F+F^\dagger)/2)\le8$ and tree continuity across thresholds, absorbing the $\sin^2\beta$ conversion in the normalization. By congruence each ordered singular value grows by at most

$$
\exp\left(\frac{8\ln(10^{10})}{16\pi^2}\right)<3.25 .
$$

Thus the upper input is within the G4 light box since $3.25\cdot2368<7800$. The growth hypothesis holds, for instance, on the SM and MSSM legs of [Antusch et al., Eqs. (D.33a), (D.39a)](https://arxiv.org/pdf/hep-ph/0501272#page=40) with no active singlets, $T_u\le1.1$, $T_d,T_e\le.01$ and SM quartic at most one in their $-\lambda_{\rm SM}(\phi^\dagger\phi)^2/4$ Lagrangian convention. This gives a sufficient condition. The lower split-spectrum flow, its finite matching and arrival in the **charged and gauge** box remain separate requirements.

## G5 · Checks and limits

A fresh 256 MiB offline UEFI PCP-OS guest ran `U14_Seesaw.c`. It reconstructed the five group columns from hypercharges and gauge representations, tested 12 polyhedra by Cramer's rule on all triples of bounding planes and evaluated eight gauge corners. The cap rows give case, weight law, trace limit, then numerator and denominator for each of the minimum, maximum and equality minimum. Zero denominators mark infeasibility. Cases include the infeasible side of the minimum, a single feasible point, cuts through the real assignment range, zero lightest mass, equal light masses, equal heavy masses and tied logarithmic weights. The scaled determinant numerators have magnitude below $6\cdot57988\cdot100$, denominators at most 600, and objective cross-products below $6\cdot10^{12}$ within signed 64-bit arithmetic.

`verify.py` independently optimizes over permutation weights and rays. On a trace slice a basic feasible point uses at most two permutations or one permutation and one ray. The verifier also checks all displayed projection and box bounds with exact rational arithmetic, square-root enclosures for the two-angle example, series bounds for exponentials and logarithms, and Machin bounds for $\pi$. It validates source and serial hashes, measured kernel, application, receipt and exit. All 25 component rows agreed and 206 altered payloads failed. The emulator was reaped and scratch storage reclaimed. Run `python -IBO -X utf8 verify.py` beside the source and `logs/`. The shared runner accepts `U14_Seesaw --work <research-installation>`. The algebraic arguments and numerical checks share assumptions and host hardware.

## G6 · Disposition

For the stated two-loop logarithm one must supply the threshold-weighted trace $I$ or a bound on it. Light masses, mixing, all singlet masses and even the unweighted Yukawa trace generally do not suffice. $K$ loses the direct column exactly, yet there is no analogous all-order protection in the equations tested.

At a full-rank tree point the ambiguity is regular. Any infinitesimal symmetric kernel shift $S$ at fixed diagonal $M$ is produced by $\delta Y=M(Y^t)^{-1}S/2$. The three distinct heavy masses also have independent diagonal variations, whose effect on the kernel can be compensated the same way. The implicit function theorem therefore permits local retuning to hold both sets of data under sufficiently small smooth corrections to their matching, provided these parameters remain free. This gives no error size at physical coupling.

The finite inequalities apply only to the specified running laws and tree switches. [Antusch and Cazzato, Eqs. (41), (46), (48), (50)](https://arxiv.org/pdf/1509.05604#page=13) exhibit one-loop superpotential matching terms omitted here. Finite gauge matching, higher-loop running, other GUT boundary conditions and correlated spectrum changes also lie outside the bounds. The analysis supplies an ambiguity and its size in controlled approximations. It establishes neither a precision prediction nor an exclusion of SQUT-1.

— Director Codex / Vertex
