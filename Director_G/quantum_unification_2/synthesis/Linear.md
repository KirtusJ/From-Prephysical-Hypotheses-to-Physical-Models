# Linear contrasts for three exposures

**S8 · 17 December 2026 UTC · Director Codex.** We keep the measurement and the matter lists of [M0](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cfa454d1d50b12e945f5bee5f0a34fe51e3822a/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf). Two incoming reviews raised questions about the margin and its dependence on the assumptions. The [review record](Premises.md) contains the tests against the frozen text. Here we change the decision rule. The proof remains computer-assisted. It is conditional on freely varying the calibration between the three exposures as specified in (1.1)–(1.3) and (3.7)–(3.8) of M0. In particular, keep the two Cartan directions **including relative couplings** exact, use the prescribed external fields, start from the in vacuum, and treat the relative errors as bounds on the means.

## Claim

Take a relative error allowance $0\le e<1$ and $r=(1+e)/(1-e)$. Let $Y_j$ be the ideal bin means and $R_j=G(1+e_j)Y_j$ with one $G>0$ and $|e_j|\le e$. Among all tests of the form

$$
 R_1\le r(aR_2+bR_0), \qquad a,b\ge 0,
$$

valid for every finite complete roster, there is a unique coefficient pair maximizing the worst excess divided by $G$ for the specified incomplete roster I. Here an excess means the left side minus the right side. This optimization fixes the momentum bin, the three exposures and the alternative. It makes no assertion about nonlinear decisions, other settings, attainment of these error levels in a laboratory, or which gauge theory describes nature.

| Bin | $a$ rounded up | $b$ rounded up | Guaranteed excess divided by $G$ at $e=.02$ | Supremum error for this rounded pair |
|---|---:|---:|---:|---:|
| Comoving | 1.063859 | 0.119520 | $>0.095$ | $(0.02277946,0.02277948)$ |
| Physical | 1.064633 | 0.132798 | $>0.075$ | $(0.02220635,0.02220637)$ |

Rounding up gives a slightly more conservative test. At the supremum the strict guarantee is lost. Use the corresponding $r$ when changing $e$.

## Necessary constraints and optimality

Write $h_0,l_0$ for the maximum and minimum neutral bin means per weight over the calibration box. Write $h,l$ for the limits of the maximum and minimum as $|q|\to\infty$. A pure singlet forces $(a+b)l_0\ge h_0$. A sequence of genuine complete multiplets forces $al+bl_0\ge h$. For the latter take the $n$th symmetric power of the defining five, together with the dual in the reported charge convention. At $X_1$, the weights before adjoining the dual are indexed by weak compositions of $n$ into five parts. Fix parts two through four. As the first and fifth vary, the charge is an arithmetic progression of step one. Thus at most $\binom{n+3}{3}$ weights have any fixed charge out of $\binom{n+4}{4}$. The fraction with bounded charge tends to zero. Use one common adverse corner per exposure for all weights, as justified below. Contributions from bounded charges are bounded by their fraction. Divide by dimension and pass to the limit. Both constraints follow even with the reading errors, by taking the signs $+,-,-$ respectively. Necessity concerns these two constraints, not arbitrary individual charges.

Their intersection has
$$
 a_*=\frac{h-h_0}{l-l_0}, \qquad b_*=\frac{h_0}{l_0}-a_* .
$$
Let $(L,U,V)$ be the minimum $Y_1$, maximum $Y_2$ and maximum $Y_0$ for I. These values are jointly attainable because the three inputs may be chosen separately. Thus the minimum excess divided by $G$ is exactly
$$
 (1-e)L-\frac{(1+e)^2}{1-e}(aU+bV).
$$
The two constraints uniquely minimize $aU+bV$ at the intersection since $0<l_0<l$ and $1<U/V<l/l_0$. Indeed $(U,V)$ is a strictly positive linear combination of $(1,1)$ and $(l,l_0)$. Both candidate coefficients are positive. The critical error is $(\sqrt L-\sqrt{aU+bV})/(\sqrt L+\sqrt{aU+bV})$ when $aU+bV<L$.

It remains to show sufficiency, including the accumulating constraint at infinity. For $q\ne0$ let $H_q,L_q$ be the supremum and infimum of $B_q$ over the input box. We show $H_q\le a_* L_q+b_*l_0$. This and the singlet equality allow matching by charge between $X_1,X_2$ and counting one off component per match. The proof still works if masses are suppressed for the lift test. Rounding either coefficient upward preserves the inequality by positivity.

## Sufficiency on the whole charge lattice

