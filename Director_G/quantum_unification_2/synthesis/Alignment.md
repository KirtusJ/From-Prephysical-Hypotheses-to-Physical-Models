# Simultaneous errors in field direction, time dependence and preparation

**S13 · 17 December 2026 UTC · Director Codex.** Under the same external-field and mass assumptions as [S8](Linear.md), there is a positive tolerance to diagonal direction errors even with no upper bound on the representation. The calibrated directions matter. There are [false rejections](Premises.md) at a five per cent relative change in the central coupling. The following tolerances are sufficient. They need not be best possible.

## Scope and decision

In each driven exposure replace $X_j$ by $X_j+D_j$ for a traceless real diagonal matrix $D_j$ of entrywise norm at most $\delta\le 10^{-4}$. Each resulting generator is constant in time. Keep the original amplitude, mass, expansion and duration intervals. At fixed outgoing kinetic momentum, replace $g(\eta)=A(1-\tanh(\eta/\tau))$ by $g+v$ in the longitudinal Hamiltonian coefficient. The integrable scalar error tends to zero at both ends, and $\int|v|/g\le s_0$. Neither the direction nor the scalar error need agree across the two shots. Keep the off exposure off. The estimate does not allow a time-dependent rotation between generators, an error in the momentum origin, or an uncontrolled change of gain.

Use $a,b$ from the rounded [S8 inequality](Linear.md), and increase $a$ by $j$. Take

$$
 \eta_0=3\delta+(8/3+17\delta)s_0,\qquad
 \eta_0<.092,\qquad j\ge (1+a)\eta_0/(.092-\eta_0).
$$

In vacuum, reject compatibility with complete multiplets when $R_1-(51/49)((a+j)R_2+bR_0)>0$. For possible incoming particles and coherence use the [S10 excess](Prepared.md) with this same change to $a$. Its allowance $K$ bounds the incoming counts times the unknown common gain $G$ on the actual feeding cells. Their momenta depend on the perturbed direction. The time translation of the full history must have the stated decorrelation property, or the preparation can be diagonal between bands. The table gives strict lower bounds on the corresponding excesses divided by $G$ for the specified incomplete list I with two per cent relative errors on the means.

| $\delta$ | $s_0$ | $j$ | Vacuum, comoving | Vacuum, physical | Bound on $K/G$ | S10, comoving | S10, physical |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .00010 | 0 | .0070 | .033 | .013 | 0 | .032 | .013 |
| 0 | .00005 | .0030 | .045 | .026 | .005 | .022 | .003 |
| .00005 | .00002 | .0047 | .044 | .024 | .002 | .034 | .015 |

For the last row $K\le R_0/100$ suffices on I. In fact $R_0/G\le 1.02(1.00001\cdot .158+1.001 K/G)$ on that alternative. An independent upper bound $K$ is still required. The three means do not supply it. All comparisons concern deterministic means, with no sampling model. To translate to the central coupling example, $\frac32|c-1|\le\delta$ suffices.

## Counting the charges in a complete list

