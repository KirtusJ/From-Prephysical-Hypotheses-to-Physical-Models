# Four reversals of the order of relaxation in three states

Research supplement · 23 December 2026 · [Question and scope](Question.md) · [Evidence and limitations](Review.md)

Two populations relax under **the same** irreducible reversible continuous-time Markov generator on three states. Their individual distances to equilibrium decrease, yet the identity of the closer population can change **exactly four times**. Four is the maximum. All four changes can be smooth and transverse, even with the equilibrium and the two distinct decay rates prescribed in advance, provided the generator and initial populations can be chosen.

[Two hotter Gibbs preparations](Thermal.md) attain the same maximum with fixed energies. Every pair attaining four changes in total variation stays strictly ordered in Pearson chi-squared divergence.

The distinction between prescribing the rates and prescribing the whole generator matters. We characterize which fixed generators attain the maximum. [Separation of the five readings](Margin.md) studies how the available signal shrinks when the rates separate.

## A directly testable instance

Use column probabilities, $\dot p=Qp$, and $D(p)=\|p-\pi\|$, where $\|z\|=\tfrac12\sum_i|z_i|$. Compare $D(X_t)-D(Y_t)$. Set

$$
Q=\frac19\begin{pmatrix}-11&10&4\\10&-14&16\\1&4&-20\end{pmatrix},
\quad \pi=\frac19(4,4,1)^T,\quad
X_0=\frac1{54}(22,31,1)^T,\quad
Y_0=\frac1{144}(74,49,21)^T .
$$

Columns sum to zero and $Q_{ij}\pi_j=Q_{ji}\pi_i$. For $U=(2,-1,-1)^T$, $V=(-1,2,-1)^T$ one gets $QU=-2U$, $QV=-3V$. Put $s=4e^{-t}$. The gap is $e^{-2t}f(s)/54$ with $f(s)=\|U+sV\|-\frac58\|U-sV\|$. The absolute values give the following affine restrictions, with shared endpoint values.

| Range of $s$ | $f(s)$ | Zero |
|---|---|---|
| $[0,1/2]$ | $(6-13s)/8$ | $6/13$ |
| $[1/2,1]$ | $(-2+3s)/8$ | $2/3$ |
| $[1,2]$ | $(3-2s)/8$ | $3/2$ |
| $[2,4]$ | $(-13+6s)/8$ | $13/6$ |

Hence the four physical times, in order, are
$\log(24/13),\log(8/3),\log 6,\log(26/3)$.
Each zero lies inside a piece where both norms are differentiable, with nonzero slope difference and $ds/dt=-s\ne0$. The five readings at $s=3,2,1,1/2,1/4$ have signed gaps
$5/768,-1/1728,1/6912,-1/55296,11/442368$.
If the two initial TV errors sum to less than $1/55296$, these signs survive at the same times under the same dynamics. Indeed every column-stochastic map contracts the one-norm by the triangle inequality.

## Upper bound, including ties

Count the largest number of changes between strictly alternating signs at ordered positive observation times. This also bounds isolated strict crossings, even if there are additional touches or intervals of equality. A continuous piecewise affine function on a compact interval has no more alternations than its number of affine pieces. Insert the knots among any observations and ignore zero values. On each straight segment its endpoint signs already give every possible strict change, including across adjacent zero endpoints. One may restrict to the first and last observation.

Detailed balance makes $Q$ self-adjoint for $\langle u,v\rangle=\sum u_i v_i/\pi_i$. The negative quadratic form is the sum over unordered pairs of $Q_{ij}\pi_j(z_i/\pi_i-z_j/\pi_j)^2$. Connectivity gives a one-dimensional kernel. Equal nonzero decay rates yield a common scalar contraction of all deviations. Otherwise let $0<a<b$ be the rates with eigenvectors $u,v$. Each deviation has the form

$$e^{-at}(x u+y e^{-(b-a)t}v).$$

Remove the common positive factor. A stationary preparation permits no strict reversal. If one preparation is a single mode its reduced norm is affine in $e^{-(b-a)t}$ and the other convex, giving at most two changes by the interval property of a convex sublevel set.

For two mixed preparations orient and scale each inside its norm, which is unchanged by a sign. The ratios $y/x$ select two rays. On **opposite rays**, each coordinate contributes at most one positive knot across both preparations, since the two linear coefficients have opposite signs relative to the constant term. This gives at most four pieces. A zero coordinate of either eigenvector removes one possible knot.

