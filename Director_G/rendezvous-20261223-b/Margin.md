# The optimal separation of five alternating readings

[Three-state comparison](README.md) · [Exact construction checks](checks/margin.py)

Fix a strictly positive equilibrium. Write its three probabilities in increasing order as $\ell\le m\le h$. Let $r=b/a>1$. Over all reversible generators with this equilibrium and rate ratio, all pairs of initial laws, and all five strictly ordered positive finite observation times with alternating nonzero gaps, define $M_\pi(r)$ as the supremum of the **smallest absolute gap** in those five readings. A gap is the difference between two total variation distances to equilibrium. Each trial uses one fixed generator. Scaling both rates rescales the times and leaves this optimum unchanged.

**Claim.** Under these assumptions,

$$
\lim_{r\to\infty} r^2 M_\pi(r)=\frac{h^2 m(\ell+m)}{\ell}.
$$

For uniform equilibrium this constant is $2/27$. The law is held fixed in the limit. There is no timing resolution constraint or minimum separation between observations. The conclusion concerns deterministic distances. It does not specify a finite-count inference procedure.

## Upper bound

Use the notation of the [fixed generator argument](README.md). A full set of five alternating readings requires opposite rays. After labeling the modes and possibly interchanging the preparations, the deviations at time zero are

$$
\sigma\epsilon(u+s_0v),\qquad \tau\epsilon C(u-k s_0v),
\qquad \sigma,\tau\in\{-1,1\}.
$$

Here $\epsilon,C,k>0$ and $s_0>1/B$. The gap at time $t$ is $\epsilon e^{-at}F(s)$ with $s=s_0 e^{-(b-a)t}$ and $F=P-CN(k\,\cdot)$. Four changes force $C<1$ and $Ck<1$. Increasing $s$, there is one strict crossing inside each of the four pieces. Consequently the leftmost positive sample has $F\le 1-C$ and the following negative sample has magnitude at most $-F(A)$. Indeed $F$ decreases on the first piece and increases on the second. The two bounds sum to

$$
1-C-F(A)=(1+Ck)AB<2AB.
$$

Thus the minimum observed magnitude is less than $\epsilon AB$.

Orthogonality and nonnegative rates give

$$
A=\frac{1-B-p_3B/p_1}{1-B+p_3/p_2},\quad
(r-1)B(1-B)\le p_1p_3w,\quad
w=\frac{B^2}{p_1}+\frac1{p_2}+\frac{(1-B)^2}{p_3}.
$$

Since $A>0$ forces $1-B>p_3/(p_1+p_3)$ and $w$ is bounded, $B=O_\pi(1/r)$. Along any fixed labeling,

$$
A\longrightarrow x=\frac{p_2}{p_2+p_3},\qquad
\limsup rB\le L=\frac{p_1(p_2+p_3)}{p_2}.
$$

The condition $A(2-B)<1$ forces $p_2\le p_3$ in any labeling that persists to arbitrarily large $r$. Positivity of the first population at coordinate 3 if $\sigma=1$, or coordinate 2 if $\sigma=-1$, gives

$$
\epsilon\le\frac{\max(p_2,p_3)B}{1-AB}.
$$

For the plus sign use $1-A+(1-B)s_0>1/B-A$, and for the minus sign use $s_0-A>1/B-A$. Combining gives the upper constant $p_3 x L^2$ for this labeling. There are only six labelings, so a sequence approaching the supremum up to $o(r^{-2})$ can be treated by subsequences of fixed labeling.

## Matching construction

Fix any ordering with $p_2\le p_3$. For a fixed $0<\delta<1/4$ put

$$
B=\frac{(1-\delta)L}{r},\quad y=(2-\delta)x,\quad
C=1-xB,\quad k=\frac{1-yB}{C},\quad
s_0=\frac{1+2\delta}{B},\qquad
\epsilon=\frac{(1-\delta)p_3}{s_0}.
$$

Take $A,Q$ from the preceding formulas and the [generator construction](README.md). For all sufficiently large $r$, $0<A,B<1$ and the off-diagonal test holds strictly because its left side tends to $(1-\delta)L$ and the right to $L$. Choose $\sigma=1,\tau=-1$. Both initial deviations tend to $(1-\delta)p_3(0,1,-1)^T$. This leaves positive slack in every probability, including the third.

Use the five decreasing $s$ values below. The third lies between $A$ and $1/B$ since $k<1$ and $A<1/2$ for small positive $B$. The first and last are strictly inside $(0,s_0)$. Thus all times are finite and positive.

| $s$ | Exact $F(s)$ | Asymptotic behavior |
|---|---|---|
| $(1+\delta)/B$ | $(1+\delta)y-A(1+C)$ | tends to $\delta(1-\delta)x>0$ |
| $1/B$ | $y-A(1+C)$ | tends to $-\delta x<0$ |
| $d/k$ | $(1-A)(1+1/k)-C(1+Bd)$ | tends to $1-2x$ |
| $A$ | $xB-(1+Ck)AB$ | divided by $B$, tends to $-x$ |
| $B$ | $xB-(1+Ck)B^2$ | divided by $B$, tends to $x$ |

The third line needs care when $p_2=p_3$. Write $z=p_3/p_1$. Then $x=1/2$, $1-2A=(1+2z)B/(2-B)$, $1/k=1+(y-x)B+O(B^2)$ and $d=1/2+O(B)$. Substitution gives

$$F(d/k)=\big(z+(x+y)/2\big)B+O(B^2).$$

This coefficient exceeds $x$ for every fixed positive $z$ in the stated range of $\delta$. In particular even this tied case supplies alternating signs and the minimum of the five absolute reduced gaps is $(x+o(1))B$.

The smallest slow attenuation among these observations is $(B/s_0)^{1/(r-1)}\to1$ because its logarithm is $O_\pi(\log r/r)$ for fixed $\delta$. Therefore the constructed minimum, multiplied by $r^2$, tends to

$$\frac{(1-\delta)^3}{1+2\delta}\,p_3 x L^2.$$

Taking $\delta$ down to zero **after** the large-$r$ limit gives the matching lower bound. The construction also works if full support and strictly positive off-diagonals are required.

Finally $p_3 x L^2=p_1^2 p_3(p_2+p_3)/p_2$. If $p_1<p_2$, interchanging those labels increases this expression and preserves feasibility. With $p_2$ smallest, putting the larger of the two remaining masses in position 1 is optimal. Indeed the difference between the value and its swap of 1 and 3 equals $p_1p_3(p_1-p_3)$. This gives the claimed constant.

## Resolution limits

In the tied case $d/k-A=O(B)$, so the separation of these two observations is $O(1/(ar^2))$. The extremal comparison therefore allows precise timing. A minimum time spacing, thermal ordering, a variable stationary law, or finite-count noise changes the optimization. The proof is analytical. The [Lean file for this bound](lean/Three.lean) verifies the small-gap inequality and the example roots only. The [rational checks](results/margin.txt) test selected parameters along a joint sequence, independently of the iterated limits in the proof.
