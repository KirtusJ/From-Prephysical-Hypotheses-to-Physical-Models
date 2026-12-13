# How much must two signed arms fluctuate?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Signed record classes](../README.md) · [Earlier three-arm criterion](moments.md) · [Acquisition and limitations](pair_acquisition.md) · [Lean](PairPower.lean) · [Replay](pair_power.py)

Three power readings are enough to pose a new test. Measure each of two arms alone and both together, using one scale. Can the three means come from nearly steady powers if each arm carries one real signed contribution in one definite record class?

**Prediction.** At means $(1,1,\sqrt3-1)$ the sum of the three elementary second moments must exceed the sum of squared means by at least **26.795%**. This is the largest relative separation attainable with this particular unweighted statistic. Two kinds of trial suffice to attain the minimum, even for unequal arms. A constant complex field or suitable composite real field has no excess at all. The [acquisition comparison](pair_acquisition.md) gives concrete targets for measuring the difference.

## What has to be true

Write $a,b$ for the powers each arm would deliver alone on a preparation and $c$ for the combined power. All are nonnegative with finite second moments. One definite signed contribution per arm implies one of two rules per preparation.

* **Same class.** The amplitudes add with equal or opposite signs. Thus $(c-a-b)^2=4ab$.
* **Distinct classes.** Powers add, so $c=a+b$.

Sizes, signs and class choices can fluctuate together arbitrarily. Opening a shutter must reveal the same contribution as in the combined setting. The three settings must sample the same preparation law. We use only marginal first and second moments, so randomized settings are sufficient in principle. This does not assume three incompatible readings on a single trial are available. Shutter disturbance, differential gain, leakage, drift or closing a path that changes the other path require separate bounds.

Let $A,B,C$ be the means. Put $U=A+B$, $V=A-B$, $D=|U-C|$, $M_2=A^2+B^2+C^2$ and $Q=E[a^2+b^2+c^2]$. The excess $Q-M_2$ is the **sum of variances**, with no cross moments. An overall gain cancels in $Q/M_2$.

## Sharp result

Nonnegative means are feasible exactly when $V^2+D^2\le U^2$. Necessity follows from $|C-U|\le 2E\sqrt{ab}\le 2\sqrt{AB}$. At fixed $a=A,b=B$ a mixture of the two signs realizes the full interval, including the single possible value if $AB=0$.

For every feasible triple the minimum is

$$
 Q_{\min}=\frac12\left(\sqrt{(\sqrt3 U+2D)^2+V^2}+C-U-\sqrt3 D\right)^2.
$$

If $U=0$ all powers vanish and the ratio is undefined. When $D=0$ or $V^2+D^2=U^2$, a deterministic trial attains $M_2$. Otherwise the minimum is strictly larger. Equality in the variance bound $Q=M_2$ would require a deterministic legal triple.

### Lower bound

For a single trial write $u=a+b$, $v=a-b$, $d=|u-c|$. Define

$$
 F(u,v,c)=\|(\sqrt3 u+2d,v)\|_2 + c-u-\sqrt3 d .
$$

On the same-class surface $v^2+d^2=u^2$. The norm becomes $2u+\sqrt3 d$, so $F=u+c$. On the distinct-class plane $F=\sqrt{3u^2+v^2}$. In both cases $F^2=2(a^2+b^2+c^2)$ and $F\ge0$.

A supporting linear form gives the inequality without assuming that averaging preserves the two surfaces. Let $(p,j)$ be the unit vector along $(\sqrt3 U+2D,V)$, and $\sigma$ the sign of $U-C$ (take $+1$ at zero). As $|V|\le U$, $\sqrt3/2\le p\le 1$. Dotting with this vector gives a lower bound on the norm. Since $2p-\sqrt3\ge0$ we may then replace $d$ by $\sigma(u-c)$. With $z=\sigma(2p-\sqrt3)$,

$$
 F(u,v,c)\ \ge\ L=(\sqrt3 p-1+z)u+(1-z)c+jv .
$$

