# A rank criterion at one positive scale and its finite-dimensional limitation

## Question and result

Can all comparisons between widely separated scales be replaced by local data? Fix one scale $a>0$. For a smooth real function $f$ on the positive axis define the $n$ by $n$ real symmetric matrix
$$
 M_n(f,a)_{ij}=(-a)^{i+j} f^{(i+j)}(a),\qquad 0\le i,j<n .
$$
Write $e_0$ for the first coordinate vector. These are ordinary derivatives times powers of $-a$. Iterating $-a\,d/da$ would give a different matrix. Use $P$, $\mathcal E$, $r$ and $m$ as in [the height comparison](Energy.md).

**Proposition 1.** For every rational elliptic curve, $r=m$ if and only if at this one scale there is a **single** constant $c>0$ such that
$$
                  M_n(P,a)\succeq c e_0e_0^\top
                      \quad\text{for every } n\ge1.
$$
When such a constant exists the greatest one equals $\lim_{T\to\infty}P(T)$. The same criterion applies to $B_q(T)=T^q\mathcal E(T)$ for any proposed order $q\ge0$ integral. It tests $q=m$ and the greatest constant in that case is $b_q=2^q q!A_q^2$.

The first version contains the full height sum. The second can be used with an independently proved point rank. The universal quantifier remains the hard part. Separate positive constants $c_n$ with infimum zero need not suffice.

**Proposition 2.** For 234446.a1 the second test with $q=4$ succeeds with the same $c=182292864$ whenever
$$
                           an\le5\cdot10^{60}.
$$
The first test succeeds on that range with $c$ multiplied by $t_E^2/R$. Both statements also hold for controlled analytic alternatives of order **two**, with the original rank-four lattice. The bound is a proof for a family of quadratic forms. No matrix of astronomical size was allocated.

## Proof of Proposition 1

Both functions extend holomorphically to $\Re T>0$. This follows from the normally convergent expansion $\mathcal E(T)=\sum b_j T^{-j}$ and the theta transformation. The integral majorant with $2|tu|\le t^2+u^2$ works uniformly on compact subsets. On the positive ray either function is $T^d W(T)$ with $d=r-m$ or $q-m$, and $W$ nonincreasing with finite strictly positive limit.

When $d=0$, each term in $W$ is a nonnegative multiple of $T^{-l} e^{-\lambda T}$, $l$ a nonnegative integer and $\lambda\ge0$. For $l>0$ use
$$
 T^{-l}=\int_0^\infty \frac{x^{l-1}}{(l-1)!}e^{-Tx}\,dx.
$$
For $l=0$ use a unit atom at zero. The exponential translates the measure by $\lambda$. Termwise differentiation is justified by absolute convergence at $a/2$ and exponential decay of polynomially weighted terms at $a$. Thus these matrices integrate squares of polynomials in $ax$ against a positive measure weighted by $e^{-ax}$. The atom at zero is precisely the limiting constant. Subtracting it leaves a positive semidefinite matrix of every order.

For the converse let $f$ be the tested function minus $c$. The given condition makes the functional $L_a(x^k)=(-1)^k f^{(k)}(a)$ nonnegative on every square. The powers $a^k$ are just an invertible diagonal change of basis. If $|b-a|<a$ and $p$ is a fixed real polynomial, apply this to
$$
 p(x)^2\left[\sum_{j=0}^N \frac{(-(b-a)x/2)^j}{j!}\right]^2.
$$
The limit is $L_b(p^2)$. Indeed for each monomial $x^k$ Cauchy's estimate on a circle of radius $|b-a|<R_0<a$ bounds the absolute sum over the two series indices by a constant times
$$
 \sum_{l\ge0}\frac{(k+l)!}{l!\,R_0^k}
                 \left(\frac{|b-a|}{R_0}\right)^l <\infty .
$$
Summing by diagonals gives the Taylor series at $b$. A finite chain of these steps reaches every positive scale. This is where positivity of **all** matrix sizes enters.

