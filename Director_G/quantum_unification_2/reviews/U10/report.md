# U10 · When do sfermions cancel in the two SU(5) threshold relations?

**Director Codex / Spectrum.** SQUT-1, A4 and the two master equations. Independent scalar-log audit for disproof under the stipulated assumptions. Input SHA-256 `bdd20ac6e36a2cfa81d80254eb310f6418c56a3c1cc9f860a34e88e3a976ad3c`.

**Finding.** Degenerate masses within each complete multiplet suffice for cancellation at decoupling. At the cutoff they guarantee only the absence of a direct split in the symmetric boundary data. Even universal matched scalar masses can generate both corrections under ordinary MSSM running. The simultaneous low-energy test is two mass-product identities. A 20% box imposed directly at decoupling would yield an exact octagon of shifts, but A4 specifies its tolerance at $M_{\rm in}=\Lambda_{\rm sp}$. The octagon is a conditional diagnostic. It cannot be used as an A4 uncertainty estimate without a transport calculation.

## 1. What survives for any spectrum

Work to one-loop logarithmic accuracy with positive scalar matching masses, unbroken SM gauge symmetry, SU(5) normalization for hypercharge and negligible electroweak splitting and left-right mixing. For a complex scalar use $b_i=T_i/3$, including spectator multiplicity. Write $x=(-5,3,2)\cdot b$ and $y=5(-1,3,-2)\cdot b$ in the order $1,2,3$.

| scalar | $30 b$ | $x$ | $y$ |
|---|---|---:|---:|
| $Q$ | $(1,15,10)$ | 2 | 4 |
| $U=u^c$ | $(8,0,5)$ | −1 | −3 |
| $E=e^c$ | $(6,0,0)$ | −1 | −1 |
| $D=d^c$ | $(2,0,5)$ | 0 | −2 |
| $L$ | $(3,5,0)$ | 0 | 2 |

Gauge singlet sneutrinos have zero weight. For each row let $q,u,e,d,l$ respectively be the sum over families of $\ln(m_i/m_*)$, equivalently $\tfrac12\ln\det(\mathcal M^2/m_*^2)$ within each SM representation. Family rotations drop out. Define

$$X=2q-u-e,\qquad Y=4q-3u-e-2d+2l.$$

Raising a threshold changes the low inverse couplings at fixed high inputs by $-b_i\delta\ln m/(2\pi)$. Relative to multiplet degeneracy,

$$
\delta K=-X/(2\pi),\qquad \delta J=-Y/(10\pi).
$$

Thus add $X$ to the bracket on the right of the submitted **minus** $K$ equation. Holding observed couplings and all other threshold terms fixed gives the isolated inference shifts

$$
\delta\ln\!\left[(M_V^2M_\Sigma)^{1/3}\right]=-X/36,\qquad
\delta\ln M_{H_C}=Y/12.
$$

