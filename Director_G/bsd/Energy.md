# A dyadic comparison for the rank defect

## The two independent inputs

Fix a rational elliptic curve. Write $F(z)=\Lambda(E,1+z)$, $A_j=[z^j]F$ and $m=\operatorname{ord}_0 F$. Use the actual modular kernel and damping $F_\tau$ from [the heat calculation](Heat.md). The canonical height pairing is normalized by $\langle P,P\rangle=\widehat h(P)$. Write $r$ for the Mordell–Weil rank, $t_E$ for the order of rational torsion, $H$ for the Gram matrix on a full free basis and $R=\det H$, with the empty determinant equal to 1. See the [canonical-height notes](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf) and [theta transformation](https://metaphor.ethz.ch/x/2022/fs/401-4118-22L/notes/Theta_series_and_modular_forms.pdf).

The common scale $T>0$ in this comparison is dimensionless. The damping is $1/T$, corresponding to heat time $T/4$ in the earlier convention. Define

$$
\Theta(T)=\sum_{P\in E(\mathbb Q)}e^{-\pi\widehat h(P)/T},
\qquad
\mathcal E(T)=\mathbb E\left[F_{1/T}(X/\sqrt T)^2\right],
\qquad X\sim N(0,2).
$$

Neither observable needs a rank supplied to its definition. Actually evaluating the arithmetic sum over the whole rational group is a distinct problem. Form $P(T)=\Theta(T)^2\mathcal E(T)$. The letter $P$ with an argument denotes the scalar product observable in this note only.

## Proposition

The exact defect is
$$
r-m=\sup_{n\ge0}\log_2\frac{P(2^{n+1})}{P(2^n)}.
$$

More specifically, the following equivalences hold.

* $r\le m$ if and only if $P$ is nonincreasing on the positive real axis. It suffices to require it on $1,2,4,\ldots$.
* $m\le r$ if and only if $P$ is bounded away from zero on $[1,\infty)$. It suffices to require it on the same dyadic sequence.

Thus rank equality is equivalent to nonincrease and a strictly positive floor. These conditions are a proposed route to a proof. Establishing both uniformly for all elliptic curves is still the arithmetic task.

### Proof

The normal variance gives $\mathbb E e^{vX}=e^{v^2}$. Integrating out $X$ in the two copies of $F_{1/T}$ leaves the kernel $e^{2tu/T}$. Absolute convergence and the expansion are justified by $2|tu|\le t^2+u^2$ and the double-exponential tails. On any compact subinterval of positive scales the same bounds with polynomial factors justify differentiation. Therefore

$$
\mathcal E(T)=\iint h(t)h(u)e^{2tu/T}\,dt\,du
  =\sum_{j\ge0}\frac{(2/T)^j}{j!}
     \left(\int t^j h(t)\,dt\right)^2
  =\sum_{j\ge m} b_jT^{-j},
\qquad b_j=2^j j! A_j^2.
$$

Every coefficient is nonnegative, $b_m>0$. In particular $-d\log\mathcal E/d\log T$ is the mean of $j$ with probabilities proportional to $b_jT^{-j}$ and decreases toward $m$, with derivative minus the variance. No hypothesis on noncentral zeros is needed.

Poisson summation on the actual height lattice gives
$$
\Theta(T)=\frac{t_E T^{r/2}}{\sqrt R}
  \sum_{k\in\mathbb Z^r}e^{-\pi T k^\top H^{-1}k}.
$$
For $r=0$ the dual sum is one. Hence $P(T)=T^{r-m}W(T)$, where
$$
W(T)=\frac{t_E^2}{R}
 \left(\sum_{k\in\mathbb Z^r}e^{-\pi T k^\top H^{-1}k}\right)^2
 \sum_{j\ge m} b_j T^{-(j-m)}.
$$
Both factors after the constant are positive and nonincreasing. The limit is $t_E^2b_m/R>0$. Every dyadic ratio is bounded above by $2^{r-m}$ and tends to that number. This proves the supremum identity. If $r>m$, $P$ eventually grows without bound. If $r<m$, it tends to zero. The product formula gives the asserted monotonicity or floor in the other directions. The [Lean comparison](lean/Energy.lean) proves both implications for a general positive antitone sequence with a positive lower bound. The Gaussian and arithmetic identities are separate pencil-and-paper steps.

### Normalization and a stronger question

If $r=m$, then
$$
\lim_{T\to\infty}P(T)
  =\frac{2^r r!\,t_E^2}{c^2 R}\bigl(L^{(r)}(E,1)/r!\bigr)^2,
  \qquad c=2\pi/\sqrt N .
$$
The full leading-term formula with the real Néron period $\Omega_E$ over **all** real components and local Tamagawa numbers $c_p$ would give
$$
\frac{2^r r!}{c^2}\,\frac{\Omega_E^2 R}{t_E^2}
  \left(\#\Sha(E/\mathbb Q)\prod_p c_p\right)^2 .
$$
The square loses the sign. The equality of ranks alone does not evaluate this constant. Replacing the full group by a subgroup of free index $I$ containing all torsion multiplies the Gram determinant by $I^2$ and divides the limiting coefficient by $I^2$, preserving the exponent. A finite search that misses a free direction can even get the exponent wrong.

## Finite-scale obstruction at conductor 234446

The [rank calculation](Arithmetic.md) gives $r=4$ and $A_0=0$ follows from the low-rank theorem. The transform is even. By [the two enclosures](Spectrum.md), $|A_2|<10^{-100}$, $A_4>689$ and $A_6>860$. The last inequality uses the second stored polynomial numerator divided by $64D$, allowing one unit of error.

Regardless of which value $A_2$ takes in its enclosure, **$P(T)$ strictly decreases throughout $0<T\le 2\cdot10^{52}$**. Indeed, remove the positive nonincreasing squared dual theta factor and the constant $t_E^2/R$. The remainder is
$$
T^4\mathcal E(T)=8A_2^2T^2+384A_4^2+46080A_6^2/T^2
 +\sum_{j\ge8} b_j T^{4-j}.
$$
For $0<U<V\le 2\cdot10^{52}$ the difference of the first and third terms evaluated at $U$ minus their values at $V$ is
$$
(V^2-U^2)\left(\frac{46080 A_6^2}{U^2 V^2}-8A_2^2\right)>0.
$$
The remaining terms cannot reduce the difference. [Exact rational comparisons](checks/scales.py) · [Result](records/scales.json)

If $A_2\ne0$ the observable must eventually diverge despite this enormous interval of strict decrease. This is why an observed slope, even a certified one over many scales, is insufficient. [Analytic controls](Rigidity.md) test this distinction while keeping the outer spectrum fixed. The argument has not derived a contradiction for a rational curve.
