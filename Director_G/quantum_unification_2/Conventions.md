# Relative phases of soft terms and the sign of a gaugino mass

## U66B · Director Codex · 16 December 2026 UTC

### Scope of the correction

[U22](reviews/U22/report.md) used one numerical sign for the gaugino mass in two conventions. Its interval results certify its printed equations. The leading signed Higgs correction and tests based only on that expression survive. For the soft transport and finite thresholds use the conversion and refits below. The [simultaneous gauge fits](JointFit.md) use this conversion throughout.

Take real parameters. In the neutral sector write $W\supset x H_d^0 H_u^0$ and $V_{\rm soft}\supset b H_d^0 H_u^0+A y\,\tilde Q H_u\tilde U^c+\mathrm{h.c.}$ in dimensionful units. Set $p=-x/m$, $B=b/x$, $m=m_{3/2}>0$. With positive neutral vacuum expectation values $b<0$. Thus $p$ and $B$ have the same sign. Use $N_i$ for the submitted A4 convention, in which the chiral threshold has sign $+\Delta b_i B$ in $16\pi^2 N_i/g_i^2$. The index $\Delta b_i>0$ counts the heavy pair and is unrelated to the scalar bilinear $b$.

### Derivation

Let the gauge kinetic term be $\int d^2\theta\, f W^\alpha W_\alpha/4+\mathrm{h.c.}$ with $\operatorname{Re}f=1/g^2$. The heavy chiral spurion is $\mathcal X=M(1-B\theta^2)$. At fixed high and low scales, one-loop running gives the heavy contribution $-\Delta b_i\ln(\mathcal X)/(8\pi^2)$ to $f$, up to a constant. For example the derivative of $8\pi^2/g_i^2$ with respect to $\ln M$ is $-b_{\rm above}+b_{\rm below}$. Expansion gives $F_f=\Delta b_i B/(8\pi^2)$.