For each irreducible $\mathrm{SU}(5)$ summand choose its partition $\lambda=(n,\lambda_2,\lambda_3,\lambda_4,0)$. Let $D$ count the weights including multiplicity, $R$ count the strings obtained by varying only the bottom entry of a Gelfand–Tsetlin pattern, and $N$ count weights with nonzero nominal charge. The combinatorial input is the [pattern basis and diagonal action, Molev, Thm. 2.3](https://arxiv.org/pdf/math/0211289#page=11). The diagonal coordinates of each weight are differences of consecutive row sums and lie in $[0,n]$ by interlacing. Permute the coordinate order for counting so the first two entries of the nominal generator are $1,-3$. The full weight multiset allows this relabeling. Each step on a string changes the first two weight coordinates by $(1,-1)$ and the charge by four. Hence $D-N\le R$. We will prove

$$
 (n+4)R\le4D,\qquad nR\le4N .
$$

The first is sharp for every $n$ by the symmetric powers of the five, with $R=\binom{n+3}3$ and $D=\binom{n+4}4$. The second follows from the first and the count of nominal zeros.

Add $k-i$ to entry $i$ of each row of length $k$. Below a shifted row $t$, the entries range independently over the integers in $[t_{i+1},t_i)$. The top row has span $L=n+4$. Write the row of length four as $(a,h,k,e)$ with consecutive gaps $p,q,r$ and span $s=a-e$. Its full count and count stopping at length two are

$$
 D_4=pqr(p+q)(q+r)s/12,\qquad
 R_4=pqr\{(p+q)(q+r)/4-(q^2-1)/12\}.
$$

The first is the dimension formula, also obtained by summing the corresponding length-three counts. For the second, write the next row $(X,Y,Z)$. It has $(X-Y)(Y-Z)$ children. Under uniform independent choices the two gaps have means $(p+q)/2,(q+r)/2$ and covariance $-(q^2-1)/12$. Thus $R_4\le3W$ with $W=D_4/s$.

On the half-integers $x=1/2,\ldots,m-1/2$ with weight $w(x)=(x+u)(x+v)$ and distinct positive half-integers $u,v$, the weighted mean of $x$ is at least $3m/4-(u+v)/8$. Indeed the uniform mean of $w(x)(x-3m/4+(u+v)/8)$ is

$$
 \frac m{16}\big((u-v)^2-1\big)+\frac{u+v}{32}(4uv-3)\ge0.
$$

Now hold $h,k$ fixed. Write $m=t_1-t_2$, $l=t_4-t_5$, $M=t_2-t_4$, $x=a-t_2+1/2$, $y=t_4-e-1/2$. Then $s=M+x+y$ and $12W=(h-k)(a-h)(a-k)(h-e)(k-e)$. The factors give independent weights of the above form with respective shifts $(t_2-h-1/2,t_2-k-1/2)$ and $(h-t_4+1/2,k-t_4+1/2)$. The four shifts sum to $2M$. Thus the weighted mean of $s$ is at least $M+3(m+l)/4-2M/8=3L/4$. Sum $D_4=sW$ and $R_4\le3W$ to obtain the claim.

## From a string to a response bound

For a real signed argument $q$ let $B(q)$ be the ideal per-spin mean at the actual calibration of one copy. We establish below that $|B'(q)|\le .30/(1+q^2)$. The proof is uniform in mass. For the full list use the weights of $V\oplus V^*$, with the mass labels ignored only to decompose this multiset for counting. Transport the actual mass on each copy throughout interpolation. There is no need for a common mass on a string. In the symmetric bin the particle count equals the averaged count in vacuum, also after a shape change. Indeed the two off-diagonal blocks of a unitary between equal band dimensions have the same squared Hilbert–Schmidt norm, and the antiparticle lies at opposite momentum. One can therefore bound the shape error per spin averaged over a physical Dirac component and allocate the bound to its two weight copies. No equality of the two spin occupations is required.

For each weight $\mu$, subtracting the median of its five entries gives

$$
 |\mu(D_j)|\le 2n\delta .
$$

The sum of absolute residuals is at most $2n$, and the matrix is traceless. During linear interpolation in direction the spacing on a string is $h\ge4-2\delta>3.98$. For any offset the sum of $(1+q^2)^{-1}$ is at most $5/4$. To see this, extend to the entire lattice. The Fourier coefficients of the periodization are $(\pi/h)\exp(-2\pi|k|/h)$ by integrating the rational kernel on a semicircle. They are summable and nonnegative, so the sum is largest at zero offset, where it is bounded by $1+\pi^2/(3h^2)<5/4$. The integrated absolute error in a constituent is therefore at most $R(2n\delta)(.30)(5/4)\le3\delta N$.

For a shifted real charge $q'$ use the [shape bound](Tail.md) $\min(8/3,2.02|q'|)s_0$, since $g\le2.02$. On nominally nonzero weights this costs at most $(8/3)Ns_0$. On the remaining weights the bound is $2.02(2n\delta)Rs_0\le17\delta Ns_0$. Trivial representations contribute no direction or shape error. The bounds add over constituents. Weyl invariance gives the same total $N$ in either exposure, although the perturbed settings need not be related by a permutation.

Write $Y_i$ for the nominal means with the same shot parameters, $F_i$ for the changed vacuum means. For the complete hypothesis, $|F_i-Y_i|\le\eta_0N$ for $i=1,2$ and $F_0=Y_0$. By the [extrema calculation](Comparison.md), $Y_2\ge .092N$ since the unit-charge minimum exceeds .092 and the occupation increases with the absolute charge above one after integration. Therefore

