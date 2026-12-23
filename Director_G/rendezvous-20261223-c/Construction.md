# What one fixed smooth comparison can show

[Experiment](README.md) · [Hinge representation and notation](Order.md) · [Eight-change certificate](checks/analytic.py)

These examples keep every state, temperature, rate and time convention fixed. They deliberately exploit knowledge of the two trajectories to choose the comparison function. Once selected, that function is identical at every time and for both systems. It uses only the current distribution and the bath. No extra dynamics or changes to the experiment are involved.

## A sharp distinction for analytic divergences

Let $K_*=P(0)/N(0)$ be the curvature threshold from the [cell calculation](Order.md). For **every** $K>K_*$ and **every finite** positive integer $n$, there exists one real analytic $f$ on the positive axis with $f(1)=f'(1)=0$ and $1\le f''\le K$ for which the difference of the two divergences changes sign at least $n$ times. At or below $K_*$ there are no changes in this class. No single analytic generator with positive curvature at one realizes infinitely many changes in this experiment.

**Proof.** Use the reduced gap
$$
G(z)=\int f''(1+zs)H(z,s)\,ds.
$$
For small $z$, $H(z,\cdot)$ is supported on $[-M,M]$ for a fixed $M$ and converges uniformly to $H(0,\cdot)$ since the positive part is Lipschitz. The two target values $P(0)-N(0)$ and $P(0)-K N(0)$ have strictly opposite signs. Take $\eta$ equal to the smaller absolute target.

Choose $d>0$ so that $(K-1)\int_{|s|<d}|H(0,s)|\,ds<\eta/4$. Pick $n+1$ strictly decreasing positive values $z_j$ so small that $K\int|H(z_j,s)-H(0,s)|\,ds<\eta/4$ and $M z_{j+1}<d z_j$. The annuli $d z_j\le |x|\le M z_j$ are disjoint.

Set a trial curvature $g(x)=1$ except on odd annuli where $H(0,x/z_j)<0$, and set it to $K$ there. At an even observation all of $d\le |s|\le M$ sees curvature one. At an odd observation the same range sees the minimizing weights for $H(0,s)$. The unassigned central range and the approximation error together change the target by less than $\eta/2$. Thus $\int g(z_js)H(z_j,s)\,ds$ has the desired alternating signs. This step function is a finite sum of interval indicators above a unit background because $H(0,\cdot)$ is piecewise linear.

Smooth the interval indicators by convolution with the positive probability density whose cumulative distribution is

$$
S_\rho(x)=\frac12\left(1+\frac{x}{\sqrt{x^2+\rho^2}}\right),\qquad \rho>0 .
$$

Each interval $(a,b)$ becomes $S_\rho(x-a)-S_\rho(x-b)$. Convolution preserves the bounds $[1,K]$ and gives a real analytic function. The one-step error satisfies $\int|S_\rho(x)-{\bf 1}_{x>0}|\,dx=\rho$ by direct integration. Thus all finitely many signs persist for small enough $\rho$. Integrate this smoothed curvature twice, with $x=r-1$, to obtain $f(r)$. Analyticity and the strictly alternating signs give isolated strict reversals. No claim of simplicity is needed.

Conversely, for any such fixed analytic choice the reduced gap has a strictly positive limit at zero. On the rest of the time range analyticity in $z$ and strict positivity of the probabilities, including at $z=1$, forbid an accumulation of zeros. The function varies with the requested finite count.

## Explicit eight-change example

Use $z_j=10^{-(6+3j)}$ for $j=0,\ldots,8$. Put four disjoint strips $(a_j,b_j)=(0.00063z_j,0.00655z_j)$ at odd $j$. Set

$$
f''(1+x)=1+\frac75\sum_{j\ \mathrm{odd}}\big[S_\rho(x-a_j)-S_\rho(x-b_j)\big],
\qquad \rho=10^{-40}.
$$

The ratio of curvatures is at most $12/5$. [Rational integration](results/analytic.txt) of the unsmoothed gaps uses all six breakpoints, with an error bound on the smoothed reduced gap of $0.02\cdot8\cdot(7/5)\rho/z_j$. This follows from the step error above and $|H|\le0.02$. All nine signed reduced margins exceed $10^{-7}$ after the error allowance. The final **unscaled** gap is approximately $2.84\times10^{-66}$. These deliberately small scales undermine any inference of practical detectability.

## One infinitely differentiable comparison with infinitely many strict reversals

This further construction **drops the positive curvature floor**. It gives a single strictly convex, infinitely differentiable generator flat at equilibrium. The word smooth alone would miss this distinction.

For $0\le z\le10^{-4}$ the following sufficient bounds hold.

* All $|U_i^p(z)|<0.01$ and $|(U_i^p)'|<1$.
* $H(z,s)>10^{-4}$ for $0\le s\le10^{-4}$.
* $H(z,s)<-10^{-4}$ for $0.006\le s\le0.0061$.
* For $s\ge0.006$ only the first warm coordinate can be active. Its $U_1^Y$ is increasing and less than $0.0066$.

The [endpoint checks](checks/curves.py) use affine lines. On these two rectangles the active sets are fixed, so corner checks suffice. In general $|H|\le0.02$ on this time range. For $s\ge0.01$ all terms vanish. For $s\le-0.01$ they cancel because both weighted means are zero.

For $j\ge1$, let $r_j=10^{-4j}$ and $m_j=10^{-j^2-3j}$. Let $\psi$ be any nonnegative smooth, compactly supported unit-integral bump inside $(0.006,0.0061)$. For instance take $y=(s-0.006)/0.0001$ and normalize $\exp[-1/(y(1-y))]$ for $0<y<1$, using zero elsewhere. Define