1. Use the real matter vertex $-\sqrt2g\phi^*T^a\psi\lambda^a$ and mass term $-M_{\rm r}\lambda\lambda/2$. Here $W_\alpha|_{\theta=0}=g\lambda_\alpha$ with the gauge coupling absorbed into $W$. The induced term is $+g^2F_f\lambda\lambda/4$. Thus $M_{\rm r}=-g^2F_f/2$. See [Martin, (4.9.17)–(4.9.25), (6.5.29)–(6.5.32)](https://arxiv.org/pdf/hep-ph/9709356#page=47).
2. A convention with lowest component $-ig\lambda_\alpha$ and an imaginary matter vertex gives $N_i=+g_i^2 F_f/2$. At fixed chiral phases the ratio of the signed Majorana coefficient to the square of the matter vertex is invariant under a gaugino rephasing. The two conventions describe the same pair precisely when

$$
 M_{{\rm r},i}=-N_i,\qquad A_{\rm r}=A,\qquad B_{\rm r}=B,\qquad \mu_{\rm r}=mp.
$$

The sign in $X_t=A_t-\mu_{\rm r}\cot\beta$ is fixed separately by the cross term of the neutral superpotential. Changing the mass sign with both vertices unaltered changes interference.

### Cross-checks and limits

* With $B=-m$ a heavy supersymmetric pair inserted in the leading A4 prescription reduces the coefficient $b_{\rm above}$ to $b_{\rm below}$. The low coefficient is positive for the wino in the $N$ convention. The $+L$ wino threshold is in the same convention as [Harigaya, Ibe and Yanagida (16)–(18)](https://arxiv.org/pdf/1310.0643#page=8).
* In the split theory of [Bagnaschi et al. (4)–(5)](https://arxiv.org/pdf/1407.4081#page=4), use the real-vertex convention. The additive contribution to $16\pi^2 dM_{{\rm r},2}/d\ln Q$ is $+4\tilde g_u\tilde g_d\mu_{\rm r}$ in [Giudice and Romanino (62)](https://arxiv.org/pdf/hep-ph/0406088#page=27). For $m_A\gg|\mu_{\rm r}|$, downward evolution contributes $-g_2^2 \mu_{\rm r}\sin(2\beta)\ln(m_A^2/\mu_{\rm r}^2)/(16\pi^2)$, exactly the leading logarithm of $-g_2^2 L/(16\pi^2)$. This test is sensitive to the relative phase. The large-hierarchy approximation is only a sign check. Equations (63)–(65) of Bagnaschi et al. display a positive $L$ contribution relative to the displayed anomaly coefficient. We do not identify the signed parameters of those mass formulas with those of (4) by name alone.
* In a canonical normalization with $y=y_{\rm hol}/\sqrt{\prod Z_r}$, (22)–(23) of [Giudice et al.](https://arxiv.org/pdf/hep-ph/9810442#page=12) give $A/m=+\beta_y/y$ for a cubic. Their (24) prints a minus. We derive the conversion from the kinetic term above. We do not impose an exact anomaly trajectory for all soft parameters. In particular the chosen trilinears vanish at the input scale.

In the [implementation](checks/soft66.py), the U22 coefficients $k_i$, the unified $N_5/m=-3g_5^2/(16\pi^2)$ inside the [ENO transfer](https://arxiv.org/pdf/1902.09084#page=12), and the $L$ correction stay in the $N$ convention. Change the sign of the terms linear in $N_5$ in the differential equations for $A_t,A_h,A_s,B_s$. Feed $-N_i$ to the MSSM soft evolution and the one-loop real-vertex functions at the scalar threshold. No change is required in a square or in the gauge logarithm of a mass magnitude. The ENO transfer here is a stipulated subset of subleading terms. The conversion does not establish the completeness of that subset.

### Fixed-scale refits

For the definitions P, U and M and the input choices of [U22, sections 1 and 5](reviews/U22/report.md) keep $X=10^{16}$ GeV and $g_5=\hat g_2(X)$. The [new centers](checks/refit22.py) use the same radii and integration grid as the archived proof. Each row has an interval contraction bound less than the last number shown. The last fitted input is $\ell$ in P and U and $T_I$ in M. Values are rounded.

| Choice | $m$ (PeV) | Input | $t$ | $p$ | $y$ | $c_{\rm GM}$ | $L/m$ | $k_2$ | Bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P A4 | .57852 | .70777 | 2.76385 | .52752 | 1.21422 | 1.89430 | .69374 | 1 | .223 |
| P ENO | .56669 | .72067 | 2.77116 | .52689 | 1.21354 | 1.84925 | .69182 | 1.03799 | .237 |
| U A4 | 2.65197 | 1.03992 | 2.32522 | −.53014 | .93231 | 3.12725 | −.64209 | 1 | .571 |
| U ENO | 2.34506 | 1.05481 | 2.35627 | −.52770 | .92881 | 3.07150 | −.63374 | 1.03951 | .603 |
| M A4 | 3.99819 | 1.29218 | 2.20385 | −.57611 | 1.08497 | .30280 | −.76442 | 1 | .280 |
| M ENO | 3.35665 | 1.30711 | 2.24127 | −.57984 | 1.08429 | .30504 | −.75655 | 1.03817 | .208 |

The largest change relative to the archived six masses is the shift from about $3.09$ to $3.36$ PeV in M ENO. These examples still meet the running wino condition at $+2800$ GeV in the $N$ convention. The inferred heavy and light scales in this table cannot be combined with the new joint solutions as if they were the same parameters.

### The universal soft bound

**Proposition.** In the real comparison problem of [U22, section 4](reviews/U22/report.md), with its domain and trajectory hypotheses unchanged and the signs above, one has $\rho>0.020$. This concerns the unshifted superpotential remainder in units of $m$. It does not exclude a fitted nonzero remainder. The same bound holds with the archived signs.

**Proof.** We spell out the changes to that argument. Denote by $A,B,C$ the comparison deficits of section 4, where $B$ is now the deficit of the down-Higgs soft square. We use $Z,R$ and the dimensionless soft and bilinear coefficients there. The comparison system has zero trilinear and gauge-soft sources. All bounds from the dimensionless running persist. In particular, in downward time at and above $X$,

$$
 A<.133,\quad B<1.2,\quad 0\le C\le1,\qquad B_X<.74 h^2 .
$$

At any point with $B\le .84$,

$$
 B'=9.6P(3-A-53B/24-C)>0
$$

since $P=\lambda_H^2>0$ and even the worst lower bound on the parenthesis is $.012$. Hence if the terminal value $B_X\le b_1\le .84$, all earlier values are at most $b_1$. Integrating $C'=25.2J(1-5B/24-C)$, $J=\lambda_\Sigma^2$, with the lower bound on $\int J$ from U22 gives

$$
 C_X\ge c(1-e^{-.37\ell^2}),\qquad
 c=\begin{cases}1-5b_1/24 & b_1\le .84,\\ .75 & b_1>.84.\end{cases}
$$

The second case uses only $B<1.2$ throughout.

For the radiative extension the high trilinear system, initially zero, reverses sign when its gauge source reverses. Use absolute bounds $.0034,.0035,.0053$ for $A_t,A_h,A_s$ respectively, with all three nonpositive in the converted case. The scalar comparison errors involve their squares. The relation $B_s=-1+2A_s/3$ is unchanged. For $|\Delta|\le.001$, use $B_H=A_h-A_s+B_s+\Delta$ and $N_5/m=-3G/(16\pi^2)$ in the transfer. In particular

$$
 1<1+18G/(16\pi^2)+10A_s/3=k_2<1.08
$$

even for $A_s<0$ since $G\ge.39$. The old bounds $0<k_1<6.72$ and $-3<k_3<-2.94$ follow with the same absolute bounds. A4 has $k_2=1,\ k_3=-3$ and no gauge-soft evolution. In the radiative case the low $A_t$ source also reverses sign relative to positive $N_{1,2}$ and negative $N_3$. The corresponding magnitude bounds are $|A_t|<.0263$ and $|\delta B|<.014$. They follow from the same comparison using $E\ge.49$. Thus the scalar bounds $|d-\bar d|<.00025,\ |u-\bar u|<.001$ still apply.

Write $A,B,C$ for the terminal deficits. As in U22,

$$
 \tfrac14\le z=p^2\le f(B)=
 B-1+\frac{169}{144}\big[.255(3-B)+.235(.133)+.001\big]
       +\frac{25}{144}(.00025).
$$

Consequently $.445<B<1.2$, $f(B)<1$, and the absolute neutral scalar mixing at the lower scale satisfies $|b|\ge(1-B-.0064+z)/2.9$ in units of $m^2$. To control the adjoint contribution put $a=A_s-B_s=1+A_s/3$ and use the small-root equation. It gives the exact identity

$$
 3q-(1+\epsilon q)(2q^2-A_s q+S)
 =a^2-S-(q-a)^2.
$$

Here $a^2\ge1-2(.0053)/3$, $|S-(1-5B/24-C)|<.00007$ and $|a-q|<.000004$. Thus the right side is at least $5B/24+C-.00361$. The constant $-.00011$ used for the old sign would be unjustified in this step. In the lower equation the coefficient $2+A_h-A_s/3+\delta B$ is positive and at most $2.016$ for either common sign, using the correlated signs of $A_h,A_s$. Elimination of $c_{\rm GM}$ gives

$$
 3Z\rho =
 \frac{(2+A_h-A_s/3+\delta B)x-b}{R}
 +\frac{3h}{\ell}\left[a^2-S-(q-a)^2\right],
 \qquad x=-p .
$$

Use $R\ge1.03$ and increase $z$ to $f(B)$ in the adverse term, which is increasing over this range. This yields

$$
 3Z\rho \ge
 \frac{3\sqrt{B/.74}}{\ell}
 \left[\frac{5B}{24}+c(1-e^{-.37\ell^2})-.00361\right]
 -\frac{2.016\sqrt{f(B)}-(1-B-.0064+f(B))/2.9}{1.03}.
$$

The [rational certificate](checks/gap22.py) proves that the right side exceeds $.066$ throughout. Split the two coordinates at

$$
 B:\quad .445,\ .5,\ .6,\ .7,\ .8,\ .84,\ 1,\ 1.2,
 \qquad \ell:\quad .1,\ .55,\ 1,\ 1.5.
$$

On a rectangle $[b_0,b_1]\times[l_0,l_1]$, subtract $.066$ and multiply by $\ell>0$. Use the degree-four lower Taylor polynomial of $1-\exp(-w)$ at $w=.37\ell^2$, expanded about zero. This polynomial is positive for $0<w\le.833$. Lower-bound $\sqrt{B/.74}$ by the chord with endpoints rounded down to millionths. The bracket multiplying it is positive. Upper-bound $\sqrt{f}$ by $(f+v^2)/(2v)$ with $v>0$ the similarly rounded root at the $B$ midpoint.

What remains is a lower polynomial of degrees at most $(2,8)$. At degree eight the Bernstein coefficient indexed by $i$ for $\ell^j$ on this interval is

$$
 \binom8j^{-1}
 \sum_{k=0}^j\binom ik\binom{8-i}{j-k}l_1^k l_0^{j-k}.
$$

This follows by expanding $(l_0(1-u)+l_1u)^j$ and multiplying by $((1-u)+u)^{8-j}$. In the $B$ coordinate the product of two linear functions has the two endpoint products and the mean of the two cross products as coefficients. All $21\cdot3\cdot9=567$ coefficients exceed $.0014$. Nonnegativity and unit sum of the Bernstein basis prove the strict inequality even at the corners. Since $0<Z<1.1$, the proposition follows.

The same certificate with $.070$ in place of $.066$ fails. No claim of optimality follows. The exact scalar check concerns the comparison inequality, whereas the table above concerns the specified floating-coefficient differential system.

[Joint fits](JointFit.md) · [Replay](Replay.md) · [Review record](Reviews.md)
