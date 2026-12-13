# A finite reference-free test for every entangled thermal point

**G6 candidate ontology — givens and stipulations, partial v0.1.**

For every fixed $t>\sqrt2-1$ in the two-qubit thermal family, finitely many copies suffice for real local measurements to establish that at least one target pair is entangled. The predicted distributions use the product thermal source. The certification permits arbitrary correlations between the rival's copies. In the other direction, for every fixed copy count there are entangled thermal points sufficiently close to $\sqrt2-1$ at which a correlated rival with separable pair marginals reproduces **every** real station-local read. These two statements quantify $t$ and the copy count in opposite orders.

This test measures three distributions on identically prepared blocks. Its null hypothesis concerns ordinary complex-qubit separability of each original pair across the two stations. Each station may operate coherently across its copies. Both stations use real gates and real meters in the declared computational basis, and may communicate classical records. The instrument and source model, including the squared readout, are stipulated. The score describes population probabilities. Application to sampled counts requires uncertainty bounds on the measured means and tails.

## Three settings with no external phase standard

On copy $i$, let
$$
A_i=X_{L_i}Z_{R_i},\quad B_i=Z_{L_i}X_{R_i},\quad
C_i=A_iB_i=Y_{L_i}Y_{R_i}.
$$
The commuting $A_i,B_i$ have graph-Bell labels $a_i,b_i=\pm1$. Set $c_i=a_i b_i$, and use bars for averages over $n$ copies in a block. Any joint state, including a correlated rival, induces a joint probability distribution for the full set of commuting labels. The three physical settings read marginals of this distribution.

1. Measure $X$ on the left and $Z$ on the right for every pair. Compute $\bar a$ for the block.
2. Exchange $X$ and $Z$. Compute $\bar b$.
3. At the left station jointly measure $Y_{L_1}Y_{L_j}$ for $j=2,\ldots,n$. Make the corresponding measurements at the right station. Each local observable is real symmetric, and the observables at each station commute. Multiplying the two stations' signs gives $c_1c_j$. The absolute value of $[1+\sum_{j=2}^n c_1c_j]/n$ equals $|\bar c|$ on every block.

A real signed implementation of setting 3 uses a fresh local pointer for each $j$, a balanced splitter on the pointer, a pointer-controlled $Y_1Y_j$ on the two local target rails, a second balanced splitter, and a pointer read. The controlled action is a two-rail signed permutation: $00\mapsto-11,\ 01\mapsto10,\ 10\mapsto01,\ 11\mapsto-00$. Its two pointer Kraus operators are $(I\pm Y_1Y_j)/2$. The resulting coarse measurements preserve the later commuting parities. Reading both fine Bell labels on every pair in sequence can disturb the shared first rail. The access assumption is a coherent local joint meter. [Earlier single-pair Bell analyzer](../../../check_finite_bias_composition.py)

## A directly testable inequality

Choose fixed thresholds $a,h$ with $h>0,\ 2a+h>1$. From the three settings measure
$$
\alpha=\Pr(\bar a<a)+\Pr(\bar b<a)+\Pr(|\bar c|<h),\qquad
m=\mathbb E\bar a+\mathbb E\bar b .
$$
Each graph-label string obeys
$$
1-\bar a-\bar b+\bar c=n^{-1}\sum_i(1-a_i)(1-b_i)\ge0.
$$
Thus $\bar a,\bar b\ge a$ and $|\bar c|\ge h$ force $\bar c\ge h$. The three failure probabilities, observed in separate settings, bound the probability of the union in the underlying joint law. On that union $\bar c\ge-1$. Consequently $\mathbb E\bar c\ge h-(1+h)\alpha$. The rank-one graph-Bell projector on each pair is $P_{+,i}=(I+A_i+B_i+C_i)/4$, giving
$$
\frac{1}{n}\sum_i\operatorname{tr}(\rho_i P_{+,i})
 \ \ge\ \frac{1+m+h-(1+h)\alpha}{4}.
$$
A separable pair has fidelity at most $1/2$ with a maximally entangled two-qubit vector, by its Schmidt coefficients and convexity. Therefore $m+h-(1+h)\alpha>1$ rules out every rival with all pair marginals separable. No independence of any pair of labels entered the inequality.

## Finite sufficiency throughout the open interval

The honest source supplies $n$ independent pairs with density $\rho(t)=(I+tA+tB+t^2 C)/4,\ \sqrt2-1<t\le1$. Put $c=t^2,\ \Delta=2t+c-1,\ \eta=\Delta/4,\ a=t-\eta,\ h=c-\eta$. Here $h>0$ because $4h=3t^2-2t+1>0$, and $2a+h=1+\Delta/4>1$. The A and B sample means each have mean $t$. The underlying C sample mean has mean $c$. Each of the three bad-event probabilities on the honest product source is at most $\exp(-n\eta^2/2)$ by the one-sided bounded-variable inequality, since each draw lies in $[-1,1]$ and $\{|\bar c|<h\}\subseteq\{\bar c<c-\eta\}$. Thus $m=2t$, and the measured score exceeds one for every integer
$$
 n>\frac{32}{\Delta^2}\log\frac{4(1+c)}{\Delta}.