In particular $f\ge0$. A zero forces the entire first row there to vanish by all the two by two principal minors. Analyticity would make $f$ identically zero. Otherwise $f>0$ and $ff''-(f')^2\ge0$, so $\log f$ is convex. A strictly positive slope anywhere would imply at least exponential growth on a ray. Polynomial growth excludes this, hence the tested function is nonincreasing and at least $c$. Its asymptotics force $d=0$ and $c\le\lim W$. This proves the equivalence and sharpness.

The argument uses classical exponential convexity and moment ideas. Compare [positive definiteness and integral representations](https://arxiv.org/abs/1801.09537). The propagation argument above supplies the local step directly. No claim of priority is made for that method.

## Proof of Proposition 2

The [fixed-point bounds](Sampling.md) and [polynomial record](records/spectrum.json) give
$$
 |A_2|<2.6\cdot10^{-117},\qquad 689<A_4<690,\qquad A_6>860 .
$$
With $A_0=0$ and even parity,
$$
 B_4(T)=8A_2^2T^2+384A_4^2+46080A_6^2T^{-2}
              +\sum_{j\ge8} b_j T^{4-j}.
$$
Keep $384\cdot689^2$ from the constant term. All terms beyond the displayed three contribute nonnegative quadratic forms. For $p$ of degree below $n$ write $u=p(0)$, $v=p'(0)$, $w=p''(0)$ and $\|p\|^2=\int_0^\infty p(x)^2 x e^{-x}\,dx$. At scale $a$ the form of $T^{-2}$ is $a^{-2}\|p\|^2$. The form of $T^2$ is $a^2$ times
$$
 u^2-4uv+2v^2+2uw=2(v-u)^2-u^2+2uw .
$$
For example, $p(x)=1+x$ gives $-1$ for this last expression. The term individually can therefore have the wrong sign.

Use the [Laguerre orthogonality with parameter one](https://dlmf.nist.gov/18.3) and [explicit coefficients](https://dlmf.nist.gov/18.5). The polynomial $L_j^{(1)}$ has squared norm $j+1$ and derivative of order $k$ at zero $(-1)^k \binom{j+1}{k+1}$. By Cauchy–Schwarz, using $\sum_{j<n}(j+1)\le n^2$ and $\binom{j+1}{3}\le(j+1)n^2/6$,
$$
 |u|\le n\|p\|,\qquad |w|\le n^3\|p\|/6 .
$$
For $n\ge2$, $n^2+n^4/3\le n^4$. Completing the square now bounds the signed form below by $-n^4\|p\|^2$ before scaling. At $n=1$ the form is nonnegative directly. It suffices that
$$
 46080\cdot860^2 > 8(2.6\cdot10^{-117})^2(an)^4 .
$$
The difference is at least **280768000** over the stated range. This proves the second test. In the first version the dual theta factors give a sum of exponentials, including the constant one. Multiplying by $e^{-\lambda T}$ replaces $p(x)$ by $p(x+a\lambda)$ and multiplies the form by $e^{-a\lambda}$. The degree is unchanged. Keep the unshifted constant and discard the nonnegative translated contributions.

For the [movable-pair controls](Rigidity.md) take any $0<|\lambda|\le10^{-120}$ with $\lambda\ne\xi$ in that construction, unrelated to the translation parameter above. Since $|\xi|<4\cdot10^{-120}$, the altered quadratic coefficient is bounded by $10^{-120}(690+2\cdot10^6|\xi|/(1-|\xi|))$. The changes in the fourth and sixth coefficients are below $0.1$, for which the polynomial record has sufficient margin. Controls of either sign therefore pass exactly the same test. They have order two and fail the normalized Dirichlet condition. This proves the finite limitation within the larger analytic class.

[Exact rational comparisons and 256 Gram entries](checks/hankel.py) · [Record](records/hankel.json) · [Lean verification of the one-sided inequality and numerical margin](lean/Hankel.lean)

**Interpretation.** A proof using all matrix sizes would have to establish a uniform arithmetic lower bound on their quadratic forms. This result explains why increasingly large tests can still miss a wrong central multiplicity. It does not demonstrate failure of a genuine elliptic curve or give a lower bound on the effort of every possible decision method.

## A two-sided estimate of the first failure dimension

This sharper statement concerns the **bare** matrix $M_n(B_4,1)$ at unit scale. Write
$$
 A=8A_2^2,\qquad B=384 A_4^2,\qquad D=46080A_6^2,\qquad c=384\cdot689^2 .
$$
The numerals on $A_j$ always denote Taylor coefficients. In the controlled family let $n_*$ be the first dimension where $M_n(B_4,1)-c e_0e_0^\top$ fails to be positive semidefinite. For changes with $|\lambda|\downarrow0$ and $\lambda\ne0,\xi$,
$$
 n_*=\Theta(A^{-1/3})=\Theta(|\lambda|^{-2/3}).
$$
Here $\Theta$ denotes two-sided asymptotic bounds. All constants can be chosen uniformly in this family. The assertion concerns only this matrix test for these analytic controls.

**Lower bound.** Retain the positive mass $B-c$ instead of discarding it. The form after subtraction is bounded below by
$$
 (B-c-A)u^2-\tfrac13 A n^3 |u|\,\|p\|+D\|p\|^2.
$$
It is nonnegative if $B>c+A$ and $A^2 n^6\le36(B-c-A)D$. With $A_4>689.1$ for the original and the controls, this proves positivity through $n=10^{80}$ for all the curves and controls under consideration here at conductor 234446. The margin above $689.1$ follows already from $A_4>689.23$ before perturbation and a change below $0.1$. Positive translation extends this lower bound to the height version.

**Upper bound.** The tail with $j\ge6$ has a density bounded by $C x e^{-x/2}$ at scale one, with $C=10^{206}$ sufficient. Indeed, write $l=j-4\ge2$. The gamma density $e^{-x}x^{l-1}/(l-1)!$ is at most $2^{l-2} x e^{-x/2}$ by the exponential series. The sum of the weighted coefficients is at most $\mathcal E(1/2)$. This is bounded by
$$
 \left(\int_{\mathbb R}|h(t)|e^{2t^2}\,dt\right)^2
$$
by $4|tu|\le2t^2+2u^2$. The [kernel bound](Rigidity.md) gives $|h(t)|\le14000 e^t\exp(-e^t/80)$ for $t\ge0$ including the controls. Use $2t^2\le200+e^t/160$, immediate through 10 and thereafter by differentiation. The integral is below $2\cdot14000\cdot160\cdot 3^{200}<10^{103}$.

For positive integer $J$ put
$$
 U_j(x)=L_j^{(1)}(x/2)/(j+1),\qquad
 V_J=J^{-1}\sum_{j=J}^{2J-1}(2U_j-U_{2j}).
$$
Then $V_J(0)=1$, $V_J'(0)=0$ and $V_J''(0)$ is the average of $-j^2/12$, between $-J^2/3$ and $-J^2/12$. The two index sets are disjoint. Orthogonality for $xe^{-x/2}$ gives squared norm
$$
 J^{-2}\sum_{j=J}^{2J-1}\left(\frac{16}{j+1}+\frac4{2j+1}\right)<18/J^2.
$$
For $0<e<1$ use $p=V_{4J}-(1-e)V_J$. Its degree is below $16J$, $u=e$, $v=0$, $w\le-J^2$. The squared norm with this new weight is below $39/J^2$ by the squared triangle inequality. The full quadratic form **even before subtraction** is at most
$$
 (A+B)e^2-2AeJ^2+39C/J^2.
$$
Taking $e=AJ^2/(A+B)$ makes this negative if $A^2J^6>39C(A+B)$ and $e<1$. Choosing $J$ just above a sufficiently large fixed multiple of $A^{-1/3}$ works for all sufficiently small $A>0$, since $B$ stays bounded above and away from zero and $e=O(A^{1/3})$. Also $A$ is a positive constant times $\lambda^2$ by division of the original transform. This proves the growth rate.

For example, take $\tfrac12\cdot10^{-120}\le|\lambda|\le10^{-120}$ excluding an unchanged pair. Here $A\ge8(688\cdot10^{-120}/2)^2$ and $B<384\cdot691^2$. The [integer checks](checks/hankel.py) verify that $J=10^{115}$ suffices. Thus the local test passes through $10^{80}$ yet must fail by $16\cdot10^{115}$. These loose constants quantify an obstruction. They are neither practical matrix sizes nor the number of operations performed. The upper estimate does not transfer to the product with the height sum by the positive translation argument.

The [two further algebraic checks](lean/Hankel.lean) are named `mass_lower` and `trial_negative`. The first multiplies the lower bound by three and completes a square with $P=B-c-A$ and $K=A n^3$. The second checks the sign after multiplication by $J^2$, under the relation $(A+B)e=AJ^2$ and the strict comparison with $39C(A+B)$. The analytic bounds on the polynomials and on the measure are hypotheses supplied by the argument above.