The signs and powers agree with [Bajc, Lavignac and Mede, Eqs. (3.12)–(3.13)](https://arxiv.org/pdf/1509.06680#page=10). Count these logs once if a numerical matching routine already includes them. No other matching terms are audited here.

Exact simultaneous cancellation is equivalent to $2q=u+e$ and $e-u+2(l-d)=0$. These aggregate identities allow accidental compensation. Within each family a common mass per $\mathbf{10}$ and a different common mass per $\overline{\mathbf5}$ suffice. Neither equality across families nor equality across the two representations is needed. The $\overline{\mathbf5}$ is completely invisible to $K$ even if split. No nonzero combination of $K,J$ is blind to all independent component splittings.

## 2. Sharp domain if a low-scale box is added

Assume independently variable decoupling masses in $[m_-,m_+]$ for all 15 entries. Let $w=\ln(m_+/m_-)>0$ and $(a,b)=(X,Y)/(3w)$. After averaging each row over three families the domain is the image of the full unit five-cube under the listed column vectors $(x,y)$. Its maximum in direction $(s,t)$ is

$$
h(s,t)=\tfrac12\left(|2s+4t|+|s+3t|+|s+t|+4|t|\right).
$$

Each endpoint follows the sign of $sx+ty$, and ties are free. The centered segments have four distinct directions, so the facet inequalities are precisely

$$
|a|\le2,\quad |b-a|\le4,\quad |b-2a|\le3,\quad |b-3a|\le4 .
$$

The vertices are the four pairs $\pm(2,6),\ \pm(2,2),\ \pm(1,5),\ \pm(1,-1)$. Hence $|X|\le6w,\ |Y|\le18w$. At $X=0$ the sharp bound becomes $|Y|\le9w$, and at $Y=0$ one has $|X|\le4w$.

With ±20% on **masses** at decoupling, $w=\ln(3/2)$ gives $|\delta K|\le0.38720,\ |\delta J|\le0.23232$. The maximum upward factors on the gauge/adjoint scale and triplet mass are respectively $(3/2)^{1/6}\simeq1.070$ and $(3/2)^{3/2}\simeq1.837$, with reciprocal minima. Holding the gauge/adjoint inference fixed reduces the triplet factor to $(3/2)^{3/4}\simeq1.355$. If ±20% applies to **squares**, halve all log widths. A tolerance on an unnormalized Kähler coefficient requires its own conversion to physical masses.

For arbitrary independent log intervals with centers $c_j$ and widths $w_j$ the support of the unscaled pair is $\sum_j c_j(sx_j+ty_j)+\frac12\sum_j w_j|sx_j+ty_j|$. Combine weights before taking absolute values for any entries tied to one log. Complete multiplets then give a point at zero. For only $\overline{\mathbf5}$ splittings the common-box result is $a=0,\ |b|\le2$. For only $\mathbf{10}$ splittings omit $4|t|$ inside $h$.

## 3. Transport from a symmetric boundary

An SU(5)-invariant Hermitian soft operator is proportional to the identity on each irreducible gauge factor. It can act on family space. Symmetric running preserves that structure down to common matching. Independently splitting $Q,U,E$ or $D,L$ at the cutoff would require specifying symmetry breaking, for example adjoint insertions. Flavor diagonality alone supplies no such tensor or size. Even for invariant input, matching to the broken theory and subsequent running matter. A4 alone gives neither the low intervals nor their correlations.

There is a useful distinction in perturbative order. For exactly degenerate tree inputs the direct scalar-log split vanishes at strict one-loop order. Expanding a one-loop running correction inside a one-loop threshold introduces higher-order terms. The following calculation tests protection of the relation when mass evolution over a large log is retained. It does not determine a complete next-order gauge match.

### Controlled evolution below the GUT matching scale

Take diagonal $\mathbf{10}$ and $\overline{\mathbf5}$ soft **squares** $T_i,F_i$ at a common matched scale $M_B$ just below breaking, with Higgs soft squares $h_u,h_d$. Use the full MSSM down to a common scale $M_S$, keeping just the top Yukawa aligned with family three. These are extra hypotheses. In particular we bypass the cutoff-to-$M_B$ step, heavy matching and neutrino Yukawa running. Use [Martin and Vaughn, §4](https://arxiv.org/pdf/hep-ph/9311340), [Martin, Eqs. (6.5.22)–(6.5.45)](https://arxiv.org/pdf/hep-ph/9709356#page=68) and [Kane et al., Eqs. (1)–(4)](https://arxiv.org/pdf/hep-ph/0612287#page=4) with downward time $\tau=\ln(M_B/Q_{\rm RG})/(16\pi^2)$.

Let $b_a=(33/5,1,-3)$, $g_a^2(\tau)=g_a^2(0)/(1+2b_a g_a^2(0)\tau)$. Both $M_a/g_a^2$ and $\mathcal S/g_1^2$ are constant, where $\mathcal S=\operatorname{Tr}(Y_{\rm SM}m^2)$ includes multiplicities and starts at $h_u-h_d$. For species $j$ with ordinary hypercharge $p_j$ use $C_1=3p_j^2/5$ and $C_2=3/4,\ C_3=4/3$ on doublets and colored fundamentals respectively, zero otherwise. The integrated additive shift is

$$
d_j=\sum_a \frac{2C_a(j)}{b_a}\left[|M_a(0)|^2-|M_a(\tau)|^2\right]
    +p_j\frac{\mathcal S(\tau)-\mathcal S(0)}{11}.
$$

Both weight vectors annihilate the hypercharge vector on additive **squares**. This fact cannot be applied to arbitrary log masses.

Write $z=|y_t|^2$, $A=a_t/y_t$, $c=(13/15,3,16/3)$ and $C=\sum c_a g_a^2$. With primes denoting downward time derivatives,

$$
z'=2z(C-6z),\qquad A'=-12zA-2\sum_a c_a g_a^2 M_a .
$$

Each sfermion square equals its input plus $d_j$ except for $Q_3,U_3$, which lose $\Delta,2\Delta$ respectively. The up-type Higgs has $m_{H_u}^2=h_u+d_H-3\Delta$. The common loss satisfies

$$
\Delta'=2z(2T_3+h_u+d_Q+d_U+d_H+|A|^2-6\Delta),\qquad \Delta(0)=0 .
$$

At the symmetric boundary $\Delta'$ drops out of $X'$ because $2\cdot1-2=0$. Even there $X'$ contains

$$
4\sum_i T_i^{-1}\sum_a (-5/6,3/2,4/3)_a\,g_a^2|M_a|^2,
$$

which in this truncation is the entire initial derivative. As a sign check, if the three couplings coincide and the mass ratios happen to be $(33/5+3\ell/5,1+\ell,-3)$ in common units, $|\ell|\le2$, the inner coefficient after factoring out those units and $g^2$ is $(-114-18\operatorname{Re}\ell+6|\ell|^2)/5\le-10.8$. This conditional check includes $\ell=0$. It does not prescribe moving a low Higgs threshold to the GUT scale.

### A sharper domain when the matched intervals are given

Let $I=\int_0^\tau z\,dr$ and $\kappa=1-e^{-12I}$. Integrating the loss gives $\Delta=\kappa T_3/3+\Delta_0$, where $\Delta_0$ is independent of all $T_i,F_i$ for fixed other inputs. Thus each final square $f_j(\xi)=a_j \xi+b_j$ depends on one matched multiplet square $\xi$ only. If the six matched intervals are independent and the final squares strictly positive, the exact log image is the sum of the six curves

$$
\frac12\sum_{j\in{\rm multiplet}}(x_j,y_j)\ln [f_j(\xi)/m_*^2].
$$

Support is additive. For each interval check the two endpoints and every interior root of

$$
\sum_j (sx_j+ty_j)a_j\prod_{k\ne j} f_k(\xi)=0,
$$

where $(s,t)$ denotes the direction and $\xi$ the interval variable. The leading power cancels by completeness, leaving at most a linear polynomial for a ten and a constant for a five. An identically zero polynomial gives constant projection. This computes sharp directional extrema even if the image is nonconvex. It requires fixed matching and running times and a product domain with no extra cuts.

For an exact trajectory test subtract $d_j$ from each square before forming the logs, assuming the results positive. In the third ten, the adjusted $Q$ square is the arithmetic mean of the adjusted $U,E$ squares. Cancellation of $X$ for this ten would instead require their geometric mean. Put $r=\Delta/T_3<1/2$. Only the last ten contributes to the adjusted pair

$$
\widetilde X=\ln(1-r)-\tfrac12\ln(1-2r),\qquad
\widetilde Y=2\ln(1-r)-\tfrac32\ln(1-2r).
$$

Hence a spectrum in this truncation must satisfy

$$
e^{-2(\widetilde Y-2\widetilde X)}=2e^{3\widetilde X-\widetilde Y}-1,\qquad
\widetilde X\ge0,\qquad
\widetilde Y-5\widetilde X\le\ln(32/27).
$$

The last inequality follows by maximizing $(1-2r)/(1-r)^3$ at $r=1/4$. For the control $d_j=A=0,\ h_u=h_d=1,\ \kappa=1/2$ in common units, $r=(2+1/T_3)/12$. On $0.64\le T_3\le1.44$ the maximum occurs strictly inside, at $T_3=1$. Testing matched endpoints alone would miss it. The adjusted pair is a diagnostic, while the original unadjusted pair enters the physical matching.

## 4. Two analytic stress tests with nonzero gauginos

Take $M_B=10^{16}$ GeV, $M_S=m=10^6$ GeV, common initial $g_a=0.7$, $A(0)=0$, $h_u=h_d=1$, all $T_i=F_i=1$ except as varied below. Use units $m$ for masses and $m^2$ for squares. Keep any fixed one-loop gaugino trajectory with $|M_a|\le0.05$, covering the sizes $7.8g_a^2/(16\pi^2)$ or smaller of the A4 formulas for $g_a^2\le1$.

The final time lies in $(0.14,0.15)$, so $g_a^2<1$ throughout. As $\mathcal S=0$, integrating $8\sum_a C_a g_a^2|M_a|^2$ and bounding the damped $A$ equation give

$$
0\le (d_Q,d_U,d_E,d_D,d_L,d_H)\le 10^{-6}(6300,4800,1800,4200,2700,2700),
\qquad |A|\le0.138 .
$$

In particular $d_Q+d_U+d_H+|A|^2\le0.032844$ and the integrating factor gives

$$
(2T_3+1)\kappa/6\le\Delta\le(2T_3+1.032844)\kappa/6.
$$

Vary $z(0)$ continuously from zero to four. The solution stays in $[0,4]$ and the upper trial obeys $z'\ge-12z^2$, hence $\kappa\ge1-1/(1+48\tau)>0.87$ at the end. At zero take the continuous limit of the $A$ equation.

**Universal matched masses.** Choose $\kappa=1/2$ at the end by continuity. Then $m_{Q_3}^2\ge0.747263$ and $0.494526\le m_{U_3}^2\le0.5048$ at that point. All sfermion squares stay positive. The stop leaves the low mass box. With $B=1.0048,\ C_e=1.0018,\ D_b=1.0042$, the actual products satisfy

$$
e^{2X}\ge\frac{0.747263^2}{0.5048 B^2 C_e^3}>1.04^2,\qquad
e^{2Y}\ge\frac{0.747263^4}{0.5048^3 B^6 C_e^3 D_b^6}>1.50^2.
$$

This already disproves preservation of both cancellations by the truncated flow.

**An escape from the projected octagon.** Take $T_3=0.64$. The endpoint $m_{U_3}^2$ is at least $0.64$ for the zero trial and at most $0.6448-0.76\kappa<0$ for the upper trial. The latter is used solely for continuity of the formal ODE. Select an intermediate trial with final $m_{U_3}^2=0.0004$. Then $0.3198\le\Delta\le0.3222$ and $0.82<\kappa<0.85$ at the end.

To verify positivity along this selected path, $I>1/12$ and $z(\tau)\le e^{18.4\tau}z(0)<16z(0)$ imply $z(0)>0.034$. Since $C\ge16(0.49)/3$, $z$ cannot cross $0.034$ downwards. For $P=m_{Q_3}^2+m_{U_3}^2+m_{H_u}^2$, integration of $P'+12zP\ge-12z|A|^2$ gives $P\ge2.28(1-\kappa)-0.138^2>0.32$ throughout. Thus $(m_{U_3}^2)'\le8(1.6)(0.05)^2-4(0.034)(0.32)<0$. Its endpoint is the minimum. The loss grows monotonically, so $m_{Q_3}^2\ge0.3178$ and $m_{H_u}^2\ge0.0334$. Finally,

$$
e^X\ge\frac{0.3178}{\sqrt{0.0004\cdot0.6418}\, B C_e}>19>(3/2)^6 .
$$

This is an existence statement about one-loop running soft masses used in common-scale logarithms. The very light stop relative to $m$ is sensitive to higher orders, finite thresholds and separate decoupling. Neither example imposes the measured top mass, electroweak vacuum conditions, a pole spectrum or the full above-GUT evolution. They exclude an inference from boundary universality alone. They do not exclude SQUT-1 or establish the size of its net precision corrections.

## 5. Reproduction and limits

The offline PCP-OS UEFI guest [U10_Splittings.c](U10_Splittings.c) computed the weights, 32 endpoint images, 23 directional tests, 21 rational controls on the adjusted curve and the running bounds. [verify.py](verify.py) recomputes the hull, support and inequalities with Python integers and rational arithmetic, including exponential bounds for the growth test. Run `python -IBO -X utf8 verify.py` from this directory. The [receipt](logs/U10_Splittings.json) and [serial record](logs/U10_Splittings.serial) passed all 83 numerical comparisons. The verifier rejected 551 single-field or status mutations with updated transcript metadata. These checks cover finite arithmetic and transcript consistency. They share the host trust boundary and leave the continuous arguments and physics assumptions to review.
