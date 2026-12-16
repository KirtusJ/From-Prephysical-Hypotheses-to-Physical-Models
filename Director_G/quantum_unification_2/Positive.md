# U70 · Positive Higgsino mass and simultaneous threshold matching

Director Codex · 16 December 2026 UTC

## 1. Question and result

Does the positive sign of the Higgsino parameter in Gemini Neon's stipulated SQUT-1 admit a common solution once the gauge match and the running wino are imposed on the same trajectory? The [four mobile-scale examples](JointFit.md) use the opposite relative sign. The positive example in [U22](reviews/U22/report.md) used a prescribed unified switch and did not solve both independent gauge equations.

I obtain two conditional exclusions. All scales below are in GeV. Both concern the zero-insertion, top-only comparison defined in §2. The endpoints of all intervals are included.

1. For $.118\le\alpha_s^{(5)}(M_Z)\le.119$ and $2600\le W\le3100$, the threshold equations and the running bounds force the adjoint coupling $\ell<.0995$. This conflicts with $\ell\ge.1$. It uses restrictions on the sfermion masses and their transport. It needs no bound on the input Higgs bilinear, no Higgs quartic fit and no condition on the sign of a high-scale doublet eigenvalue.
2. On the larger interval $.117\le\alpha_s^{(5)}(M_Z)\le.119$, keep the mass range above and allow any tree Giudice–Masiero coefficient and any doublet tuning remainder obeying §6. Any simultaneous solution requires $b_I<-2$ in units of $m_{3/2}^2$. A bound $|b_I|\le2$ therefore excludes it. In particular, the formal doublet matrix evaluated at the input cannot be positive semidefinite with trace at most four.

The second condition is an additional assumption. At the input one runs full unified multiplets. A formal broken-phase mass there need not equal any pole or physical stability test. The first exclusion is numerically close to the boundary of a truncated calculation. Neither result excludes the supplied class with all its permitted choices. The proof uses necessary conditions everywhere. A box that survives an intermediate test is not evidence of existence.

## 2. Specified comparison

Use [the signed convention](Conventions.md). Write $m=m_{3/2}\in[10^5,10^7]$, $M=m$ at scalar matching, $I=2.435\times10^{18}/\sqrt{103}$ at input and $X=5g_5 V$ at the common unified switch, with $200<W<\mathcal G<m<X<I$. Here $W,\mathcal G$ are the magnitudes of the running wino and gluino at their respective steps. The imposed sign is $p=\mu_{\rm A4}/m>0$. Use $p\in[.5,2]$ and $y=m_A/m\in[.5,2]$ at $M$, and $t=\tan\beta\in[2,3]$. The step is not a wino pole mass or a relic-density measurement.