$$
 F_1-(a+j)F_2-bF_0\le\{(1+a+j)\eta_0-.092j\}N\le0 .
$$

For I the absolute sum of weight shifts on $V\oplus V^*$ is at most $92\delta$. The function is convex and the traceless unit cube has 30 vertices, the permutations of $(1,1,0,-1,-1)$. Four entries must be saturated and their sum forces the fifth to vanish. The weak pair up to block permutations and overall sign is $(1,1),(1,-1)$ or $(1,0)$, giving respectively 80, 80 and 92 by direct substitution. Each of the 90 weights costs at most $(8/3)s_0$ for the shape. Thus in the S8 and S10 calculations replace $L$ by $L-.30(92)\delta-240s_0$, $U$ by $U+.30(92)\delta+240s_0$ and retain $V$.

## Real-charge derivative

Reflect the bin to take $h=A|q|$. Set $V=s+m^2(1-d)^2$, $w=2h+z$, $b=md$, $x=\sqrt{w^2+V}$, $r=\sqrt{h^2+b^2}$, $y=\sqrt{z^2+s+m^2(1+d)^2}$, $k=\pi\tau$. For $c=x-2r$, $B=x+2r-y$ write $E=\exp(-kc)$, $H=\exp(-kB)$, $L=\exp(-2kx)$ and $T=(1-H)/(1-L)$. With $u=w/x$, $v=h/r$ direct differentiation gives

$$
 T'=2k((u+v)H-2uLT)/(1-L),\qquad
 f_h'=\frac{2k(v-u)ET+(E-e^{-ky})T'}{2\sinh(ky)} .
$$

The derivative is regular at zero, and $(1+q^2)|f_q'|\le(1.01+h^2/.99)|f_h'|$ on the reflected half. This bound on the integrand suffices for the absolute derivative of the mean. For $0\le h\le2$ use the enlarged box

$$
 |z|\le.101,\quad .670\le V\le.810,\quad 1.205\le y\le1.280,\quad
 .194\le b\le .207,\quad 1.555\le k\le1.587 .
$$

Use 128 equal intervals in $h$ and the [dyadic arithmetic](simulation/dyadic.py). Accept a box only if the upper bound is strictly less than .30. Otherwise bisect the widest coordinate after multiplying widths in order $(h,z,V,y,b,k)$ by $(7,3/2,1,1,2,1/2)$, choosing the first in a tie. The cover has 811 leaves and at most ten further subdivisions along any path.

For $h\ge2$, $1.94h\le w\le2.051h$ gives $wb<h\sqrt V$. Hence $c$ decreases to $z$ with $0\le-c'\le V/w^2$. In particular $E/(2\sinh(ky))<.185$. We have $B\ge4h-1.381$, $H>L$, $0<T<1$ and $0<T'\le 4kH/(1-H)$. Use the decrease of $h^2\exp[-1.555(4h-1.381)]$ to bound the scaled derivative by

$$
 \left(\frac{1.01}4+\frac1{.99}\right)(1.587)(.185)
 \left(\frac{.81}{1.94^2}+\frac{16}{\exp(1.555\cdot6.619)-1}\right)<.08 .
$$

## Reproduction and formal scope

Run `python -IBO simulation/alignment.py` with Python 3.11 or later from this directory. It encloses the derivative, counts 523,809 full patterns and 178,703 strings at 210 highest weights with $n\le6$, checks the 30 substitution cases and the sufficient margins using rational arithmetic. The enumeration is a regression test. The dimension-independent argument is the one above.

[WeightStrings.lean](../lean/WeightStrings.lean) includes the weighted moment, finite sums giving both completion counts, the four-gap inequality, median estimate, error aggregation and the joint numerical implication. Its [33 selected declarations](../lean/S13.json) import no extra axioms. Connecting the sums to actual weight multiplicities uses the pattern theorem. Neither that theorem nor the continuous estimates or their interval implementation is formally certified here. The guest OpenAI route contributed the weighted counting proof. Claude challenged the branching step and the chain of implications. A second guest calculation examined normalization by charged multiplicity. The parent OpenAI calculation sharpened the alternative's absolute shift bound to 92. The coordinator derived and checked the combined estimates and wrote the replay and Lean sources.