$$
This bound uses concentration only to predict which honest sources witness a violation. The measured null inequality above still holds for any correlated source. [Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables*](https://doi.org/10.1080/01621459.1963.10500830)

For example, at $t=9/20$ the exact honest binomial distributions give $\alpha\in[0.01889527,0.01889528]$ at $n=8192$ and a certified average Bell fidelity above $0.51365940$. The same thresholds at $n=4096$ yield only $0.48474121$ as a lower bound. These are sufficient settings and copy budgets. The tracked event in setting 3 uses the whole interval $-h<\bar c<h$ and includes both orientations. Smaller blocks can exploit other real measurements. [Exact integer sums](check_many.py)

An independent upper bound uses the same three setting histograms. If a separable-marginal rival reproduces them, $E\bar c\le1-2t$ while $E|\bar c|\ge t^2$. Thus $\Pr(\bar c<0)\ge\Delta/2$. On that event $\bar a+\bar b+|\bar c|\le1$. For $\lambda>0$, apply the exponential Markov bound and then Hölder to the three factors with exponent 3. The observed marginal distributions of $\bar a,\bar b,|\bar c|$ equal the respective honest thermal histograms. For the third use $e^{-3\lambda|\bar c|}\le e^{-3\lambda\bar c}$ on the honest distribution. Hoeffding's bounded-variable moment bound on these three product-source histograms gives
$$
 \Pr(\bar a+\bar b+|\bar c|\le1)
 \le \exp[-\lambda\Delta+9\lambda^2/(2n)].
$$
Taking $\lambda=n\Delta/9$ shows that $n>18\log(2/\Delta)/\Delta^2$ suffices. The rival's three readouts may be arbitrarily dependent. Concentration is used only for the calculated histograms of the target product preparation. [Hoeffding, bounded random variables](https://doi.org/10.1080/01621459.1963.10500830)

## A correlated rival for every fixed copy count near the boundary

Let $t_0=\sqrt2-1$, let $t_0<t\le1/2$, and let $\tau=\rho(t)^{T_R}$ be the partial transpose on the right station. It changes the sign of $C$. With $\Delta=2t+t^2-1$ set
$$
q=\frac{\Delta}{(1-t)^2},\qquad
w=\frac{1+t^2}{1-t^2},\qquad
\lambda=\frac{\Delta}{2t^2},\qquad
\Omega_n=(1-\lambda)\rho(t)^{\otimes n}+\lambda\tau^{\otimes n}.
$$
The block trace is one. The second summand can have negative eigenvalues. Positivity of the complete block must therefore be checked. In the joint graph-Bell basis the per-copy eigenvalues and ratios are

| Label | $4\rho$ | $4\tau$ | $\tau/\rho$ |
|---|---:|---:|---:|
| $++$ | $(1+t)^2$ | $1+2t-t^2$ | in $(0,1)$ |
| $+-,-+$ | $1-t^2$ | $1+t^2$ | $w>1$ |
| $--$ | $(1-t)^2$ | $-\Delta$ | $-q$ |

Here $0<q\le1$. For any joint string the relative eigenvalue $\tau^{\otimes n}/\rho^{\otimes n}$ is the product of its local ratios. A negative product requires an odd number of $--$ labels, so its minimum is $-q w^{n-1}$, attained with one $--$ and $n-1$ mixed labels. Since $(1-\lambda)/\lambda=1/q$, the necessary and sufficient positivity condition for this construction is
$$
 \Omega_n\succeq0\quad\Longleftrightarrow\quad q^2w^{n-1}\le1.
$$
Every one-pair marginal has Bell weights $(1/2,t/2,t/2,1/2-t)$. To construct it explicitly, mix the equal-weight pairs of projectors $(P_++P_j)/2,\ j\ne+$, with mixing weights twice the respective $j$-weights. Each equal mixture shares just one signed product-Pauli stabilizer and is the uniform mixture of two product eigenstates of that stabilizer. This proves ordinary complex-qubit separability of every marginal.

Any full transcript of real station-local instruments and classical communication has an effect that is a sum of products of real symmetric station effects. Transposing all right-station indices fixes it. Moving that transpose across the trace shows identical probabilities on $\rho(t)^{\otimes n}$ and $\tau^{\otimes n}$, hence also on every positive $\Omega_n$. As $t\downarrow t_0$, $q\to0$ and $w$ stays finite. Thus each fixed $n$ admits such rivals for an interval above the true boundary. At $t=9/20$ the construction is positive through six copies and fails at seven. At $t=21/50$ it is positive through 17 and fails at 18. Failure of this particular rival leaves the optimal threshold undecided. [Exact sector checks](check_many.py)

Finally, the sign of an arbitrary unknown $YY$ remains inaccessible without an orientation resource. The real states $\omega_\pm=(I\pm YY)/4$ are partial transposes of one another and are both positive. For every $n$, total right transpose interchanges $\omega_\pm^{\otimes n}$. The successful thermal test exploits the measured A and B means, positivity of the joint Bell-label law, and the size of the hidden correlation.

## Replay

Run `python -B check_many.py` in this directory with standard Python. The checker enumerates short strings, verifies accessible-moment invariance, checks the extremal signed ratio and each marginal, and performs the two finite-binomial calculations with integers. It also certifies an instance of the exponential bound using a rational lower bound on the exponential. The analytic proofs above supply the general quantifiers.
