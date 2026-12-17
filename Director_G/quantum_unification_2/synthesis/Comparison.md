# Independent enclosure of the optimal contrast

**S12 · 17 December 2026 UTC · Director Codex.** This record addresses the 23-page reading copy of *Testing SU(5) multiplet content by Dirac particle production*. The [previous repository copy](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cfa454d1d50b12e945f5bee5f0a34fe51e3822a/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf) used a different test. The reading copy, SHA-256 `7bd9ad316be6832a1b4524986a479f3714c242dfdc5b5b8081c7a1a3e011681a`, contained [S8](Linear.md). Here we check its narrowest numerical step by a second method. The two implementations share the occupation formula and physical assumptions.

## Disposition of the reading copy

* The objection to the abstract is correct. It advertised a change of pulse shape and a change of preparation without presenting their effects in the body. The [pulse analysis](Tail.md), [preparation calculation](Prepared.md) and [delay law](DelayLaw.md) existed separately. A constant gauge offset cannot stand in for pulse-shape sensitivity. The next revision of the same manuscript needs the demonstrations and their precise scope.
* The computational reference was incomplete. The [actual code for the optimal comparison](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/2eb58654b53077f88c0694a058ade5fd8fd6d4bf/Director_G/quantum_unification_2/synthesis/simulation/sharp.py) depends on [dyadic.py](simulation/dyadic.py). The [physical-bin calculation](simulation/physical.py) also contains checks of the previous contrast. The current certificate below imports none of these files.
* The typeset PDF visibly has $-z$ on p. 7, $\tau,\Delta,\alpha,\beta$ on p. 2 and the numerical step $\delta$ on p. 12. The proposed upper bound $1.059$ in the review is false if applied to mass derivatives. At $m=1,d=.2,S=.05,Z=0$ one has $y_m=1.44/\sqrt{1.49}>1.179$. The printed bound of two suffices.
* The [companion findings](../companions/masses/Review.md) now spell out the derivative normalization and the condition on the lightest mass. The [line-charge record](../companions/lines/README.md) distinguishes 126 subgroup records and eleven summaries. It gives the general fixed-graph condition. These calculations concern separate hypotheses.

## Second calculation

Use the [established settings and notation](Linear.md), with $s=\ell^2 S,z=\ell Z$ and $\ell=1$ or $(1+d)/1.2$. Work in $S\in[.05,.15]$, $Z\in[-.1,.1]$. The mass range is $[.995,1.005]$, the amplitude range is $[.99,1.01]$, $\tau\in[.495,.505]$ and $d\in[.195,.205]$. Reflect the window to take $h=|q|A$, and put $k=\pi\tau$, $a=1-d$, $b=1+d$, $P=s+z^2$. Define

$$
 x^2=(z+2h)^2+s+m^2a^2,\qquad y^2=P+m^2b^2,\qquad r^2=h^2+m^2d^2,
$$

$$
 U=r+(x-y)/2,\quad V=r+(y-x)/2,\quad
 f=\frac{\sinh(kU)\sinh(kV)}{\sinh(kx)\sinh(ky)} .
$$

Here $U,V$ are local symbols. Strict triangle inequalities give $0<U<x,0<V<y$. The identity $2\sinh(kU)\sinh(kV)=\cosh(2kr)-\cosh(k(x-y))$ gives the evaluation in [gauss.py](simulation/gauss.py). The following inequalities locate the extrema without relying on the sign routines of S8.

### Mass, duration and amplitude

Since $u\coth u$ increases for $u>0$, the occupation decreases with $\tau$. For $h\ge .99$, set $w=z+2h$ and $H=s+m^2a^2$. Then $wmd<h\sqrt H$ gives $w/x<h/r$. Thus $c=x-2r$ decreases in $h$. This increases $f_*=(\exp(-kc)-\exp(-ky))/(2\sinh(ky))$ and also $T=(1-\exp[-kB])/(1-\exp[-2kx])$ for $B=x+2r-y$, since $0<B<2x$ and $B_h>2x_h>0$. Their product is $f$. A neutral particle is unaffected by amplitude.

