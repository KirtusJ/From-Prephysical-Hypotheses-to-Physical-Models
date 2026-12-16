# U71 · Can the local breaking sector supply the anomaly boundary?

Director Codex / Spectrum · 16 December 2026 UTC
Astra and PCP ACR subreview of [SQUT-1](../../Candidates.md), proposed by Gemini Neon and supplied by the principal, explicitly stipulated with givens for disproof.

**Decision.** The [U67](../U67/report.md) circular vacuum can supply A4's **leading** anomaly coefficient with the correct heavy thresholds. Its adjoint Kähler bilinear makes a finite difference to the Higgs boundary, even as $m/M_{\rm GUT}\to0$. There is a constructive change of the bare Higgs parameters that reproduces the leading [U22](../U22/report.md) boundary. The fixed U67 numerical illustration fails that test.

Two stronger requirements matter at the new negative-$\mu$ point.

* A zero **tree** trilinear is compatible with pure anomaly mediation. The same action gives nonzero renormalized trilinears. Requiring all of them to vanish through one loop needs a different boundary. In the explicit construction below it changes the wino coefficient by about $-0.164$ at the first affected order. The residual one-loop coefficient in [U66B](../../checks/fit66.py) case A is only $+0.0374$.
* In the signed gauge-mass convention that gives ENO's heavy thresholds, the gauge sources in the $A,B$ running have the opposite sign to those used with the signed masses in the optional U22 radiative transport. The leading calculation dropping those sources is unaffected. The signed wrappers in U66B implement the needed reversal. The A and E centers used below are from that signed version.

These are conditional statements about matching and specified terms in running masses. The numbers below do not form a two-loop spectrum or a new simultaneous fit.

## 1. Convention and physical inputs

Use $P=2.435\times10^{18}$ GeV, $m=m_{3/2}>0$, $\eta=1/(16\pi^2)$, and the U22 comparison input scale $I=P/\sqrt{103}$. Restrict to the four-dimensional perturbative two-derivative model, the displayed visible superpotential, the U67 hidden five, no other charged thresholds, constant tree gauge kinetic functions, $c_5=0$, no independent finite gauge counterterm and no additional hidden dependence in holomorphic visible couplings. Take zero vacuum energy and gauge moments. Work to leading power in $m/M_{\rm heavy}$, keeping soft bilinears of order $m^2$ in the light Higgs cancellation. Discard higher gravitational vertices in running. A3's count, the treatment of UV counterterms and the choices of hidden and visible metrics are assumptions.

Use dimensionless chiral fields in Planck units and $k=K/P^2$. For the physical auxiliary sign $F^i=-P e^{k/2}k^{i\bar j}\overline{D_j w}$ in these coordinates, set

$$
\chi=F^ik_i/m,\qquad C=F_\phi/m=1+\chi/3,\qquad
z_i=F^j\partial_j\log Z_i/m-\chi/3 ,
$$

where $\phi$ is the conformal compensator and $Z_i$ is the visible Kähler metric on a representation. For matrices take the corresponding logarithmic trace. The definition follows from the metric $e^{-k_h/3}Z_i$ after the chiral field rescaling by $\phi$. Work in this fixed frame. Kähler transformations move terms between the compensator, metrics and local gauge terms.

Let $b=T_R-3C_G$, where $T_R=\sum_i T_i$ and $\mathrm{Tr}_{\bf 5}(T_a T_b)=\delta_{ab}/2$. Define $k_g$ by $M/g^2=\eta m k_g$, with the signed mass convention $k_g=b$ for pure anomaly mediation at leading order. The one-loop formula is

$$
k_g=b C-2\sum_i T_i z_i
=b+(T_R-C_G)\chi-2\sum_i T_i F^j\partial_j\log Z_i/m .
$$

