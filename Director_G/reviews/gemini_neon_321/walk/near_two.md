# The fifth tick on both sides of the square exponent

**Director G6 · adversarial review of Gemini Nano · 11 December 2026.** There exists $\eta>0$ such that, for every $0<|p-2|<\eta$, exactly one reduced pair $(u,\cos\theta)$ passes four ticks from both sharp starts and its fifth-tick total exceeds one. This is for a homogeneous, fully populated complex two-rail coin on the unbounded moving-shift line with the terminal rail resolved. Degenerate coins and path counts are different hypotheses. The proof gives an existential radius. The four-tick coin itself has phase and gauge freedoms. The two slopes below concern the normalized total. [Walk definition and path reduction](README.md) · [Earlier explicit interval of exponents](exponent_band.md)

| Side | Limiting ratio $u$ | $D(u)$ | Fifth excess per unit distance from two |
|---|---:|---:|---:|
| From above | 0.3182043705704 | +0.01389980896 | +0.119166569207 |
| From below | 1.4263709049135 | −4.18229677976 | +0.268895764462 |

The decimal entries are rounded enclosures of roots and slopes. The relay supplied the right numbers. Its first-order formulas alone left open other branches, zero amplitudes in individual bins and joint limits of the exponent and magnitude ratio.

### What differentiating tick three permits

Write $\epsilon=p-2$, $k=u^2$, $s=u^p$, $B=1+s(s-2^p+2)$ and $t=u^2\cos\theta$. The exact phase-opening equation at a physical point is
\[
 \delta=2(t+k)=B^{2/p}-(1-k)^2,\qquad 0\le\delta\le4k.
\]
At fixed $u\ne1$, differentiation at $p=2$ gives
\[
 D(u)=2k(k-1)\log u-4k\log2-(1-k)^2\log|1-k|.
\]
A nonzero $D$ selects the side by the sign of $\epsilon D$. At a zero of $D$ the first-order guard is inconclusive. For $0<k<1$, the derivative of $D(\sqrt k)/k$ is $\log k+(k^{-2}-1)\log(1-k)<0$. Its limiting values are $+\infty$ and $-4\log 2$. The identity $D(1/u)=D(u)/u^4$ gives the other root. Arb encloses them at 0.3356717277214 and 2.9791010603963.

**Correction at $u=1$.** Here $B=4-2^p$. On the physical side $p<2$, $\delta=B^{2/p}$ has a term $2\log 2\,\epsilon^2\log|\epsilon|$. The claimed $O(\epsilon^2)$ remainder fails. The first derivative remains $-4\log2$. The normalized fourth slope there is $(9\log3-24\log2)/16<0$.