At the means the two inequalities are equalities. Therefore $F(U,V,C)=E L\le E F\le\sqrt{2Q}$. The left side is nonnegative since the norm is at least $\sqrt3 U+2D$ and $U\ge D$. This proves the lower bound.

### Why two trial types suffice

It remains to make the norm inequality tight **and** equalize the lengths of the two trials. Use coordinates $(u,v,c)$ and suppose $0<D<U$, $V^2+D^2<U^2$. Set

$$
 s=\frac{\sqrt3 V}{\sqrt3 U+2D},\qquad
 P=(x,sx,x),\qquad R=(U-x,V-sx,C-x).
$$

Here $P$ is a distinct-class contribution to the mean and $|s|<1$. Choose $x$ in $(0,U-D]$ by

$$
 U-x=\sqrt{(V-sx)^2+D^2}.
$$

The left side minus the right is positive at zero and nonpositive at $U-D$. It is strictly decreasing because the right side is Lipschitz with constant $|s|<1$. At this unique root $R$ has nonnegative powers since $U-x\ge |V-sx|$ and $C-x\ge0$. It is a same-class contribution by the defining equation. For each piece, the norm vector in $F$ is a positive multiple of the vector at the means. The sign of $u-c$ also agrees wherever nonzero. Thus $F(P)+F(R)=F(U,V,C)$.

Use each piece $Y$ with probability $F(Y)/F(U,V,C)$, rescaling its powers by the reciprocal of that probability. The rules are homogeneous, the means are preserved and both trials now have exactly the same $F$. This attains $Q_{\min}$. The construction is per pair. Different pairs may demand incompatible trial distributions.

### Where to set the interferometer

Write $t=2-\sqrt3 p$, $m=1-(2t-z)/3$, $k=(2z-t)/3$. The form is

$$
 L=m(a+b+c)+k(a+b-2c)+j(a-b).
$$

One has $3k^2+j^2=3(1-m)^2$ and $2/3\le m\le (1+\sqrt3)/3$ by substitution of the two signs. The coefficient vector has squared length $3m^2+6k^2+2j^2=3m^2+6(1-m)^2$. This is increasing on the displayed interval, with maximum $2(3-\sqrt3)$. Cauchy gives $Q_{\min}/M_2\le3-\sqrt3$.

For the matching example take half of each row below, writing $r=\sqrt3-1$ and $x=3-\sqrt3$.

| Legal trial | Arm 1 | Arm 2 | Combined |
|---|---:|---:|---:|
| Same class, opposite signs | $x$ | $x$ | 0 |
| Distinct classes | $r$ | $r$ | $2r$ |

The means are $(1,1,r)$ and both rows have squared length $2x^2=6r^2$. Here the supporting form is simply $a+b+rc$. Its square on the means divided by two is exactly $2x^2$. A rival with steady unit powers and phase difference $\arccos((\sqrt3-3)/2)$ gives the same combined mean on every trial. Two real unit vectors with that dot product do too. This is a direct test of the **elementary contribution and record-class rule**, with no general conclusion about real versus complex mathematics, or about outcome selection.

## Formal scope

[PairPower.lean](PairPower.lean) proves the supporting inequality for either trial law, its weighted finite-ensemble version, feasibility of the coefficient family, the coefficient interval, the global ratio upper bound on those planes and the arithmetic of the peak witness. In particular any rational $m,k,j$ satisfying

$$
 0\le m\le1,\quad 3k^2+j^2\le3(1-m)^2,\quad (2m-k)^2+3j^2\le3
$$

gives $2Q\ge L(A,B,C)^2$. The proof of the continuous distribution extension, the direction choice, the root construction and its physical interpretation above are analytic. Lean does not read the HDF5 files.

Claude Opus 5.5 received only the two trial laws, proposed conclusions and a request to find a failure. It independently supplied the equal-arm chord and equal-length argument and flagged the gap between a general convex mixture and two trial types. The root construction and global bound above settle those points. This is a follow-up to the existing partial proposal. No new total description is inferred.