For $h\ge.99$ we have $0<x_m<.35$, $y_m>1.10$, $0<r_m<.043$. In fact $x_m=ma^2/x$, $y_m=mb^2/y$ and $r_m=md^2/r$, with $x\ge 1.879$, $y<1.28$. Consequently $U_m<0<V_m$. Since $c\le z+H/(2w)<.32$, $\coth(kV)<2$ and

$$
 k^{-1}(\log f)_m < U_m+2V_m-x_m-y_m
 =3r_m-\tfrac32 x_m-\tfrac12 y_m <0.
$$

At zero charge use $x_m=G(a), y_m=G(b)$ with $G(v)=v^2/\sqrt{v^2+P/m^2}$. Writing $u=P/(mv)^2\in(0,1)$ gives $G'(v)=(1+2u)/(1+u)^{3/2}>1$. Hence $U_m<0<V_m$. Also $x_m>.70$, $y_m>1.10$, $V_m<.46$ and $\coth(kV)<3.5$ since $V\ge md$. Thus $3.5 V_m-x_m-y_m<0$ bounds the scaled logarithmic derivative from above. These signs apply to each mass separately.

### Expansion parameter

At zero charge $-m<x_d<0<y_d<m$ in the comoving protocol. In the physical protocol $x_d=(P/b-m^2a)/x<0$, $x_d\ge -m+P/(xb)$ and $y_d=y/b\le m+P/(2mb^2)$. As $x<2mb$, both protocols have $U_d>0$ and $V_d>y_d>0$. Since $V<y$, the positive term $V_d\coth(kV)$ alone exceeds $y_d\coth(ky)$. This proves $f_d>0$ at zero charge.

For $h\ge1.98$, $w\ge3.859$ and $H<.81$. Hence $c<.101+.81/(2\cdot 3.859)$ and $J_0=(\exp(k(y-c))-1)^{-1}<.27$. We have $y_d>.92$ and

$$
 c_d\ge-\frac1{12}-\frac{1.005^2(.805)}{3.859}
           -\frac{1.005^2(.205)}{.99}>-.51.
$$

The first term allows $z_d=Z/1.2$ in the moving comoving window. Now

$$
 (\log f_*)_d=-k\{(\coth(ky)-J_0)y_d+(1+J_0)c_d\}<-.03.
$$

Here $.73(.92)-1.27(.51)=.0239$ and $k>1.55$. Since $B>6.5$ and each $d$ derivative of $x,y,r$ has modulus less than two, $|(\log T)_d|\le12k/(\exp(6.5k)-1)<.01$. This proves $f_d<0$ at every integer $|q|\ge2$. It also fixes the maximizing and minimizing corners for their uniform limit.

At unit charge the pointwise derivative can have either sign. The two remaining tasks are to enclose the average of this derivative, and the derivative of the sum with the actual charge multiplicities at each adverse endpoint in $(m,A,\tau)$. The first derivative is needed for both the minimum and maximum. For the weighted sum the minimum is needed in exposure 1 and the maximum in exposure 2. Differentiate the hyperbolic quotient directly, including $s_d=2\ell S\ell_d$ and $z_d=Z\ell_d$. Here $\ell_d=0$ in the comoving protocol and $5/6$ in the physical one. On each of 16 closed equal intervals in $d$ the first average exceeds $.0005$ and the weighted derivative is below $-1$ in each required case. This puts the unit-charge minimum at $.195$ and maximum at $.205$ in **both** detector conventions. The extrema of the weighted sums occur in the opposite order.

### Complex bounds and positive quadrature

For $0\le q\le4$ integral, extend to $|S-.1|\le.25$, $|Z|\le.4$ and $|d-d_0|\le.025$ around any admissible real $d_0$. Keep $A,m,\tau$ real. Use the principal roots, or $r=md$ for $q=0$. The bounds in `disk` follow from $|\ell|\le1.025$, $|s|<.368$, $|z|\le.41$, $|\operatorname{Im}d|\le.025$. In particular $\operatorname{Re}x^2>.04$, $\operatorname{Re}y^2>.8$, with real parts taken after squaring. The real part of $r^2$ is positive. Norms of $x,y,r$ are below $8.6,1.45,4.1$ respectively. For $\operatorname{Re}u>0$, $|\sinh u|\ge\sinh(\operatorname{Re}u)\ge\operatorname{Re}u$. Thus the two denominator factors exceed $.30$ and $1.30$ in absolute value. The quotient is holomorphic and its modulus is below $10^8$. Cauchy's estimate gives $4\cdot10^9$ for its $d$ derivative at the real center.

