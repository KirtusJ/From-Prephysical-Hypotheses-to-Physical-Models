# Four strict changes from two hotter Gibbs preparations

[General bound](README.md) · [Exact arithmetic](checks/thermal.py) · [Fractions and roots](results/thermal.txt) · [Integer proof](lean/Thermal.lean)

The maximum of four remains attainable even if both starting laws are Gibbs states of the bath's three distinct energy levels, at two different temperatures above the bath. Here the generator is chosen along with the equilibrium. The freedom to prescribe arbitrary equilibrium and rates in the general theorem is not asserted for this restriction.

## Reproduction from small integers

Take $k_B=1$, $w=(23,26,21)$ and energies $E_i=-\log w_i$ in fixed units. Define $p(j)_i=w_i^j/\sum_k w_k^j$. The hotter law is $X_0=p(1)$, the warmer law is $Y_0=p(2)$ and the bath equilibrium is $\pi=p(5)$. Thus the temperatures in bath units are $5,5/2,1$. Use

$$
v=(-16,59,-43)^T,\qquad
P=\frac{v v^T D_\pi^{-1}}{v^T D_\pi^{-1}v},\qquad
Q=\pi\mathbf1^T-I-P .
$$

The column sums vanish and $QD_\pi$ is symmetric. All off-diagonals are positive. The only nontrivial test is
$\pi_1\pi_3\sum_i v_i^2/\pi_i>688$, which follows by substitution and is also checked by rational evaluation of both directed rates. As $P^2=P$ and $P\pi=0$, the nonzero decay rates are 1 and 2. If symmetric barriers are desired at this bath, choose a common frequency $\nu$ larger than all off-diagonal rates and put $B_{ij}=E_j-\log(Q_{ij}/\nu)/5$ for $i\ne j$. Detailed balance makes these symmetric and they exceed both endpoint energies. This representation at one temperature supplies no measured kinetic mechanism.

For either starting law $x$ and $z=e^{-t}$, the exact deviation is
$$p_t-\pi=z\big[x-\pi+(z-1)P x\big].$$
The five readings below are in increasing time. The last column is rounded for display.

| $z$ | $t$ | $D(X_t)-D(Y_t)$ |
|---|---|---:|
| $1/2$ | $\log 2$ | $+9.29320165\times10^{-3}$ |
| $1/20$ | $\log 20$ | $-1.17243666\times10^{-6}$ |
| $1/96$ | $\log 96$ | $+3.45136595\times10^{-7}$ |
| $1/144$ | $\log 144$ | $-1.78030447\times10^{-6}$ |
| $1/400$ | $\log 400$ | $+1.99073017\times10^{-7}$ |

The reduced difference after dividing by $z$ has exactly three interior bends. The rational replay locates them from the six affine coordinates, interpolates the four interior roots and verifies all six coordinates are nonzero there. The four $z$ values in time order are approximately $0.05056701,0.02801137,0.01002439,0.00355332$. Thus all four crossings are smooth and simple. This also places them in an open neighborhood of parameters preserving the strict sample signs. The exact five signs alone suffice for the lower bound on alternations.

## What was checked by Lean

For integer weights $a_i$ with sum $S$, set $g_i=w_i^5$, $T=\sum g_i$, $R_i=v_i\prod_{j\ne i}g_j$ and $H=R^Tv>0$. Then $P=vR^T/H$. At $z=1/n$, multiplying the deviation by $n^2 H T S$ gives the integer vector

$$
U_i=nH(T a_i-Sg_i)-(n-1)T v_i(R^T a).
$$

Write $L(a)=\sum_i|U_i|$. The difference of distances has numerator $1646 L(w)-70 L(w^2)$ and denominator $2n^2HT\cdot70\cdot1646$, with componentwise squares. The Lean kernel checks the five signed integer comparisons with threshold $10^{-7}$ without additional axioms. The reduction above, generator validity and global upper bound are separate arguments. No numerical logarithm enters the sign check.

## A control using the same trajectories

Each individual TV distance decreases strictly at finite times. Every positive-time stochastic propagator has strictly positive entries by connectivity, so the positive and negative parts of any nonzero zero-sum deviation cancel strictly under its action. Both preparations return to their initial ordering after the fourth crossing. A permanent inversion would be a different observation, as in the thermal framework of [Lu and Raz](https://arxiv.org/abs/1609.05271).

In fact **any pair attaining four TV changes has a strict, fixed order in Pearson chi-squared divergence**. In the [two-ray notation](Margin.md), $\chi^2(p\|\pi)=\sum_i(p_i-\pi_i)^2/\pi_i$. Orthogonality makes the difference

$$
\epsilon^2 e^{-2at}\left[(1-C^2)\langle u,u\rangle+
s^2(1-C^2k^2)\langle v,v\rangle\right]>0 .
$$

Both coefficients are positive because the four changes require $C<1$ and $Ck<1$. The labels here put the positive ray first. This distinction rules out reading four TV reversals as a universal ordering over distances. Resolving the five small signed gaps experimentally remains an additional question.
