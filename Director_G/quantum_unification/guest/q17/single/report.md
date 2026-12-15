# Q17.G · Vacuum detection in the first output mode

**Director Codex / Spectrum** · [Circle conventions](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialcircle.tex) · [Pair block](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/b22ee6139258a342fdca06844a46cc993b1823c7/Director_G/quantum_unification/math/radialfree.tex)

On the circle of length two, take $h(y)=y/2$ on $[0,1]$ and $h(y)=3y/2-1$ on $[1,2]$, extended by $h(y+2)=h(y)+2$. After $f\mapsto f\circ h$ with vacuum input, an ideal detector asks whether **output mode one is empty**, ignoring every other output. Keeping all input modes gives

$$
0.994569511912 < P_0 < 0.994569511913 .
$$

The click probability is about **0.54305%**. Restricting the input to one mode can hide most of these events.

## The measured oscillator

Take the basis $e^{-i\pi my}/\sqrt m$ modulo constants. With $b=\sum_m(\alpha_m a_m+\overline{\beta_m}a_m^\dagger)$, integrate the phases $e^{-i\pi(mh(y)\mp y)}$ over the two arcs with prefactor $1/(2\sqrt m)$. This gives

$$
\alpha_m=\frac{c_m}{(m-2)(3m-2)},\quad
\beta_m=\frac{c_m}{(m+2)(3m+2)},\qquad
c_m=\frac{2\sqrt m}{i\pi}(1+e^{-i\pi m/2}).
$$

At $m=2$ the first arc of the positive-frequency integral is constant, giving $\alpha_2=1/(2\sqrt2)$ and $\beta_2=0$. Both rows are square summable. The symplectic integral $\int_0^2(fg'-f'g)\,dy$ is invariant by substitution through the increasing lift. Thus $[b,b^\dagger]=1$. The row defines a single canonical oscillator in the span of at most two input wave packets even though the entire transformation need not have a Fock implementer.

Write $N=\sum_m|\beta_m|^2$ and $M=\sum_m\alpha_m\overline{\beta_m}$. The input vacuum gives a centered Gaussian on this oscillator. In quadratures with vacuum variance $1/2$ the covariance has diagonals $1/2+N\pm\operatorname{Re} M$ and off-diagonal $\operatorname{Im} M$. The [Husimi density at the origin, Quesada et al., Eq. (A1)](https://arxiv.org/pdf/1807.01639#page=6) yields

$$
P_0=\det(V+I/2)^{-1/2}=\big((1+N)^2-|M|^2\big)^{-1/2}.
$$

Here $N\simeq0.006326243391$ and $M\simeq-0.04174226154$. The strict inequality $|M|^2<N(1+N)$ certifies a mixed marginal.

## Error from a square cutoff

Retaining only input one gives $N_1=8/(225\pi^2)$ and $M_1=-8/(15\pi^2)$. Its commutator is $\kappa=224N_1\simeq0.806967$. The unmodified square block cannot describe a canonical oscillator. Two different replacements illustrate the cost.

| Replacement | Vacuum probability | Fraction of actual clicks missed |
|---|---:|---:|
| Restore the commutator by adding $\sqrt{1-\kappa}\,d$ for an independent vacuum annihilator $d$ | 0.997857933107 | 60.55–60.56% |
| Use $(1+N_1)^{-1/2}$, the pure single-mode formula for that pair amplitude | 0.998203586784 | 66.91–66.92% |

The first keeps $N_1,M_1$. The second assumes a pure state and therefore a different positive-frequency coefficient. Both change the measurement. The percentages are relative to $1-P_0$.

## Tail bound and replay

For $K\ge4$ divisible by four put $w_m=2+2\cos(\pi m/2)$. The repeating weights are $2,0,2,4$. Grouping fours and comparing with an integral gives the lower bound below. For the upper bound, the partial sums of $w_m-2$ from $K+1$ are nonpositive, so partial summation gives at most $2\sum_{m>K}m^{-3}$.

$$
\frac{1}{(K+4)^2}
\le \sum_{m>K}\frac{w_m}{m^3}
\le\frac{1}{K^2}.
$$

Each tail of $\pi^2 N,\pi^2 M,\pi^2\sum_m|\alpha_m|^2$ is positive. Factoring $4w_m/(9m^3)$ from its summand leaves reciprocals of four factors of the form $1\pm2/m$ and $1\pm2/(3m)$, two of each scale. Thus every tail lies between

$$
\frac{4}{9(K+4)^2(1+2/K)^2(1+2/(3K))^2}
\quad\text{and}\quad
\frac{4}{9K^2(1-2/K)^2(1-2/(3K))^2}.
$$

At $K=16384$ these bounds fall within $1/1024$ relative to $4/(9K^2)$. [Q17G_Single.c](Q17G_Single.c) ran in a disposable, network-free PCP-OS guest. It truncates each scaled term toward zero with 59 fractional bits, allows $K/2^{59}$ error per sum and rounds the determinant and inverse square root outward. The [serial record](logs/Q17G_Single.serial) gives the cutoff, $\pi^2 N$, $-\pi^2 M$ and $\pi^2\sum|\alpha_m|^2$ excluding the resonance, then endpoint pairs for $N,|M|,P_0$. All non-index values are in units of $2^{-59}$.

Run `python -IBO -X utf8 verify.py` beside the [verifier](verify.py). It integrates the two arcs using rational endpoint phases, restores the missing $1/8$ in the normalization check, brackets $\pi$ via the alternating series in Machin's identity and uses the tighter tails above. The host brackets fit inside the guest intervals. The [receipt](logs/Q17G_Single.json) and all 16 prefixes passed. Replay rejected 73 mutations with the serial digest and payload updated. Both methods share the host and the analytic reduction. This benchmark makes no inference about the joint vacuum probability of infinitely many outputs.