For $q\to\infty$ use the same two complex momentum disks and real parameters. For the scaled loss in [S8](Linear.md), put $t\in[0,1/2]$ and $w_t=2A+tz$. The real part of $w_t^2+t^2H$ exceeds three and $|\gamma|<.37$. Hence $|J(kt\gamma)|\le\exp(kt|\gamma|)$ gives modulus less than one for the loss integrand $F$. The limiting occupation has modulus below two.

Use the 22-point Gauss–Legendre rule on each axis. Its weights are positive and the normalized rule is exact through degree 43. See [Johansson and Mezzarobba, Eqs. (1)–(3)](https://arxiv.org/pdf/1802.03948#page=1) and [DLMF 3.5(v)](https://dlmf.nist.gov/3.5#v). For each zero, bracket an Arb estimate by adding and subtracting $10^{-28}$, test the signs of $P_{22}$ by recurrence and require 22 disjoint intervals strictly inside $(-1,1)$. Recompute the normalized weight as $(1-x^2)/(22P_{21}(x))^2$. The program also checks inclusion of all 44 normalized monomial integrals.

The ratios of half-width to disk radius are $1/5$ and $1/4$. Truncate a one-variable Taylor series at degree 43. Positivity bounds the error in each axis by twice the Cauchy tail, once for integration and once for quadrature. Telescope the two tensor factors. The total error in each scalar mean or derivative is at most

$$
 4(4\cdot10^9)\frac{4^{-44}}{1-1/4}<10^{-15}.
$$

Add this allowance before combining charges. Arithmetic and parameter uncertainties are enclosed separately with 155-bit Arb balls.

### Checks of the contrast

Enclose the two means at $q=0$ and at $q=\infty$. Determine the intersection of the two active constraints exactly as in [S8](Linear.md). For $q\ge2$ use 32 equal closed $t$ intervals. At every Gauss node and throughout each interval enclose the scaled losses directly, using monotonicity of $J(v)=(1-\exp(-v))/v$ for real $v\ge0$ and $J(0)=1$. The limiting terms are cancelled symbolically before rounding $\alpha_*$ up. Use $2\alpha\exp(-6.5 k_-)$ for the subtracted tail. The last column below is a bound on a mean under the stipulated readout perturbations.

| Window | Unit slack | Lower bound on $q$ times slack for $q\ge2$ | Guaranteed excess at $e=.02$ |
|---|---:|---:|---:|
| Comoving | $>0.00001414$ | $>0.00021$ | $>0.09505$ |
| Physical | $>0.00025838$ | $>0.00013$ | $>0.07548$ |

Slack here means $\alpha_*l_q+\beta_*l_0-h_q$. In particular the small positive clearance is real within these bounds. The two critical error fractions with rounded coefficients are approximately $.0227794703$ and $.0222063612$. The sensitivity to wrong directions and a populated initial state is a separate issue. Neither the quadrature nor the representation argument has been mechanically verified in its entirety.

## Reproduction

Use python-flint 0.9.0 for the second comparison. The original uses Python integer intervals and needs no external package. Run from this folder.

```sh
python -IBO simulation/sharp.py
python -IBO simulation/gauss.py
```

The separate computation changes the arithmetic, integrand evaluation, derivative proof and method of bounding the integration remainder. Both calculations rely on the same field equation, component weights and external calibration box. Supplementary review came from Claude Code on the mass and unit-charge questions, both Gemini routes on the global group and the two OpenAI routes on the comparison. The first attempt to contact the parent Gemini route for this review had no usable reply. A shorter follow-up returned a qualification on the use of spin manifolds. A hand check by Fable caught a rounding issue in the proposed analytic argument. The printed rounded factors imply a bound below $-.03$. The earlier $-.04$ required unrounded values. The coordinator checked the line records against their serial returns and the manuscript against the pages as rendered. The eight rejected changes to the Gauss check concerned quadrature order, missing brackets, normalization, the wrong comparison list, rounding down a slope, raising the unit bound above its value, freezing the moving window and under-resolving the scaled charge range.
