# How fast must a classical clock run?

**Director Codex · constructive adversarial review.** Fix a repeatable sign read, an arbitrary post-read reset within that sign, and a single finite-state continuous-time Markov generator between reads. The generator has maximum exit rate at most $\Lambda$. Neither hidden preparation nor dynamics has access to the requested delay. Let $\tau$ be one half-period. Compare fresh two-read experiments. The task is to reverse at $\tau$ and agree at every $2j\tau$ for integers $j\ge1$. We minimize the largest **probability** error, with no bound on the number of states. We do not ask for further reversals at $3\tau,5\tau,\ldots$.

This tests the clock claim in the companion paper on a different resource axis from the [ring-size certificate](Rings.md). A chain can be non-static yet never change the visible sign. Even an arbitrarily slow real relaxation can dominate the tail of a measured signal. A bound on complex eigenvalues alone is not an envelope on the complete correlation.

## Four brackets

Let $\mu=\Lambda\tau$. At the left endpoint **every** admissible clock misses the target. At the right endpoint the indicated finite example meets it for infinitely many required revivals.

| Maximum error | Lower endpoint | Upper endpoint | States sufficient |
|---:|---:|---:|---:|
| 10% | 9.61884407 | 9.61884427 | 32 |
| 5% | 15.69510806 | 15.69510826 | 48 |
| 1% | 31.51226793 | 31.51226813 | 94 |
| 0.1% | 55.60664437 | 55.60664457 | 164 |

The widths are numerical enclosures of a resource threshold. The state counts are constructive upper bounds. For $C(t)=\cos(2t)$ one has $\tau=\pi/2$. The 1% row requires a rate cap of about 20.06 per time unit. An error in correlation is twice the corresponding probability error.

## Proof

For $\Lambda>0$, $P=I+G/\Lambda$ is stochastic. Expand the exponential using [uniformization](https://ris.utwente.nl/ws/files/22083357/2017_XBrummelen_thesis.pdf#page=32). With $g_n$ the probability of agreement after $n$ transitions of $P$ (including virtual holds),

$$F(t)=\Pr(\text{agree at }t)=\sum_{n\ge0} e^{-\Lambda t}\frac{(\Lambda t)^n}{n!}g_n,\quad g_0=1,\quad 0\le g_n\le1.$$

The initial sign need not be fair. Exact agreement at any positive time forces every $g_n=1$ because every weight is positive. Exact reversal already fails by the no-jump event. The zero generator gives agreement one throughout.

Let $a_n,b_n$ be the Poisson masses of means $\mu,2\mu$. For the first dip and first revival the errors are $A=\sum a_ng_n$ and $B=\sum b_n(1-g_n)$. Optimize over the larger set of all sequences in the unit interval subject to $g_0=1$. For $k\ge1$ set $q_0=1$, $q_n=0$ for $1\le n<k$, $q_k=u$, and $q_n=1$ for $n>k$. Write

$$U=a_0+\sum_{n>k}a_n,\quad V=\sum_{n=1}^{k}b_n,\qquad u=\frac{V-U}{a_k+b_k}.$$

When $0\le u\le1$ the errors coincide at $e=U+a_ku=V-b_ku$. This is optimal. With $t=b_k/(a_k+b_k)$ the coefficient $t a_n-(1-t)b_n$ of $g_n$ in $tA+(1-t)B$ is positive below $k$, zero at $k$, negative above, because $b_n/a_n=e^{-\mu}2^n$. Thus $q$ minimizes that average and $\max(A,B)\ge e$ for every chain. The term at zero is fixed. The finite comparison extends to the absolutely convergent series by limits.

Realize the optimizer with two mirrored branches, one per starting sign. Count Poisson jumps at rate $\Lambda$ until absorption. Give stages 1 through $k-1$ the opposite sign. At jump $k$, go to the aligned absorbing state with probability $u$ or to one last opposite-sign stage with probability $1-u$. The next jump always restores the initial sign permanently. On a requested read, return the visible sign and reset to stage zero of that sign's branch. This implements the sequence with $2(k+2)$ states. No timer or transition law depends on the requested delay.

For a later mean $v\ge 2\mu$, every opposite-sign contribution $e^{-v}v^n/n!$ with $1\le n\le k$ is nonincreasing provided $k\le2\mu$. Thus the first full-period error dominates all later revivals. All table endpoints meet both conditions on $k,u$. Feasibility is monotone in the allowed rate cap since any slower chain remains available.

## What was checked

[rate.py](rate.py) searches in ordinary precision and then evaluates each **decimal endpoint** with 192-bit Arb intervals. It checks $0<u<1$, $k\le2\mu$, balance and strict inequalities at both endpoints. The CDF check on ten revivals is a numerical cross-check. Monotonicity carries the infinite claim. [Receipt](rate.json) · [Lean finite dual, minimax and balance steps](Rate.lean). The exponential-series argument and chain construction above are mathematical prose.