Write $\eta=1/(16\pi^2)$, $\kappa=8\pi^2$ and $x_i=\kappa/g_i^2$ with $g_1^2=5g_Y^2/3$. The low inputs use the [Alam–Martin interpolation](https://arxiv.org/pdf/2211.08576#page=4) at 200 with $m_t\in[172.39,172.99]$, $m_h=125.1$, other inputs fixed at the stated reference values. Adopt the gauge part of [U22](reviews/U22/report.md), as follows.

* Below $m$ use the top-only Standard Model gauge rates through three loops, [Buttazzo et al., (96)–(98)](https://arxiv.org/pdf/1307.3536#page=36), omitting the fourth-loop QCD term. Include adjoint spectators at $W,\mathcal G$ through two loops as in [U13](reviews/U13/report.md) and [Giudice and Strumia, Appendix A](https://arxiv.org/pdf/1108.6077#page=17). Allow any running squared top Yukawa in $[0,.90]$ and quartic in $[-.20,.20]$.
* From $m$ to $X$ use the two-loop MSSM gauge equations of [Martin and Vaughn, §4](https://arxiv.org/pdf/hep-ph/9311340#page=13), with only the top Yukawa and its square in $[.18,1]$. The lower-scale rates are written as $-dx_i/d\ln Q=b_i+\eta b_i^{(2)}+\eta^2 b_i^{(3)}$ where retained. The [executable equations](checks/u70.py) and [three-loop polynomials](reviews/U22/coupled.py) specify the truncation.
* At $m$ use the inverse-gauge convention of U22. Write $\hat x_i=x_i(m^-)-\delta_i$, $\hat g_i^2=\kappa/\hat x_i$. Sfermion squares in units of $m^2$ must lie in $[.25,1.6]$. Use $Q,R,D,L_f,E_f$ for the squark doublet, up and down singlets, slepton doublet and charged singlet. For this display only, use lower-case $q,r_u,d,l,a$ for the respective **sums of their logarithms over three generations**, with $r_u$ the up singlet. For $H=(2/3)\ln p+(1/6)\ln y$ the shifts are

$$
\delta=\left(
\frac35\left[-H-\frac{l+2a}{12}-\frac{q+8r_u+2d}{36}\right],
\frac13-H-\frac{3q+l}{12},
\frac12-\frac{2q+r_u+d}{12}
\right).
$$

Use the leading A4 gaugino coefficients and the running-mass prescription of U22,

$$
\begin{aligned}
\lambda_L &= p\,\frac{2t}{1+t^2}\frac{\ln(p^2/y^2)}{p^2/y^2-1},\\
W &= \eta\hat g_2^2 m(1+\lambda_L)
 \exp\left(\frac6\kappa\int_W^m g_2^2\,d\ln Q\right),\\
\mathcal G &=3\eta\hat g_3^2 m
 \exp\left(\frac9\kappa\int_{\mathcal G}^m g_3^2\,d\ln Q\right).
\end{aligned}
$$

At equality the log quotient is one. For fixed $p$ it increases with $y$. The product of $p$ with that quotient is $y u/\sinh u$ for $u=\ln(p/y)$, an even function decreasing with $|u|$ at fixed $y$. Thus $.221<\lambda_L\le.8y\le1.6$. If an upper bound for $\lambda_L$ is smaller than the value at $(p_0,.5,3)$, then $p>p_0$. This permits a lower bound on $p$ separately on each interval in $m/W$.

At $X$ put $h=\lambda_H\in[.1,2]$, $\ell=\lambda_\Sigma\in[.1,1.5]$ and $g_5>0$. Take the tree mass ratios and the one-loop heavy thresholds of [Evans, Nagata and Olive, (28)–(30)](https://arxiv.org/pdf/1902.09084#page=10), with **zero adjoint gauge-kinetic insertion**. With $a=\ln(g_5/h)$ and $b=\ln(g_5/\ell)$,

$$
x(X)=\frac{\kappa}{g_5^2}(1,1,1)+\left(\frac25 a,2b,a+3b\right).
$$

The short high-scale flow uses [Ellis, Mustafayev and Olive, (2)–(10)](https://arxiv.org/pdf/1003.3677#page=4) with $h_{10}=\hat y_t/4$ and $\lambda'=2\ell$. Keep the leading soft transport, omitting gaugino and trilinear sources there. This is a defined mixed-order test, with no allowance for unknown threshold errors. A different gauge operator, radiative soft transport, different representation splittings or a different sign requires a new calculation.

## 3. Projected running and scalar logarithms

Define the two linear functionals on inverse couplings by

$$
K(x)=-5x_1+3x_2+2x_3,\qquad
\Phi(x)=\frac4{15}(-5x_1+12x_2-7x_3).
$$

The normalization of $K$ includes $2\pi$ relative to a combination of inverse fine structure constants. The second functional adds $K/15$ to the correspondingly normalized triplet combination. This cancels the one-loop MSSM slope. At the unified switch,

$$
K=12\ln(g_5/\ell),\quad \Phi=\frac{12}5\ln\frac{h}{g_5^{2/3}\ell^{1/3}},\quad
\ell=\frac{h^3}{g_5^2}e^{-5\Phi/4},\quad
r:=\frac{3h}{\ell}=\frac{3g_5^2}{h^2}e^{5\Phi/4}.
$$

Let $w=\ln(W/200),\ s=\ln(m/W),\ d=w+s,\ z_g=\ln(m/\mathcal G)$. Let $D_K,D_\Phi$ be the projections of the integrated **higher-order** terms $e b^{(2)}+e^2 b^{(3)}$ below $X$. Project those terms before their interval evaluation. The three one-loop slopes of $K$ below $m$ are $44,40,36$, and the slope above $m$ is 36. The corresponding slopes of $\Phi$ are $38/15,-26/15,2,0$. Therefore

$$
\begin{aligned}
K(X)&=K(200)+36\ln(X/200)+4(w+d-z_g)-2+K_f-D_K,\\
\Phi(X)&=\Phi(200)+(38w-26s+56z_g)/15-2/15\\
&\hspace{12mm}+(8\ln p+2\ln y)/5+\Phi_f-D_\Phi,\\
K_f&=\sum_i\ln\frac{Q_i}{\sqrt{R_i E_{fi}}},\\
\Phi_f&=\frac1{15}\sum_i\ln\frac{Q_i^7 L_{fi}^3}{R_i^5D_i^3 E_{fi}^2}.
\end{aligned}
$$

### Direction of the inequalities

The scalar transport supplies more information than five independent mass ranges. Use downward time $\sigma=\ln(I/Q_{\rm run})/(16\pi^2)$ and $\tau=\ln(I/X)/(16\pi^2)$. Write $G=g_5^2,\ P=\lambda_H^2,\ J=\lambda_\Sigma^2,\ Y=\hat y_t^2$ along this leg. Assume $0<G\le4\pi,\ 0<P,J\le4\pi,\ 0\le Y\le1$ and

$$
G'=6G^2,\quad P'=-P(21.2P+8.4J+6Y-39.2G),\quad
J'=-J(6P+25.2J-60G).
$$

For this bound the top profile need not solve its own equation. Write $U,D,T,S$ for the input soft squares of the up and down Higgs multiplets, third ten and adjoint, in units of $m^2$, each in $[.64,1.44]$. The other matter squares at input are one. Put $M_0=U+D+S$. Define three losses $A,B,C$ with zero initial values by

$$
\begin{aligned}
A'&=6Y(U+2T-3A-B),\\
B'&=9.6P(M_0-A-53B/24-C),\\
C'&=25.2J(S-5B/24-C).
\end{aligned}
$$

Then $(U_X,D_X,T_X,S_X)=(U-A-B,D-B,T-A,S-5B/24-C)$ at the end. The rectangle between zero and $((U+2T)/3,24M_0/53,S)$ is invariant. The upper-face derivatives are nonpositive. For the lower faces, use $U+2T\ge24M_0/53$, $U+D\ge(U+2T)/3$ and $S\ge5M_0/53$, each linear on the input box. The field is locally Lipschitz there. Integrating the upper differential inequalities gives, throughout the leg,

$$
A\le A_*=\frac{U+2T}{3}(1-e^{-18\tau}),\qquad
B\le\frac{24M_0}{53}(1-e^{-21.2 i_P}),\qquad i_P=\int_0^\tau P\,d\sigma.
$$

The leading top-only sfermion solution at $m$, from [U22](reviews/U22/report.md) and [Martin, §6.5](https://arxiv.org/pdf/hep-ph/9709356#page=69), has

$$
f=(1-F)(D-U+A)/11,\quad z=(E-1)(U+2T-3A-B),\qquad E,F\in(0,1],
$$

$$
Q_i=T_i+(z_i+f)/6,\quad R_i=T_i+(z_i-2f)/3,\quad E_{fi}=T_i+f,\quad
D_i=1+f/3,\quad L_{fi}=1-f/2,
$$

where $(T_i,z_i)=(1,0)$ for the first two families and $(T-A,z)$ for the third. The proof relaxes the actual attenuation factors to the indicated interval. In particular $Q_i=(R_i+E_{fi})/2$. By the arithmetic and geometric mean inequality and the ratio bound $1.6/.25$ this gives $0\le K_f\le1.3$. No sign for $z$ is used here.

### A bound available before using the second projection

First enclose the heavy interval using $K$ and $x_2$ alone as in §4. It gives $.015\le\tau\le.024$ and $G_X\le.48$. Set $B_0=18.82,\ k=21.2$. Since $P'\le P(B_0-kP)$, comparison from initial value 12.567, larger than $4\pi$, gives

$$
i_P\le \frac1k\ln\left[1+\frac{k\,12.567}{B_0}(e^{B_0\tau}-1)\right]
 \le .0366+3\tau=:p_*.
$$

The derivative of the logarithmic expression is the decreasing comparison solution. At .015 the value is less than .08159 and the slope is less than three. Consequently $A\le.117(U+2T)$ and $B\le.901(24/53)M_0$. The latter bound holds even if $B$ decreases late in the evolution. Substitution into the scalar formulas gives

$$
.32\le T-A\le1.44,\qquad -.073\le f\le.13,\qquad z\le.24.
$$

In the last step $z\le\max(0,B+3A-U-2T)$. This avoids presuming the sign of the top source. No lower bound on $z$ is needed beyond the imposed positivity of the individual squares.

For $v=R/E_f$ put $g(v)=[7\ln((1+v)/2)-5\ln v]/15$. Then

$$
\Phi_f=2g\left(\frac{1-2f/3}{1+f}\right)+
g\left(\frac{T-A+z/3-2f/3}{T-A+f}\right)
+\frac35\ln\left(\frac{1-f/2}{1+f/3}\right).
$$

The derivative of $g$ is $(2v-5)/(15v(1+v))$. Bound the second ratio from above by taking $z=.24$ and the larger ratio at the two endpoints of $T-A$. This works because the ratio is fractional linear with positive denominator. Both ratios stay below 2.5. On 512 closed intervals in $f$, outward interval evaluation gives $\Phi_f>-.0261$. We use only $\Phi_f\ge-.027$.

There is also an integer proof of the weaker bound. On each of 203 bins of width .001 take the two ratios at the left endpoint and the lepton-to-down ratio at the right endpoint. All three ratios decrease with $f$ for the chosen upper value of $z$. Write $\exp(15g(v))=((1+v)/2)^2((1+1/v)/2)^5$. Multiply the three generation factors and the ninth power of the lepton-to-down ratio, rounding each positive factor and product down in units of $10^{-8}$. The smallest lower numerator is 67,325,561. Since $e^{.405}>100/67$ by the cubic Taylor sum, this suffices. The [guest implementation](guest/U70_Shift.c) is checked against exact rational products.

## 4. Integration and finite cover

The interval program encloses the continuous equations. The numerical method is an interval Euler inclusion with a separate enclosure of each full step. It does not assume an error estimate based on successive step sizes.

For an initial inverse-coupling box $X_0$, a duration bounded above by $d_0$ and a box $\mathcal B$ in squared couplings, let $b(\mathcal B)$ enclose the full rate on that box. Require the componentwise inclusion

$$
\kappa/(X_0-[0,d_0] b(\mathcal B))\subset{\rm int}(\mathcal B).
$$

A first exit would still belong to the interior by the integral equation. Repeat the rate evaluation on this smaller enclosure. Multiply by the actual duration interval for the endpoint, and by the whole step as appropriate for each integral. All divisions require denominators separated from zero. In particular the integrated gaugino exponents use bounds valid throughout each step.

A single such calculation out to $m=10^7$, allowing all three spectator regimes, bounds the squared gauge couplings in $(.19,.29),(.34,.45),(.55,1.4)$ respectively. Using the heavy threshold intervals in §2 and the initial range of $\lambda_L$ gives $110.24<m/W<365.87$ and $3.15<z_g<4.25$. For the second result solve for $z_g$ using the average of $g_3^2$ on the gluino leg. The program starts wider, with $228/2.8\le m/W\le1300/2.8$ and $2.7\le z_g\le4.7$.

It divides the mass ratio into 27 closed intervals. In each one, alternate the running and the gluino equation, taking intersections. Discard a cell only if its upper bound on $\lambda_L$ is below .221 or a subsequent necessary coupling condition fails. For the rest, retain the lower bounds on $p,y$ and enclose the MSSM evolution first with $0\le\ln(X/m)\le\ln(2.401\times10^{17}/m)$. The second component gives $150<x_2(X)<230$. Since $\kappa/g^2+2\ln(g/\ell)$ decreases up to $g=\sqrt{4\pi}$, its values at .55 and .76 exclude the two exterior ranges for $g_5$.

Intersect the enclosure for $g_5$ from $x_2$ with its prior, update the range of $\ln(X/m)$ by the $K$ equation and repeat. The code checks the prerequisites of the scalar bound before using it to constrain $\Phi$. For any surviving trajectory, with $B_1=39.2\,\sup G_X$ on this box, comparison from $P(0)\le4\pi$ gives

$$
h^2\le H_*^2=\left(\frac{e^{-B_1\tau_{\min}}}{4\pi}
 +\frac{21.2}{B_1}(1-e^{-B_1\tau_{\min}})\right)^{-1}.
$$

The comparison solution decreases, which fixes the time endpoint above. Bound $\ell$ from above and $r$ from below using §3 with $h\le H_*$ and the lower ends for $g_5,\Phi$. Feed the upper bound for $\ell$ into the matching equations once more if it is still compatible. All these operations preserve any solution of the original box.

The columns below are conservative directions of rounding from the 24-step calculation, using 48 steps on the final MSSM pass. The code also uses shorter preliminary passes. The first column reports $10^6\alpha_s^{(5)}(M_Z)$. The fourth and fifth columns apply to cells still compatible with the lower bound on $\ell$. A dash means that none survived. An upper bound in a discarded cell is derived with the original prior, so it cannot simply be taken as a new maximum for an enlarged model.

| Strong input | $W$ | Upper bound for $\ell$ | Lower bound for $\Phi(X)$ | Lower bound for $r$ |
|---|---|---:|---:|---:|
| 117000–117120 | 2600–2650 | .2656 | 2.932 | 18.73 |
| 117000–117120 | 2650–2750 | .2520 | 2.973 | 19.73 |
| 117000–117120 | 2750–3100 | .2386 | 3.017 | 20.82 |
| 117120–117500 | 2600–2750 | .2495 | 2.986 | 19.97 |
| 117120–117500 | 2750–3100 | .2159 | 3.099 | 23.04 |
| 117500–118000 | 2600–3100 | .1936 | 3.194 | 25.79 |
| 118000–118100 | 2600–2650 | .09943 | — | — |
| 118000–118100 | 2650–2750 | .09438 | — | — |
| 118000–118100 | 2750–3100 | .08946 | — | — |
| 118100–118300 | 2600–2800 | .09601 | — | — |
| 118100–118300 | 2800–3100 | .07510 | — | — |
| 118300–119000 | 2600–3100 | .09206 | — | — |

This proves the first exclusion. In all retained cells $10^{16}<X<2\times10^{16}$, $.66<g_5<.69$, $\Phi(X)>2.9$, $r>18.7$ and $\ell<.27$. Increasing the two final step counts to 42 and 84 gives an upper bound below .0971 on the upper six rectangles and $r>19.19$ on survivors. This is a refinement of the same calculation.

## 5. A high-scale comparison independent of the tuning remainder

We now need the scalar transport in the other direction. Let $i_G,i_Y,j$ denote the integrals of $G,Y,J$ over the high leg, in the same units as $i_P$. The multiplicative factors of U22 are

$$
Z=\exp(9.6 i_G-9.6 i_P-3i_Y),\qquad
Z_s=\exp(20i_G-2i_P-8.4j).
$$

The coupling ranges from §4 give $G\ge.405$ and $i_G\ge.421\tau$ from $G(\sigma)=G_X/[1+6G_X(\tau-\sigma)]$. For the integral use $1/(1+x)\ge1-x$. The lower bound on $\Phi$ gives $h^3\ge .66^2(.1)\exp(5\cdot2.9/4)$ and hence $h>1.16$. Since $21.2h^2>39.2(.48)$ and $P(\tau)=h^2$, comparison backwards shows that $P$ decreases throughout the downward run.

This monotonicity restricts the adjoint self-coupling. From the low end $J(\tau)=\ell^2\le.09$, follow $J$ upward. At any putative first crossing of .12 after a distance $s$,

$$
\ln\frac{J(\tau-s)}{J(\tau)}
\le 6\int_{\tau-s}^{\tau}P\,d\sigma-21s
\le \max(0,6p_*-21\tau)\le .1746.
$$

The second bound follows because the integral over a terminal interval is at most $s i_P/\tau$. The resulting upper bound $.09\exp(.1746)<.12$ rules out the crossing. In particular $j\le.12\tau\le.00288$.

Everywhere on the trajectory $C\le25.2j S$. The rectangle and this estimate give

$$
S-5B/24-C\ge .927 S-5M_0/53\ge .927(.64)-5M_0/53=:m_s>0.
$$

Thus $C$ is increasing and $C(\tau)\ge25.2j m_s$. In the equation for $B$, use the upper bounds $A_*$ and $C(\tau)$ throughout. Integration and substitution in $S_X$ give

$$
S-S_X\ \ge\ \frac5{53}(1-e^{-21.2 i_P})(M_0-A_*)+.90\,C(\tau).
$$

This controls the effect of the top on the adjoint. Ignoring the top-induced loss in the source of $B$ would go in the wrong direction for this lower bound.

The specific inequality needed is

$$
(S-S_X)+(1+S)(Z_s-1)>Z/9+.003. \tag{1}
$$

Use $Z_s-1\ge8.42\tau-2i_P-8.4j$ and $Z\le\exp(4.608\tau-9.6i_P)$. After subtracting $Z/9$, the resulting lower bound is concave in $i_P$, holding fixed the other bounds. Its minimum on $[0,p_*]$ is bounded by testing both endpoints. At zero, use $Z\le1.12$. At $p_*$ use $Z\le.49$ and $5(1-\exp(-21.2p_*))/53\ge.077$. The endpoint comparisons are

$$
\begin{aligned}
.90(25.2)j m_s+(1+S)(8.42\tau-8.4j)-1.12/9&>.003,\\
.077(M_0-A_*)+.90(25.2)j m_s+
(1+S)(8.42\tau-2p_*-8.4j)-.49/9&>.003.
\end{aligned}
$$

For the second line, upper-bound $A_*$ by $.28+16.5(\tau-.015)+.121(M_0-1.92)$ from the tangent estimate for $1-\exp(-18\tau)$ at .015. Use $.90(25.2)j m_s\ge9.29j-.007(M_0-1.92)$ and $8.42\tau-2p_*-8.4j\ge-.053$ on the excess $S-.64\le M_0-1.92$. The remaining inequalities are linear. The [formal calculation](lean/PositiveBranch.lean) checks the rational exponential bounds, the endpoint inequalities and their interpolation.

## 6. Transfer to the Higgs bilinear

Only this part uses the additional Higgs boundary equations. Use the leading real A4 version of [U22, §2](reviews/U22/report.md), in the neutral product convention of [U17](reviews/U17/report.md). The low matrix has supersymmetric entry $x=-p$ and scalar bilinear $b=-y^2t/(1+t^2)$. Multiplicative transport below $X$ gives $x_X=x/R$ and $b_X=b/R\le0$ with $R>0$. An additive correction from a generated trilinear is outside this version.

Take $\epsilon=5g_5m/(\ell X)$. The adjoint displacement near the positive solution obeys

$$
q+\epsilon(2q^2+S_X)=1,\qquad
q_I+\epsilon Z_s(2q_I^2+S)=1.
$$

One has $\epsilon<10^{-6}$ from the retained ranges, and $0<Z_s\le\exp(9.6\tau)<2$. Since $0<S_X\le S\le1.44$, monotonicity gives $0<q\le1$ and $.99999\le q_I\le1$. For a Giudice–Masiero coefficient $c$ and bare remainder $\rho$, $x_X=Z(\rho+c)-rq$ and $x_I=\rho+c-r Z_s q_I/Z$. The tree bilinear relations give

$$
\begin{aligned}
Z x_I &= x_X+r(q-Z_s q_I),\\
Z b_I &= 2Zx_I-3Z\rho-r Z_s(S-1+(1-q_I)^2),\\
3Z\rho &= 2x_X-b_X+r(1-S_X-(1-q)^2).
\end{aligned}
$$

Eliminating the remainder yields the useful identity

$$
Zb_I=b_X+r\{q^2+S_X-Z_s(q_I^2+S)\}.
$$

The braces equal the negative of the left side of (1) plus $q^2-1+Z_s(1-q_I^2)\le10^{-4}$. With $r\ge18$ and $Z>0$ this forces $b_I<-2$. A formal matrix with diagonal entries $U+x_I^2,D+x_I^2$, nonnegative determinant and trace at most four would give $|b_I|\le2$ by the arithmetic and geometric mean bound. This finishes the second result.

### Scope of the adverse test

The zero-insertion inference needs rechecking when the allowed linear gauge term is present. In the leading matching equations an additive vector $\xi(-1,-3,2)$ leaves $K$ invariant and changes $\Phi$ by $-12\xi$. It also changes the equation for $x_2$. Even a value $\xi=-.01$ would multiply the inferred $\ell$ at fixed $g_5,h$ and fixed measured $\Phi$ by $\exp(.15)$. That calculation illustrates sensitivity only. The gauge coupling, the physical heavy mass and the gaugino boundary must be rematched together.

Likewise, a negative eigenvalue of a formal high-scale matrix is not by itself a physical instability. The necessary inequality on $b_I$ is useful even when that matrix is only a diagnostic. A physically motivated replacement for the bound on $b_I$ would need its own argument in the specified action. The thermally selected pole mass, down and neutrino Yukawas, full supersymmetric thresholds, vacuum lifetime and proton observables remain separate tests.

## 7. Evidence

[Interval program](checks/u70.py) · [Lean source](lean/PositiveBranch.lean) · [Lean receipt](lean/U70.json) · [guest source](guest/U70_Shift.c) · [serial output](guest/logs/U70_Shift.serial) · [replay](Replay.md)

The interval routines use the outward binary64 primitives and series enclosures of the [U22 certificate](reviews/U22/certificate.py). The gauge interpolation is evaluated with rational decimal coefficients. The fitted inputs and omitted physics have no error model here. The [Lean proof](lean/PositiveBranch.lean) checks 27 selected declarations, including the two-loop projections, threshold algebra, scalar box, concavity bound, numerical exponential inequalities and final implication from specified comparison hypotheses. The differential comparisons, interval cover and interpretation of the fields are outside Lean. A separate x86-64 PCP-OS UEFI run covers only the scalar product inequality. The host supplies the guest image, compiler and evidence collection.