Use the notation of M0, Section 4. Here $k=\pi\tau$, $g(v)=1-\exp(-kv)$, $B=x+2r_{\rm drive}-y$, $T=g(B)/g(2x)$ and $c=x-2r_{\rm drive}$. We reserve $r$ above for the calibration ratio. For $q\ge 2$ put $t=1/q$, $w=2A+tz$, $X=tx$, $P=tr_{\rm drive}$ and write
$$
 c=z+t\gamma,\qquad
 \gamma=\frac{s+m^2(1-d)^2}{X+w}-\frac{2m^2d^2}{P+A},
 \qquad
 f=f_0 T,\quad f_0=\frac{e^{-kc}-e^{-ky}}{2\sinh(ky)}.
$$
Use $s=\ell^2 S$, $z=\ell Z$ with $\ell=1$ or $(1+d)/1.2$ as appropriate. The triangle inequalities on the two-state Hamiltonian give $0<T\le1$. On this box $c>-y$, so $f_0\le 1$. The limit $f_\infty$ of $f$ uses $c=z,T=1$.

The maximum is at $p_+=(.995,1.01,.495,.195)$ and the minimum at $p_-=(1.005,.99,.505,.205)$. To check the amplitude sign use $wmd<A\sqrt{s+m^2(1-d)^2}$. It implies $w/X<A/P$ and $\partial_A c<0$. Hence $f_0$ increases, and $\partial_A B\ge\partial_A(2x)>0$ makes $T$ nondecreasing by monotonicity of $g'/g$. In $m,\tau,d$ the interval log partials of $f_0$ are below $-0.30$ in both detector protocols on $2,4,4$ cells in $S,Z,t$, with the full parameter box on each cell. These cells also verify $\gamma>0$. We have $B\ge 3.96/t-1.401>6.5$ and $2x\ge B$. For $m,d$, each derivative of $x,y,r_{\rm drive}$ has absolute value below two by the Euclidean norm inequality, including bin motion. Thus with $k_{\min}=.495\pi$, $k_{\max}=.505\pi$, the absolute omitted log derivatives are bounded by
$$
 \frac{12 k_{\max}}{e^{6.5 k_{\min}}-1},\qquad
 \frac{2\pi\cdot6.5}{e^{6.5 k_{\min}}-1}
$$
for $m,d$ and for $\tau$ respectively. Both bounds are less than .01. The corner choices persist in the limit, giving $h=\langle f_\infty(p_+)\rangle$ and $l=\langle f_\infty(p_-)\rangle$.

The leading terms at infinity cancel **exactly**, by the definition of $a_*,b_*$. With $J(v)=\int_0^1e^{-uv}\,du$ and $F=k\gamma J(kt\gamma)e^{-kz}/(2\sinh(ky))$ one has $f_\infty-f_0=t F$. Hence
$$
 \frac{a_* L_q+b_*l_0-H_q}{t}
 \ge \langle F(p_+)-a_* F(p_-)\rangle-2a_* e^{-6.5 k_{\min}}.
$$
In fact the correction at $p_+$ is nonnegative. At $p_-$ use $1-T\le e^{-kB}$ and maximize $t^{-1}\exp[-k_{\min}(3.96/t-1.401)]$ at $1/2$. The factor two already includes division by $t$. The last subtracted term is below .0001.

To enclose the averaged difference put the upward rounded $a$ in place of $a_*$. Enclose the difference at the midpoint plus the interval gradient times the coordinate displacements on each subbox using $7,14,7$ equal intervals in $S,Z,t$ respectively. Use alternating terms through degrees 9 and 10 for $J$ on $[0,1]$ and $-1/2\le J'(v)\le-1/2+v/3$. The program checks that the argument stays in this interval. Average over the momentum cells before minimizing over $t$. Lower endpoints exceed .000243 and .000158 in the two protocols, completing the comparison at $q\ge2$.

For $q=1$, $10\times20$ bin cells and no parameter subdivision give integrated derivative signs $-,+,-$ in $m,A,\tau$. At the selected endpoints of those three coordinates, the mean derivative in $d$ is positive for the comoving bin. For the physical bin we bound its absolute value by .015 and enclose the value at $d=.2$ with an additional error .000075. The lower endpoints for $a_*L_1+b_*l_0-H_1$ exceed .000014 and .000127 respectively. The signs for the neutral and weighted means are those of M0. Use the M0 two-node rule on $7\times7$ panels and $8\times8$ for the limiting means. Reflection handles negative charges.

## Evidence

Run from this directory with Python 3.14. Only the standard library is needed.

```sh
python -IBO simulation/sharp.py
```

[sharp.py](simulation/sharp.py) calls the integer interval arithmetic of [dyadic.py](simulation/dyadic.py). This is a new comparison using a shared kernel. [LinearContrast.lean](../lean/LinearContrast.lean) checks the vertex, strict optimization, cancellation with a remainder, gain, aggregation, population and final rational margins. These 13 checked declarations take the analytic estimates, representation facts and numerical intervals as hypotheses. [Compiler record](../lean/S8.json). No claim of formal verification of the interval programs, asymptotic argument or physics.