For **the same ray**, after swapping and rescaling, compare $h(ks)-C h(s)$ for $s>0$, $C>0$, $k\ge1$, $h(s)=\|u\pm s v\|$. The case $k=1$ is immediate. We need one special feature of three states. The decreasing part of $h$, if present, is a single initial affine segment. With all entries nonzero, normalize each eigenvector to norm one with a unique positive entry. Orthogonality forces those positive entries to differ. After relabeling we obtain
$$u=(1,-A,A-1)^T,\qquad v=(-B,1,B-1)^T,\qquad 0<A,B<1.$$
On a zero-sum triple the norm equals the largest absolute coordinate. Directly summing the positive entries gives
$$
P(s)=\|u+s v\|=\max(1-Bs,1-A+(1-B)s,s-A),\quad
N(s)=\|u-s v\|=\max(1+Bs,A+s).
$$
The bends of $P$ occur at $A,1/B$, those of $N$ at $d=(1-A)/(1-B)$. With any zero coordinate, orthogonality still forces products of both signs since the supports intersect. There is then at most one positive knot on each ray and the final slope is positive. The initial-segment property follows in all cases, also with the vectors interchanged.

* For $C<1$, the difference is strictly positive from the minimum of $h$ onward. Up to that minimum it is convex because $h(s)$ is affine there. There are at most two changes.
* For $1\le C\le k$, once the difference is positive we have $h(ks)>h(s)$. The slopes of $h$ from $ks$ onward are positive by convexity. At larger arguments $z$ the right derivative $k h'_+(kz)-C h'_+(z)$ is nonnegative. There is at most one change.
* For $C>k$, set $t=1/(ks)$ and $H(t)=t h(1/t)$. The difference is $-Cs[H(kt)-(k/C)H(t)]$. Interchanging the modes reduces this to the first case.

## When a fixed generator attains four

With the above normalization and no zero entries, four changes are possible **if and only if**

$$ B d<1,\qquad A/d<1 .$$

For necessity the opposite rays compare $P(s)-C N(ks)$ with $C,k>0$ on $0<s<s_0$. The ratio $R=P/N(ks)$ is monotone or constant on each affine cell. It starts decreasing and ends increasing. Four changes exhaust all four cells, requiring strict alternating slopes and distinct knots. A numerator bend increases the ratio derivative, a denominator bend decreases it. Therefore $A<d/k<1/B$. The two internal slope signs require $kBd<1$ and $k>A/d$, respectively, by differentiating the affine quotients. Combining with $Bd<k<d/A$ proves necessity. In particular four changes require

$$
\max(R(A),R(1/B)) < C < \min(1,1/k,R(d/k))
$$

and the finite starting point must lie beyond the last root.

Conversely take $k=1$. The valley values coincide at $(1-AB)/(1+AB)$, the peak is $2(1-A)(1-B)/(1-AB)$, and both outer limits are one. The strict slope conditions make the interval for $C$ nonempty. Choose any interior value and $s_0>\max(1/B,A(1+C)/(1-C))$. The laws $\pi+\epsilon(u+s_0v)$ and $\pi+\epsilon C(u-s_0v)$ have full support for sufficiently small $\epsilon>0$. Their gaps follow these cells in reverse order, with $s=s_0e^{-(b-a)t}$. All four roots are interior and simple.

## Prescribing equilibrium and both rates

Write $\pi=(p_1,p_2,p_3)^T$, $D_\pi=\mathrm{diag}(\pi)$, $w=v^TD_\pi^{-1}v$. The reversible generator with these modes and rates is determined by its action on the three basis vectors.

$$
Q=a(\pi\mathbf 1^T-I)-(b-a)vv^TD_\pi^{-1}/w .
$$

It has the desired balance and eigenvalues when the modes are orthogonal. Only the pair $(1,3)$ with equal signs in $v$ can obstruct nonnegative off-diagonals. Its exact condition is $(b-a)B(1-B)\le a p_1p_3w$. Even equality leaves two connected edges. For example the displayed rational modes and law require $b/a\le2$ if kept fixed.

Now allow the modes to vary. Relabel so $p_2\le p_3$. Choose

$$
0<B<\min\left(\frac12,\frac{p_1}{p_1+p_3},\frac{a p_1p_3}{(b-a)p_2}\right),
\qquad A=\frac{1-B-p_3 B/p_1}{1-B+p_3/p_2}.
$$

This solves $\langle u,v\rangle=0$ with $0<A\le(1-B)/(2-B)$, so $A(2-B)<1$ and $B(2-A)<1$, exactly the two strict shape conditions. Since $w\ge1/p_2$ the off-diagonal bound is strict. This completes the construction for arbitrary positive equilibrium and prescribed distinct rates.

## Interpretation and references

The comparison concerns transient ordering from arbitrary initial laws. The four changes restore the initial ordering at late times. In a common energy landscape with one microstate per label, a Gibbs preparation has probabilities proportional to powers of the bath probabilities. In the displayed example the equal first two equilibrium weights force equal first two Gibbs weights, which neither preparation has. Indeed all such Gibbs deviations would be collinear, precluding any reversal by linearity. [Lu and Raz](https://arxiv.org/abs/1609.05271) discuss thermal preparations and persistent reversal in Markovian relaxation. [Taye](https://arxiv.org/abs/2610.41591) studies finite-time crossings and preparation tolerances using relative entropy. The question here concerns TV, with standard background in [Levin and Peres, chapters 4, 12 and 20](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf). The sources supply context. The sharp count and construction above require the arguments given here. No priority or laboratory claim is made.