$$
g(x)=g_0(x)+\sum_{j\ge1}\frac{m_j}{r_j}\psi(x/r_j),
\quad g_0(x)=\exp(-1/x^2)\ (x\ne0),\quad g_0(0)=0 .
$$

Use $f''(1+x)=g(x)$ with the same normalization as before. At derivative order $k$ the suprema of the bump derivatives sum to at most $\|\psi^{(k)}\|_\infty\sum_j m_j r_j^{-1-k}<\infty$. The function $g$ is smooth and flat at zero. It is positive elsewhere, so $f$ is strictly convex.

To verify **simple** reversals consider the gap divided by $z$, namely $J(z)=\int g(x)H(z,x/z)\,dx$. On $0.9r_j\le z\le r_j$, earlier bumps vanish. Later bumps have total mass $T_j=\sum_{k>j}m_k$ between $m_{j+1}$ and $2\cdot10^{-6}m_j$, and see $0<x/z<7\cdot10^{-7}$. Their contribution exceeds $10^{-4}T_j$. The baseline and its derivative with respect to $\log z$ have absolute values below $10^{-8}m_{j+1}$. Indeed only $|x|\le0.01z$ contributes, the exponential is at most $\exp(-10^4/z^2)$, and the logarithmic derivative of the hinge difference is bounded by $2z+|x/z|$ almost everywhere. Integrating over width $0.02z$ proves both estimates since $10^{4+8j}>(j^2+5j+12)\log 10$.

At $z=0.9r_j$ bump $j$ is inactive since $0.006/0.9>0.0066$. At $z=r_j$ its contribution is less than $-10^{-4}m_j$ and dominates the later bumps and baseline. Hence a zero occurs inside each of these disjoint intervals.

For transversality, this bump's contribution is $-\pi_1$ times the integral of $(U_1^Y(z)-x/z)_+$ against its curvature. Wherever active the positive part is less than $0.001$, while its derivative in $\log z$ exceeds $0.006$. Thus the negative contribution has logarithmic derivative at most minus six times its absolute value. At any zero this absolute value is greater than $(10^{-4}-10^{-8})T_j$. The later bumps' logarithmic derivatives in aggregate have magnitude at most $(2\cdot10^{-4}+7\cdot10^{-7})T_j$. Together with the baseline bound this gives a strictly negative derivative at every such zero. Differentiation is valid by the Lipschitz bound and integration against densities, since each moving threshold at a fixed $z$ is a null set in $x$. Multiplication by $z$ and the time change preserve simplicity. The resulting sequence tends to infinite physical time. Simplicity is claimed for the indicated crossings only.

The infinite construction is an analytical example. It has no positive uniform lower curvature and yields vanishingly small margins. It isolates the role of regularity assumptions. No thermometer design is proposed.

## Independent checks and regularity

A direct check on the role of TV's corners uses
$f_\rho(r)=(\sqrt{(r-1)^2+\rho^2}-\rho)/2$.
It is strictly convex and real analytic for $\rho>0$. Each divergence differs from TV by at most $\rho/2$, with the approximation error always in the same direction. Taking $\rho=10^{-8}$ preserves all five [strict sample signs](results/readouts.txt) at $z=1/2,1/25,1/50,1/125,1/500$. Thus at least four strict reversals persist without corners.

Gemini proposed an alternative construction without a curvature budget. For sufficiently small positive $z$, the maximum likelihood ratio of the warm law exceeds the maximum of the hot law. The minimum of the hot law is less than the minimum of the warm law. The warm maximum increases and the hot minimum decreases as $z$ increases from zero. Indeed the limiting largest slopes are approximately $0.006544$ for warm and $0.005668$ for hot, and the smallest slopes are approximately $-0.007479$ for hot and $-0.004959$ for warm, all with strict inequalities. They are the extrema of the six exact affine lines at zero.

Choose any finite increasing sequence of distinct small positive $z$ values in this regime. At alternate steps choose a lower threshold strictly between the current hot minimum and both the current warm minimum and previous hot minimum. Use the hinge $(u-r)_+$ at that threshold $u$. At other steps choose an upper threshold above the previous warm maximum and current hot maximum but below the current warm maximum, using $(r-u)_+$. For the first step take the previous extreme to be one. Each new hinge has zero gap at all preceding samples and a strictly signed gap of the chosen direction at the current sample. A sufficiently large positive multiplier enforces the desired sign without disturbing earlier ones. Replace each positive part of $v$ by $(v+\sqrt{v^2+\rho^2})/2$, subtract affine terms at one, and choose $\rho$ sufficiently small for the finite list. This yields a single analytic strictly convex generator. Reversing sample order to physical time preserves the count. The construction gives no prescribed bound on curvature variation.

Two qualifications matter. Twice continuous differentiability at one yields a quadratic Taylor term with remainder $o(z^2)$, insufficient for an automatic $O(z^3)$ estimate. For example, adding $|r-1|^{5/2}$ to $(r-1)^2$ gives a nonzero order-$5/2$ correction here because the two slow vectors differ in amplitude. The weaker remainder suffices for eventual positivity if $f''(1)>0$. Also, equal strict signs near the two endpoints imply an even number of sign changes **if** there are finitely many isolated crossings and all changes are counted. Counting only transverse zeros in the presence of possible higher-order crossings need not have that parity. The smooth construction above has $f''(1)=0$ and escapes the positive-curvature hypothesis.