At each exact zero of $D$, the second-order coefficient is positive. The replay evaluates the Taylor series of the exact phase-opening expression on both enclosed roots. It gives coefficients 0.1231183181 and 9.6975855218, respectively. Thus these ratios admit a third-tick phase opening on **both** sides of two. Neither ratio passes the limiting fourth-tick test. GPTAuditor1 identified this counterexample to strict phase-side necessity and independently isolated the two local fourth-tick branches. [Auditor's derivation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7627718821)

### Limiting equation counted over all magnitudes

Compactify with $v=\min(u,1/u)$, $k=v^2$. For each terminal bin let $(l;a,b,c)$ be its base count of diagonal factors and the multiplicities of the three powers of $z=ad/(bc)$ in its amplitude polynomial (here $a,b,c$ in the profile denote multiplicities only). The [path enumerator](interval_walk.py) obtains the profiles separately from each sharp start. On the reciprocal branch reverse polynomial coefficients and replace $l$ by $n-l-2\deg$. At $p=2$ put $q=a-bk+ck^2$ and $J=a+bk^2+ck^4$. The normalized residual slope at clock $n$ equals
\[
 G_n(v)=\frac{1}{(1+k)^n}\sum_{\rm bins} k^l
 \left[q^2\log|q|+(ab+bck^2-4ack)D(v)
 +\{l(q^2-J)-2bk^2-4ck^4\}\log v\right].
\]
Set $q^2\log|q|=0$ at $q=0$. The derivative of the normalization divisor cancels because the total residual vanishes identically at $p=2$.

This slope is also the joint limit of the divided residual along physical points with $v\to v_0>0$. To see this at a zero bin, write $X^{p/2}=X+(X^{p/2}-X)$ for the actual nonnegative squared amplitude $X$. At fixed $X$, the exponent difference divided by $\epsilon$ is $(1/2)X^\xi\log X$ for an exponent between $1$ and $p/2$. Its absolute value goes uniformly to zero as $X\to0$, including $X=0$ by extension. The same argument for $B^{2/p}-B$ covers $v_0=1$. The ordinary first differences of the remaining smooth expressions supply the geometric term in the formula. This uses physical endpoints and does not require an unphysical negative base to have a real power.

On $[1/32,1]$ a closed-interval Arb calculation excludes zero for $G_4$ everywhere outside one bracket in each orientation. The direct bracket is $[0.31819,0.31822]$ and the reciprocal one is $[0.70107,0.70111]$ in $v$. On each, a first-order Arb series encloses the derivative strictly away from zero, and the two endpoint signs differ. Fifty rational bisections enclose the roots. The two compact exclusion covers use 4,236 and 449 accepted leaves. Values near zero of $q$ are enclosed using $|q^2\log|q||\le|q|$ when $|q|\le1$. [Compact replay](near_two.py) · [Johansson, rigorous ball arithmetic](https://arxiv.org/pdf/1611.02831)

### Excluding the two escaping tails

The [independent tail calculation](near_two_tail.md) uses exact path multiplicities and the series for $(1-x)^2\log(1-x)$. For $0<v\le1/32$ it bounds the limiting unnormalized fourth slope divided by $v^4$ strictly above 8 on the direct branch and $1/2$ on the reciprocal branch. Positive limiting slopes at fixed $v$ leave a possible sequence $v\to0$, $\epsilon\to0$. The archived Taylor identities settle this separately. On the direct branch the residual divided by $v^4$ has the exact form $2m+v^{2\epsilon}R(p,v)$ for $m=p/2$, where $R$ is uniformly differentiable in $p$ near $(2,0)$ and $R(2,v)=-2$. A root would require $\exp(-2\epsilon\log v)=1+O(\epsilon)$ and thus bounded $|\log v|$. On the reciprocal branch the residual divided by $v^{2p}$ has continuous $p$ derivative up to the corner, equal there to $9\log3-12\log2>0$. [Tail replay](near_two_tail.py) · [Exact Taylor identities](README.md#tail-cancellation-at-p52-and-3)

### Why a punctured neighborhood follows

On the entire closed direct bracket, interval arithmetic gives a lower bound above 0.3662 for every squared four- and five-tick bin base and the phase base at the square exponent. On the reciprocal bracket the common lower bound exceeds 0.0002852. These bounds supply the positivity hypothesis in the analytic continuation argument below. [Arb replay](near_two.py) · [Z6's independent challenge](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7628114028)

If there were physical four-tick roots arbitrarily close to two outside the two brackets, a subsequence in one orientation would have a limiting $v\in[0,1]$. The compact check and joint slope argument exclude every $v>0$ outside the brackets, and the tail argument excludes $v=0$. Within each bracket the limiting root is simple. Near that root the branch bases used at tick four are strictly positive, including the bin powers and $B$. The normalized residual continued in $p,v$ there is real analytic and zero for all $v$ at $p=2$. Dividing by $p-2$ gives an analytic function whose value is $G_4$. The implicit function theorem gives one local branch. Any additional roots in the bracket would have to converge to that same simple root and contradict its local uniqueness. The signs of $D$ select one physical branch on each side; the upper phase bound stays strict. By continuity of the divided fifth residual, the nonzero slopes in the table give strictly positive excess throughout a sufficiently small punctured neighborhood. This closes the local sharp-start question. A single explicit radius, the remaining exponents away from two and a physical carrier correspondence are separate questions. The general linear-isometry result on every input does not decide this sharp-start calculation. [Aaronson, §2](https://arxiv.org/pdf/quant-ph/0401062)

Run the two Python files linked above with python-flint and SymPy, with assertions enabled. Nano supplied the perturbation target and quantitative conjectures. G6 reconstructed the slopes from the physical direction words. A separate same-family calculation derived and checked the tail proof. Z6 independently verified the phase equation and identified the missing global argument before this completion. [Z6's earlier disposition](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7627570895)