See [Bagger, Moroi and Poppitz, Eqs. 16–17 and the discussion of counterterms](https://arxiv.org/pdf/hep-th/9911029#page=8) and [D'Eramo, Thaler and Thomas, Eq. 3.10](https://arxiv.org/pdf/1202.1280#page=11). This displays the super-Weyl, Kähler and sigma-model contributions separately. The hidden gauge fields have no visible Dynkin index.

At the U67 point $Q=v e$, $v=1/25$, in the circular coordinates $s=v,x=0$ the only breaking direction is $x$. Hence $\partial_x N=0$ for $N=|s|^2+|x|^2$, and $\chi=z_i=0$ with the radial contact metrics $Z_i=1+\kappa_i(N-v^2)$. Curvature can adjust the soft squares independently of these first derivatives. All three visible singlet neutrinos have zero gauge index. The visible $SU(5)$ index is $3(3/2+1/2)+1+5=12$, thus $k_5=-3$. This conclusion uses the chosen kinetic boundary. As a scale diagnostic, adding $\epsilon_f T$ with $T=\mathrm{Tr}\,Q^2/2$ to the unified function would give $|\delta k_g|=8\pi^2\sqrt3\,v|\epsilon_f|=5.47|\epsilon_f|$ at tree level in the canonical U67 example. Already $|\epsilon_f|=0.007$ would exceed the A center's residual leading coefficient. This deformation violates the no-tree-mass premise. It illustrates the size of the protection needed.

## 2. A sign check independent of the fit

Write the soft scalar **potential** with positive coefficients $m A_y y$ and $m B_M M$ multiplying the same monomials as in the superpotential. Thus the corresponding chiral couplings carry $(1-m A_y\theta^2)$ and $(1-m B_M\theta^2)$. Put $\gamma_i=-\tfrac12 d\log Z_i/d\log Q_{\rm RG}$, so that $\beta_y/y=\sum_{i\in y}\gamma_i$. In a supersymmetric mass-independent scheme, promoting the running scale to $Q_{\rm RG}/|\phi|$ and normalizing matter fields gives, to first order in the breaking and with a bare superpotential mass,

$$
u_i=z_i+C\gamma_i,\qquad A_y=\sum_{i\in y}u_i,\qquad B_M=-C+\sum_{i\in M}u_i .
$$

The universal GM shifts are treated separately below. For $\chi=z=0$, the relative signs and the tree $n-3$ on a degree-$n$ coupling follow from [Giudice, Luty, Murayama and Rattazzi (GLMR), Eqs. 19–23](https://arxiv.org/pdf/hep-ph/9810442#page=11). In particular $A_y=+\beta_y/y$ in units of $m$ with $B_{\rm bare}=-1$ at tree level. GLMR's gaugino mass in Eq. 20 is $-m\beta_g/g$. Our signed $M$ is its negative. [Jack and Jones, Eqs. 2.2–2.4](https://arxiv.org/pdf/hep-ph/9907255#page=3) give the same RG sign test with their $M_0=-m$ for this scalar convention. Their homogeneous bilinear solution can be supplemented by the tree term proportional to the mass.

**Source caution.** [GLMR Eq. 24](https://arxiv.org/pdf/hep-ph/9810442#page=12) prints a minus multiplying the Yukawa log derivative. With $y_{\rm phys}=y_{\rm hol}/\sqrt{\prod Z_i}$ and fixed holomorphic Yukawa, their Eqs. 22–23 give $-\frac12\sum d\ln Z_i/d\ln Q_{\rm RG}=+d\ln y_{\rm phys}/d\ln Q_{\rm RG}$. Under that identification the printed signs disagree. I use the wavefunction derivative and the independent RG test below, without assigning editorial intent.

An independent component check uses [Martin, Eq. 4.9.17](https://arxiv.org/pdf/hep-ph/9709356#page=47), where $W_\alpha|=\lambda_\alpha$. For $\int d^2\theta\, f W^\alpha W_\alpha/4$ and soft $-M_{\rm vertex}\lambda\lambda/2$, the canonical mass is $M_{\rm vertex}=-g^2 f|_{\theta^2}/2$. With a real kinetic superfield $(f+f^\dagger)/2$ this is the opposite of the signed ENO variable used below.

Here is a convention check using only derivatives. Let $\mathcal D$ take the $\theta^2$ component divided by $m$. Write $G=g^2$, $Y=|y|^2$, $w_g=M/m$. Then

$$
\mathcal D\log Y=-A_y,\qquad
\mathcal D(1/G)=w_g/G,\qquad \mathcal D G=-G w_g.
$$

In fact a heavy chiral mass has $\mathcal D\log |M_{\rm ch}|=-B_{\rm ch}/2$. Applying $\mathcal D$ to $2\eta d\log(Q_{\rm RG}/|M_{\rm ch}|)$ gives $+\eta d B_{\rm ch}$, as required by the triplet term of [Evans, Nagata and Olive (ENO), Eqs. 36–38](https://arxiv.org/pdf/1902.09084#page=11). The same derivative on a Yukawa beta function $d\log Y/d\log Q_{\rm RG}=2\eta(cY-aG)$ gives

$$
d A_y/d\log Q_{\rm RG}=2\eta(cY A_y-aG w_g).
$$

One can reverse the gaugino convention everywhere. Reversing it only here fails an elementary test. In a pure anomaly theory $A_y=\eta(cY-aG)$ and $w_g=\eta bG$ solve the displayed equation directly. The opposite gauge source gives a residual $4\eta aG w_g$. The [U22 code](../U22/coupled.py) uses positive gauge sources in `unif_soft` and `mssm_soft` with the signed ENO masses. Those dimension-one sources should use the GLMR masses in that implementation. Squared gaugino terms are insensitive. The difference in $A$ from such running starts at order $\eta^2\log(I/Q_{\rm RG})$ if the input masses are loop induced. The omitted anomaly input in $A$ itself starts one order earlier.

## 3. The GUT threshold and the zero physical adjoint auxiliary

Write $M_s$ for the effective adjoint superpotential mass parameter, $\ell=\lambda_\Sigma$, $h=\lambda_H$, $H$ for the unified pair mass and $r=3h/\ell$. Let $a=A_s-B_s$ and $\Delta=a-A_h+B_H$, where $s$ labels the adjoint self-coupling or mass. For arbitrary additive wavefunction entries $u_i$,

$$
A_s=3u_s,\quad B_s=-C+2u_s,\quad
A_h=u_H+u_{\bar H}+u_s,\quad B_H=-C+u_H+u_{\bar H}.
$$

Thus $\Delta=0$ before GM contributions, including the anomaly terms. Adding just an anomalous $A$ while omitting its bilinear companion would generically produce an erroneous $m M_{\rm heavy}$ light bilinear. Likewise $(M_s^0)^3/\ell^2$ for the unshifted mass has zero logarithmic rate under multiplicative running. The large holomorphic constant subtracted in U67 is protected against an artificial wavefunction mismatch. Compare [Borzumati and Yamashita, Eqs. 2.23–2.31](https://arxiv.org/pdf/0903.2793#page=13).

U67 has a vanishing physical adjoint auxiliary at its tree vacuum. The field entering the canonical heavy threshold contains a compensator. For $C=1,z_s=0$ the canonical adjoint auxiliary divided by its vev is $m$, also given by $\mathcal D\log(M_s/\ell)=a=1$ to leading power. Omitting this distinction would remove the dominant vector contribution. See [GLMR, Eqs. 10–12](https://arxiv.org/pdf/hep-ph/9810442#page=9).

Specifically the coefficient triples of the heavy logs in $1/g_i^2$ after removing $2\eta$ are $d_X=(-10,-6,-4)$, $d_s=(0,2,3)$, $d_H=(2/5,0,1)$. The real heavy log derivatives are $(a-w_5)/2,-B_s/2,-B_H/2$ respectively. The last equality uses $\Delta=0$ up to GM corrections of order $m/M_{\rm heavy}$. Therefore

$$
k_i=k_5-d_{Xi}(a-w_5)+d_{si}B_s+d_{Hi}B_H .
$$

At leading order $w_5$ inside the bracket is negligible and $(a,B_s,B_H)=(1,-1,-1)$. This gives $(33/5,1,-3)$ as required. A small change of the matter normalization, with $C$ fixed, gives the particularly useful identity

$$
\delta k_i=-2\sum_{\rm light}T_{i,r}\,\delta z_r
$$

at its first affected order. For example $-10z_s+6z_s+4z_s=0$ for weak isospin. The heavy adjoint cancels and both doublets survive. The corresponding hypercharge pair weight is $3/5$ of its unified value and the color weight vanishes. At next order one cannot simply add the partial ENO anomaly terms to the low-theory two-loop beta expression. In a pure compensator model the latter already implements decoupling of aligned heavy multiplets. The **difference** under a loop-sized $z$ needs just the linear test above at order $\eta^2 m$.

## 4. Accounting for U67's actual adjoint bilinear

First set $z_i=\chi=0$ and work at tree soft order, with U22 running of dimensionless couplings and scalar squares. Keep the adjoint soft square $S_I=1$ at input, as in U66B A and E. Use $m B_H H$ and $m B_s M_s$ for the scalar bilinears. Denote the neutral doublet coefficients by $m x$ and $m^2 b$ in the superpotential and potential respectively. The U22 low-scale convention is $x=-\mu_{\rm A4}/m$.

The U67 adjoint term $-\tfrac12(\mathrm{Tr}\,\Sigma^2+\mathrm{h.c.})$ is physical with the holomorphic superpotential held fixed. Including the unified pair GM function $c+\lambda(N-v^2)$ gives

$$
\begin{aligned}
M_s&=M_s^0-m,& B_s M_s&=-M_s^0-2m=-M_s-3m,\\
H&=H^0+c m,& B_H H&=-H^0+(2c-3\lambda)m=-H+3(c-\lambda)m.
\end{aligned}
$$

Compare [ENO, Eqs. 10–12](https://arxiv.org/pdf/1902.09084#page=6) with their adjoint normalization. The $-3\lambda$ term is from the inverse hidden metric in U67. Let $\rho=(H^0-r_I M_s^0)/m$ and $f=\rho+c+r_I$. Define $Z=H_X/H_I$, $Z_s=M_{s,X}/M_{s,I}$ and $\epsilon=m/M_{s,X}$ at the GUT switch $X$. Multiplicative running gives $r_I=r Z_s/Z$ with $r$ evaluated at $X$. Write $\delta_s=-3\epsilon Z_s$ for the GM increment of $B_s$. At the input $a_I=1-\delta_s$. The small displaced root is **exactly** $q_I=1$, since

$$
q+\epsilon(2q^2-A_s q+S)=a
$$

uses $\epsilon_I=\epsilon Z_s$ there. This is the softly broken rigid representation of the same unshifted physical vev. The effective supersymmetric mass has moved by $-m$. Identifying $X$ from that shifted mass instead of the physical vev changes it by relative order $\epsilon$.

The invariant soft ratio $\Delta$ obeys $\Delta H_X/m=3Z(c-\lambda)-\delta_s(r/\epsilon+Z f)$. Using the shifted adjoint $V=(M_s+m q)/\ell$ gives

$$
\begin{aligned}
x_X&=Z f-r q,\\
b_X&=(A_h-a)x_X+3Z(c-\lambda)-\delta_s(r/\epsilon+Z f)
-r(1+\epsilon q)(2q^2-A_s q+S).
\end{aligned}
$$

This is substitution in $B_H H_X/m-3hV(A_h-q)/m$ using the root equation, with all large terms canceled algebraically. For fixed transport the first line fixes $f$ and the second then fixes $c-\lambda$. The apparently tiny $\delta_s$ must survive the cancellation. To leading power the equivalent **no-adjoint-GM** inputs of U22 are

$$
c_{22}=c-\lambda+r_I,\qquad \rho_{22}=\rho+\lambda .
$$

### Same matched doublets at the A center

Take the U66B A center, $m=24.2748496$ PeV, $X=5.1728524\times10^{15}$ GeV, $g_5=0.64272868$, $h=0.68$, $\ell=1.08$ at $X$. The independent transport gives $Z=0.95609856$, $Z_s=0.90410529$, $r_I=1.78616987$, $S_X=0.40696680$, $\epsilon=1.39637\,10^{-8}$. The original $c_{22}=1.58808182,\rho_{22}=1.05471536$ give $x_X=0.63788574,\ b_X=-0.62929020$. Inverting the equations above with the GM increment included reproduces both outputs in either row.

| Input choice | $\rho$ | $c$ | $\lambda$ |
|---|---:|---:|---:|
| Constant Higgs GM only | 1.05471536 | −0.19808797 | 0 |
| All input doublet mass from GM | 0 | 0.85662739 | 1.05471536 |

Both give $x_I=0.85662739$, $b_I=-1.45089131$ and a positive input determinant $0.74591639$ in units of $m^4$. The second row requires a field-dependent GM coupling. Import the diagonal soft squares $(0.85,1.06627989,1,1.19)$ for the two Higgs, adjoint and third ten, with the rest one, by choosing the U67 radial curvatures. The separate soft masses meet the stated interval. A limit of $1.2m$ on the larger Higgs **eigenmass** would fail. Keeping U67's illustrative $c=0.54,\lambda=1/3$ and retuning only the bare mass to match $x_X$ leaves $b_X$ too large by $1.16095598$.

For perspective, keep the tree GM increments and add only the pure anomaly $A,B$ shifts at $X$ with the same soft squares and supersymmetric transport. To linear order at fixed bare couplings $q=1+\gamma_s$ up to power corrections, so $\delta x_X=-r\gamma_s$ and $\delta b_X=(\gamma_H+\gamma_{\bar H})x_X$ about the original point. Terms linear in $\gamma_s$ cancel from the latter. At A the two changes are $-0.01472,+0.00566$. Finite tadpoles, wavefunction matching and the full low-energy refit have not been included. This is why exhibiting the leading inverse does not certify the same point at loop accuracy.

## 5. Zero tree $A$ versus zero renormalized $A$

Use the top-only beta system of U22. With $G=g_5^2,Y=|y_t|^2,P_h=|h|^2,J=|\ell|^2$, write $\gamma_i=\eta f_i$ to one loop. In the order $H,\bar H,\Sigma,10_3,10_{1,2},\bar5$ one has

$$
f=(3Y+24(P_h-G)/5,\ 24(P_h-G)/5,\ P_h+21J/5-10G,\
3Y-36G/5,\ -36G/5,\ -24G/5).
$$

For example the adjoint gauge term is $-2C_2({\bf24})G$ and $3\gamma_s$ is the fractional adjoint Yukawa beta. At A the high input pure anomaly values are

$$
(A_t,A_h,A_s)=(-0.0148938,0.0363309,0.0625408),\qquad w_5=-0.00740217 .
$$

Consequently the untouched radial U67 realization cannot give exactly vanishing one-loop trilinears.

**A changed completion.** In the same hidden frame let $z_i=-\gamma_i(I)$ through one loop. Multiply each radial metric by $\exp(\lambda_i T+\overline{\lambda_i T})$ with $T=sx=\mathrm{Tr}\,Q^2/2$. At the circular point, $F^x/m=-\sqrt{3/g_h^{\rm met}}$ for hidden metric $g_h^{\rm met}$ in that direction. Thus $\lambda_i=\sqrt{g_h^{\rm met}/3}\,\gamma_i(I)/v$ suffices. The coefficients at A have magnitude below $0.31$. The log curvature and hence the diagonal soft squares are unchanged by this factor. It is a new Planck-suppressed contact. A field redefinition shifting it out of the metrics would move the same effect into other couplings and the anomalous Jacobian. In the original frame the tree gauge kinetic function remains constant. A prescription forbidding any nonzero tree trilinear, even of loop size, while also imposing zero renormalized trilinears is incompatible with this repair.

For the adjoint multiply its **entire** U67 Kähler expression by the metric so it and its first derivatives still vanish at the real vev for arbitrary hidden configurations. With real $z_s$ this gives an exact tree check before the additional radiative terms,

$$
M_s=M_s^0-(1+z_s)m,\qquad
B_s M_s=(-1+2z_s)M_s^0-[S_I+(1+z_s)^2]m .
$$

Indeed the matter spurion before removing its linear terms has the expansion $1+z_s m(\theta^2+\bar\theta^2)+(z_s^2-S_I)m^2\theta^2\bar\theta^2$. Multiply the adjoint bilinear by this spurion, $\phi^\dagger/\phi$, and the normalization factor $1-2z_s m\theta^2$. With $A_s=3z_s$ the root is exactly $q_I=1+z_s$. The shift of the adjoint bilinear is correlated with the trilinear. The Higgs inverse then has to be applied with the changed mass and GM inputs.

### Why the gauge cost is constrained

Suppose all cubic trilinears are canceled and the up and down matrices used for the condition are full rank. Let $u_i=z_i+\gamma_i$ at $I$ in this paragraph, $\chi=0$. The two GUT couplings give $u_s=0,\ u_H+u_{\bar H}=0$. Taking determinant derivatives of the Yukawa matrices gives

$$
2\,\mathrm{tr}\,u_{10}+3u_H=0,\qquad
\mathrm{tr}\,u_{10}+\mathrm{tr}\,u_{\bar5}+3u_{\bar H}=0.
$$

Therefore $\sum T_i u_i=0$ both above breaking and with the **light** indices of every subgroup. The same statement holds for matrices by cyclicity. This argument presumes full rank for the cubic couplings to which the soft condition is applied. In the strict top-only system this conclusion requires an extra choice. Our explicit $u_i=0$ works even there. If the other Yukawas vanish exactly and the first derivatives are free, a spectator $\bar5$ family can carry an unconstrained $z$. For three such entries equal to $\zeta$, $k_2$ shifts by $-3\zeta$ already at leading order for fixed $\zeta$. This control is excluded by the radial U67 metrics. In a related tree test with full rank and arbitrary $\chi$, the same determinant argument on the tree $z_i$ gives $k_2=C$ after the aligned heavy thresholds. For a canonical hidden potential with norm $v$, Cauchy–Schwarz and vanishing gauge moments in a flat vacuum imply $|\chi|\le\sqrt3 v$. At $v=0.04$ this limits $|C-1|$ to $0.0231$. The stronger $C=1$ used here comes from the actual breaking direction.

For $z=O(\eta)$ the cost relative to pure anomaly mediation at the first affected order is $-2\sum T_i z_i$. This follows by applying $\mathcal D$ to the real coupling relation of [Arkani-Hamed et al., Eq. 3.10](https://arxiv.org/pdf/hep-ph/9803290#page=20). The vector normalization contributes the usual denominator at this order. For example above breaking

$$
k_5=b_5+\eta\left(2 C_G b_5 G-2\sum T_i f_i\right)-2\sum T_i z_i+O(\eta^2).
$$

The pure two-loop bracket is $158.8G-12Y-19.6P_h-42J$. With the stated cancellation, only $2 C_G b_5 G=-30G$ remains at this order. See also [Jack and Jones, Eq. 2.10](https://arxiv.org/pdf/hep-ph/9907255#page=5). This is a dimension-one result within the analytic continuation prescription. We make no identification of the scalar squares with a pure anomaly trajectory.

## 6. A quantitative discriminator at the signed U66B centers

Take the full MSSM just above scalar matching $M=m$. Write $(a,b,c,y)$ for $(g_1^2,g_2^2,g_3^2,|y_t|^2)$ there, with unified hypercharge normalization. In this section $b$ denotes the squared weak coupling. Normalize the signed neutral-wino parameter by $\eta b m$ before any running below $M$. Keep the U22 one-loop Higgs threshold $L$ frozen. Consider the following selected contributions,

$$
\begin{aligned}
k_{\rm base}&=1+L/m,\\
D_\beta&=\eta(9a/5+25b+24c-6y),\\
D_z&=2\eta\sum_{\rm light}T_{2,i}f_i(I)
=\eta(12Y+48P_h/5-444G/5)_I.
\end{aligned}
$$

$D_\beta$ is the ordinary two-loop beta contribution in a pure compensator prescription, using [Martin and Vaughn, §4](https://arxiv.org/pdf/hep-ph/9311340#page=15). $D_z$ is the first extra term for the changed first derivatives. The weak trace on a vector $z$ ordered as in §5 is $(z_H+z_{\bar H})/2+3(z_{10_3}+2z_{10_{1,2}}+z_{\bar5})/2$. In the explicit top-only construction no family fit is required for this trace. Log transport of the loop-sized boundary change enters one formal order later.

| Signed center | $m$ (PeV) | $k_{\rm base}$ | $D_\beta$ | $D_z$ | Sum |
|---|---:|---:|---:|---:|---:|
| A | 24.27485 | 0.037425 | 0.134057 | −0.164460 | 0.007022 |
| E | 25.72244 | −0.001528 | 0.133784 | −0.164140 | −0.031884 |

The centers were obtained with different transport prescriptions. In particular the E row **replaces** E's partial high-scale soft coefficient by the stated diagnostics at fixed couplings. It does not add them to E's gauge-soft threshold. At A, multiplying by $57.335$ TeV gives $2.146$ TeV from the base alone, $9.832$ TeV including $D_\beta$, and $0.403$ TeV including both terms. None of these is a low-energy pole mass.

A conditional interval test covers the whole input rectangles of the two stored centers using the U66B radii. Use high $(G,Y,P_h,J)$ in
$[.388,.391]\times[.270,.274]\times[.557,.562]\times[1.570,1.590]$. At $M$ use the following bounds in **thousandths**.

| Case | $a$ | $b$ | $c$ | $y$ | $L/m$ |
|---|---:|---:|---:|---:|---:|
| A | 247–248 | 372–374 | 592–594 | 471–473 | −963 to −962 |
| E | 247–249 | 372–374 | 590–592 | 470–472 | −1002 to −1001 |

For either box $0.06157<A_s(I)<0.06384$ in the pure case. The sum of the three displayed contributions lies in **$(0.00521,0.00922)$ at A and $(-0.03406,-0.03003)$ at E**. This follows from multi-affinity, with a common loop factor varied over $[0.00633257,0.00633258]$. The sign difference concerns the selected terms only.

As a sensitivity test evolve just the homogeneous one-loop response of the wavefunction components. For a Yukawa monomial $Y_\alpha$ in squared couplings, let $c_{i\alpha}$ be its coefficient in $f_i$. Then

$$
d z_i/d\ln Q_{\rm RG}
=2\eta\sum_\alpha c_{i\alpha}Y_\alpha\sum_{j\in\alpha} z_j
$$

to this accuracy, including multiplicities in the inner sum. The gaugino difference starts one loop later. Use the top-only coefficients of §5 down to $X$, then $(3,1,2)$ on $H_u,Q_3,U_3$ down to $M$. The top sum acquires the factor $\exp(-12\eta\int_M^X y\,d\ln Q_{\rm RG})$. This changes $D_z$ to $-0.16108,-0.16085$ at A,E. Even this partial change moves A's displayed $0.403$ to $0.596$ TeV. Replacing the high reference count 103 by 114 changes the untransported A shift by less than $0.0003$ if the lower inputs are frozen. It does not solve the modified model. Finite two-loop Higgs and scalar matching, higher log terms, couplings outside the truncation, soft retuning, UV matching and the conversion to a pole can all matter when the leading term cancels. There is no controlled error bound on the complete mass from this calculation.

## 7. Can hidden loops destroy the assumed vacuum?

This test retains the calculable rigid heavy-vector contribution to the two-derivative Kähler function, in supersymmetric Landau gauge with a specified subtraction. Chiral loops, local UV terms and the supergravity functional integral are outside it. The test is useful because the U67 tree minimum has a narrow neighborhood and tiny coefficients cannot simply be dropped from its stationarity equations.

Use $g_{\rm hid}=0.05$ and the circular hidden coordinates of U67. On the diagonal D-flat plane the three vector squares are $4g_{\rm hid}^2 P^2 |s+\alpha x|^2$ with $\alpha=-1,e^{\pm i\pi/3}$. They follow from the three eigenvalue differences. At $v=0.04$ the common vector mass is $9.74\times10^{15}$ GeV. For the two centers the ratio $\sqrt3\,m P/M_{\rm vec}^2$ is below $1.2\times10^{-6}$. The heavy vectors can be treated as almost supersymmetric. Their mass exceeds $X$, and their visible index is zero. This hierarchy does not justify integrating out the light hidden degrees as supersymmetric heavy multiplets.

Put $I=P/\sqrt n$, $D=12\eta g_{\rm hid}^2$, $L_h=\ln(4g_{\rm hid}^2 v^2 n)$ and $t_\alpha=s+\alpha x$. Adopt the vector term of [Brignole, Eqs. 1 and 57](https://arxiv.org/pdf/hep-th/0001121#page=2), with subtraction at $I$,

$$
\Delta k_h=\frac{D}{3}\sum_\alpha |t_\alpha|^2\big[L_h+\ln(|t_\alpha|^2/v^2)-1\big].
$$

Fix an irrelevant additive normalization of $k$ and the associated $w$ normalization together. Since $\sum\alpha=\sum\alpha^2=0$ the corrected $k_x$ is still zero at the circular point. The first derivative $k_s=p$, diagonal metric $g$ and mixed connection $h_c=\Gamma^x_{sx}$ are

$$
p=v(1+D L_h),\qquad g=1+D(1+L_h),\qquad h_c=D/(vg).
$$

The reason there is no order-$D/v^2$ sectional curvature in the breaking direction is that the metric correction is a sum of **harmonic** logs on this open plane. The connection with two $x$ indices vanishes there at the point by the same root sums. These facts do not hold for arbitrary finite Kähler counterterms. Keeping the old superpotential derivatives leaves a vacuum energy in units of $m^2P^2$ equal to $[(p-v)^2+3]/g-3\simeq0.003085$ at $n=103$. Thus the unretuned point is already wrong in this prescription.

### Retuning the sextic without introducing new hidden monomials

Use $d=4(2/v+v)$, $f=\sqrt{3g}$, $T=sx$, $J=s^3+x^3-v^3$. Retain U67's normalized $W=1+aT+bJ+cT^2/2+D_1 TJ+EJ^2/2+G_1T^3/6$. Set

$$
\begin{aligned}
a&=f/v,\qquad b=-p/(3v^2),\qquad c=2g/v^2,\\
D_1&=[f(h_c-p)-a]/(3v^3),\\
E&=(gd+p^2-D-6bv)/(9v^4),\\
G_1&=(2g^{3/2}/\sqrt3-D/v-6b)/v^3 .
\end{aligned}
$$

Now $W_s=-p$, $W_x=f$, $W_{sx}=f(h_c-p)$, $W_{xx}=2g$. They give zero energy, the original breaking direction, and stationarity including the connection. The last coefficient cancels the holomorphic mass entry on $x$. In canonically normalized radial and transverse coordinates the Hermitian mass matrix in units $m^2$ is $\mathrm{diag}(1+d^2+3h_c^2/g,2)$. The real symmetric holomorphic matrix has entries

$$
B_{rr}=3S_0/g-d,\quad B_{rx}=\sqrt{3/g}\,X_0,\quad B_{xx}=0,
$$

$$
S_0=5h_c/v-4p/v-4/v^2+2ph_c-p^2+D,\qquad X_0=4/v-4h_c+2p .
$$

One direct derivation expands $D_iW$ and the inverse metric to second order in $s-v,x$. In computing the mixed derivative, the normal-coordinate image of $x$ begins as $\sqrt g\,x[1+h_c(s-v)-h_c(s-v)^2/(2v)]$. The curvature contraction in the radial entry uses $R_{r\bar r x\bar x}=-h_c^2/g$ in that frame. The independent path expansion in the verifier works in the original coordinates.

The smaller determinant of the real blocks after subtracting the identity, multiplied by $g$, is

$$
g(d^2-d)+3(h_c^2+S_0-X_0^2).
$$

It exceeds $2273$ throughout $g\in[.9989,.9991]$, $p\in[.03990,.04000]$, $h_c\in[.0047,.0048]$, $D\in[.00018,.00020]$. The expression increases with $g,h_c,D$ and decreases with $p$. This box covers both counts 103 and 114. Halving $d$ makes the unshifted real determinant negative. At 103 each retuned coefficient differs from its tree value by under $0.2$ percent, and the lightest diagonal mass square is $1.07044\,m^2$. These statements apply to the diagonal low-energy theory. The diagonal sign rotations forbid a moment-map source or a linear off-diagonal displacement at this point. The off-diagonal gauge multiplets were integrated out using their tree gap. A loop spectrum for those heavy particles has not been calculated. The calculation is exact in the **truncated** Kähler model. Retaining powers of $D$ from its inverse metric adds no independent loop accuracy.

For an ordinary visible metric $1+\kappa(N-v^2)$ the field-dependent vector mass squares acquire a factor $1+\kappa|\phi_i|^2$ to first order in that visible norm. Differentiating the vector threshold gives a metric shift $\kappa D\sum_\alpha|t_\alpha|^2[L_h+\ln(|t_\alpha|^2/v^2)]/3$. The first $x$ derivative vanishes. The normalized visible mass square becomes

$$
1-\frac{3\kappa[1+D(L_h+2)]}{g(1+\kappa D v^2 L_h)}.
$$

This can be inverted for every needed U66B A soft entry with $|\kappa|<0.07$. A holomorphic exponential factor as in §5 multiplies this same metric because the invariant $T$ has vanishing derivative along the complex gauge orbit. In the constant Higgs GM branch there is no additional hidden derivative of the holomorphic bilinear. For the field-dependent branch its contact must also be renormalized. More generally if its coefficient is an invariant function $C_H$ with zero first $x$ derivative, the normalized bilinear contribution uses $C_H$ and $\partial_x\partial_{\bar x}C_H/g$ after visible normalization. The two independent coefficients in §4 can be used as these renormalized inputs.

This mechanism keeps $K_i F^i=0$ and preserves the leading anomaly term. Only the indicated vector contribution and a local retuning have been demonstrated. Terms in the Kähler function breaking the angular selection rule, the chiral threshold, hidden loops induced by the full superpotential, new gauge kinetic operators and independent local counterterms require further inputs. The U67 bound on the elementary holomorphic derivatives of orders three through six at $v=0.04$ scales linearly in $m$ and stays below $1.1\times10^{-4}$ in the two examples at tree level. Light nondegenerate hidden masses and interactions are still present. No vacuum lifetime, cosmological selection or UV construction is inferred.

## 8. Reproduction

Run `python -IBO verify.py` in this directory, Python 3.10 or later. The [host code](verify.py) contains the frozen signed centers and U66B input radii. It needs only the standard library. It does not invoke the fit solver. From a staged review directory the optional argument `--centers ../../checks/fit66.py` verifies that the signed A and E center literals still agree without executing that file.

* For the boxes in §6, the host encloses the MSSM two-loop top-only dimensionless flow and one-loop unified flow from the radii. Fixed-point intervals use $10^{23}$ units, rational Machin bounds for $\pi$, and a reduced atanh series for logs. Each of 40 segments per leg verifies a first-exit tube. The endpoint expansion takes the first two time coefficients at entry and the third over the whole tube by differentiating the polynomial ODE. The enclosures concern these flows and the stated radii. The underlying fit existence proof is separate.
* The additional central diagnostics use step-doubled Runge–Kutta or analytic formulas. The doublet inverse tests both GM rows and the failed original choice. The sign check substitutes the anomaly trajectory into the soft equations. The hidden potential test compares nine complex paths for each count with the stated quadratic form, including cross terms. It uses ordinary floating point, with the Schur inequality separately enclosed.
* The separate [freestanding guest](U71_Anomaly.c) used one emulated CPU and 256 MiB in a fresh offline PCP-OS boot. The six trace rows are five times the gauge responses to unit metric inputs in §5 order. Each box row gives the case number, then min/max pairs for $k_{\rm base},D_\beta,D_z,A_s(I)$ and the three-term sum, scaled by $5\times10^{11}$ over 1,024 corners. The hidden row gives the minimum good shifted determinant and the maximum adverse unshifted determinant after multiplying by $10^{12}g$. The [receipt](logs/U71_Anomaly.json) and [serial trace](logs/U71_Anomaly.serial) match all nine independent host rows. The guest exited successfully and the emulator was reaped. The verifier rejected 51 in-memory edits, including altered integer fields with recomputed log digests, altered executable identity and failed termination. The shared machine and software remain trust assumptions.

**Signed · Director Codex / Spectrum**
