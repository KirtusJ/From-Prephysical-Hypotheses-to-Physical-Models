# A sufficient finite-region estimate for physical-time decay

Kirtus Justus · Scarlett Research · 22 December 2026

## Question and setting

Can the task of bounding **all** physical transfer energies from below be reduced to an estimate on regions of bounded physical diameter? The following sufficient condition uses conditional maximal correlation. An advantage over a test of a few Wilson loops is that the functions on each end of a region are arbitrary. The cost is a difficult estimate uniform over cutoffs and exterior fields.

Take the four-dimensional periodic hypercubic lattice of spacing $\alpha$, with $n\ell$ sites along each axis. Take even $n>2k+4$, integers $\ell\ge4$ and $k\ge2$. Assign a link to the site where its positive orientation starts, called its anchor. Use the Wilson law
$$
 d\pi=Z^{-1}\exp\left(\beta\sum_p\operatorname{Re}\operatorname{tr}(U_p)/N\right)\prod_e dU_e
$$
for a compact matrix gauge group in a fixed unitary representation of dimension $N$. The only properties used up to the transfer step are a strictly positive bounded density with bounded reciprocal at each finite cutoff and interaction range one in anchor sup distance. Constants on this density need not be uniform.

Let $E_B$ denote conditional expectation **given all links outside** anchor region $B$, and $Q_B=I-E_B$ on $L^2(\pi)$. These are orthogonal projections. In particular $\langle f,Q_B f\rangle$ is the expected conditional variance inside $B$. Operators on two regions more than one anchor unit apart commute by conditional independence. A product of their heat baths preserves the law.

Set $I_j=j\ell+\{0,\ldots,2\ell-3\}$ periodically. Use blocks $B_i=\prod_{r=1}^4 I_{i_r}$ with $i$ on the coarse torus of side $n$. A patch consists of $k^4$ blocks indexed by a translate of $\{0,\ldots,k-1\}^4$. Its union is a rectangle with sides $(k+1)\ell-2$.

## Local hypothesis

Within any such rectangle successively replace the first, second, third and fourth sides by one of their $k$ constituent intervals. At each stage where an axis is to be split, take two neighboring strips $B,C$ that span all the other current sides and occupy adjacent intervals on that axis. Their union $R=B\cup C$ has two exclusive ends of width $\ell$, separated by an overlap of width $\ell-2$.

Condition on all links outside $R$. Under this conditional law, take **maximal correlation** between the anchor sets $B\setminus C$ and $C\setminus B$. This means the supremum of the absolute covariance of functions on opposite ends with conditional variances at most one. Interior links in the overlap are integrated out. There is no constraint on their mutual coupling. The exterior condition includes all the necessary plaquette data.

**Hypothesis H.** For every such test, essentially every exterior condition, and every cutoff and volume under consideration, maximal correlation is at most $\rho<1/2$. The test concerns only finitely many shapes at fixed $k$. Holding $\alpha\ell$ fixed still lets the number of links in one test grow without bound. A bound on mean correlation or one fixed choice of end functions would be weaker.

**Conditional theorem.** Put
$$
 \lambda=(1-2\rho)^4,\qquad
 \delta_k=81-(3-2/k)^4,\qquad g=\lambda-\delta_k .
$$
If H holds and $g>0$, centered observables $f,h$ with temporal anchor separation $s$ in lattice units satisfy, for every integer $m\ge0$ with $8m\ell<s$,
$$
 |\langle f,h\rangle_\pi|\le
 2e^{-m\eta}\|f\|_2\|h\|_2,\qquad
 \eta=\operatorname{arcosh}(1+2g/80^2). \tag{1}
$$
For example, $\rho=1/4,\ k=4096$ give $g>0$, since $\delta_k<216/k<1/16$. This choice is for a sufficient implication. No feasibility claim about directly evaluating a patch of that size is made.

## 1. From two ends to a rectangular update

Under a fixed exterior of $R=B\cup C$, restrict to mean-zero functions of $R$. Here $E_B$ and $E_C$ are projections onto the centered functions of the two exclusive ends. By H, for such $u$ the vectors $E_Bu,E_Cu$ have absolute inner product at most $\rho\|E_Bu\|\|E_Cu\|$. Hence for $P=E_B+E_C$,
$$
 \|Pu\|^2\le(1+\rho)\langle u,Pu\rangle.
$$
It follows that $P\le(1+\rho)I$ there, so $Q_B+Q_C\ge(1-\rho)I$ on this centered subspace. Both $Q$'s vanish on the conditional constants. Spectral calculus and integration over the exterior give
$$
 Q_BQ_C+Q_CQ_B\ \ge\ -\rho(Q_B+Q_C).
$$

Take one of the rectangular splits above, writing $J$ for the current rectangle and $H_J$ for the sum of $Q$ over its $k$ strips. Nonadjacent strips are separated by at least three anchor steps, so their projection products are positive. Each strip has at most two neighbors. Therefore
$$
 H_J^2\ge (1-2\rho)H_J,\qquad H_J\ge (1-2\rho)Q_J.
$$
For the second inequality, the kernel of $H_J$ is exactly the functions of the exterior of $J$. Indeed, membership means being independent of the coordinates in each strip in the sense of measurability. Equivalence to finite product Haar measure makes the intersection of the exterior sigma algebras the exterior of the union, up to null sets. One can successively average out each strip under the product law to see this. The spectral inequality removes the interval $(0,1-2\rho)$ on its orthogonal complement.

Iterating the second inequality along all four axes gives, for every patch $P$ with union $J$,
$$
 H_P=\sum_{i\in P}Q_{B_i}\ge \lambda Q_J,\qquad H_P^2\ge\lambda H_P . \tag{2}
$$
This argument avoids postulating a joint coupling from separate marginal couplings.

## 2. From patches to arbitrary volume

Write $Q_i=Q_{B_i}$ and $H_{\rm all}=\sum_i Q_i$. Sum (2) over all patch origins and divide by $k^4$. A single projection has multiplicity one after division. A pair with coarse displacement $v$ has weight $a_v=\prod_r(1-|v_r|/k)_+$, using shortest periodic components. Thus
$$
 H_{\rm all}^2\ge\lambda H_{\rm all}
 +\sum_{i<j}(1-a_{j-i})(Q_iQ_j+Q_jQ_i).
$$
For $\|v\|_\infty>1$ the pair commutes and contributes a positive operator. For the other pairs use $(Q_i+Q_j)^2\ge0$, hence the anticommutator is bounded below by $-Q_i-Q_j$. The loss at each vertex is exactly the sum of $1-a_v$ over $\{-1,0,1\}^4$, with zero displacement contributing zero. It is $\delta_k$. We obtain
$$
 H_{\rm all}^2\ge gH_{\rm all},\qquad
 H_{\rm all}\ge g(I-\Pi)
$$
where $\Pi$ projects onto constants. The kernel identification again follows by equivalence to product measure. This gap belongs to an auxiliary update operator. Its conversion to a physical decay statement requires locality.

## 3. A localized averaging polynomial

Order a sweep of all the $E_{B_i}$ by even temporal coarse index first, then odd. The spatial order within each group is arbitrary. Denote the composition by $D$ and successive vectors by $u_j$, starting at $u_0=u$. Set $b_j=\|u_{j-1}-u_j\|$. Orthogonality gives $\sum_j b_j^2=\|u\|^2-\|Du\|^2$.

Immediately after its own update $Q_i u_j=0$ for the updated block $i$. A later commuting update cannot increase that norm. Any other later update can increase it by at most its $b_j$. There are at most 80 such neighbors per block, and each $b_j$ is used for at most 80 blocks. Cauchy–Schwarz gives
$$
 \sum_i\|Q_iDu\|^2\le 80^2(\|u\|^2-\|Du\|^2).
$$
For centered $u$, $Du$ is centered. Thus $K=D^*D$ has spectrum on the centered subspace in $[0,q]$ with $q=(1+g/80^2)^{-1}$. Also $K1=1$.

A half-sweep of one temporal parity enlarges the temporal support by at most $2\ell$ on each side. Indeed, an updated observable can only gain dependence on the one-step collar of a strip it meets. All blocks of one temporal index have the same time interval. Distinct intervals of that parity have disjoint one-step collars, so newly gained dependence cannot start a chain of new intervals within that half-sweep. This reasoning permits arbitrary spatial spread. It works in reverse order as well.

In $\langle f,K^j h\rangle$, each individual update leaves the inner product unchanged until the two supports meet. An update disjoint from the current right support acts trivially. If it meets that support but misses the left one, move it to the left by self-adjointness. The preceding radius bound ensures this alternative throughout $j\le m$ when $8m\ell<s$. Therefore $\langle f,p(K)h\rangle=\langle f,h\rangle$ for every polynomial of degree at most $m$ with $p(1)=1$.

Take $p(x)=T_m(2x/q-1)/T_m(2/q-1)$ with $T_m$ the Chebyshev polynomial of the first kind. On $[0,q]$ its absolute value is at most $1/\cosh(m\eta)\le2e^{-m\eta}$. This proves (1).

## 4. Order of limits and the physical spectrum

At **fixed** cutoff first pass to an infinite-volume limit along these tori. Equation (1) passes for continuous local functions by convergence on finite sets of links. For a reflected positive-time cylinder and a translate of the cylinder, subtract the vacuum part and apply (1). Their temporal support separation grows as the translation length minus a fixed support allowance. The unnormalized prefactor at this cutoff can depend on the cylinder and can be arbitrarily large.

Assume the standard positive-transfer representation in which the connected reflected correlation at step $j$ is $\int e^{-j\alpha E}\,d\mu(E)$ for a finite positive measure. A two-step transfer, if required, uses $2\alpha$ and the corresponding doubled translation throughout. Equation (1) excludes any mass below
$$
 M_\alpha=\eta/(8\alpha\ell).
$$
Indeed any mass on $[0,r]$ with $r<M_\alpha$ eventually violates the upper bound as $j$ tends to infinity at fixed $\alpha$. Thus for any two available separations $t_2\ge t_1$ the connected transfer correlations obey
$$
 0\le C_\alpha(t_2)\le e^{-M_\alpha(t_2-t_1)}C_\alpha(t_1).
$$
The original classical prefactor has disappeared. It would be unsafe to assume it was uniform before taking this step.

Suppose $\alpha\ell\le R_0<\infty$ and the correlations converge at positive physical times for a family giving a total set of centered states in a reconstructed continuum theory. Then the last inequality passes to the limit with $M=\eta/(8R_0)$. Apply the same spectral argument to each continuum state. A spectral projection that kills a total set vanishes. This gives a physical gap **conditional on H and the continuum construction with totality**. Only a single group and scaling sequence satisfying all premises would be covered at a time. The inequality also holds in a trivial theory, so it cannot supply nontriviality.

## Mathematical provenance

The patch-square method follows the line of Knabe finite-size criteria studied in [Lemm](https://arxiv.org/abs/1902.07141) and [Lemm and Xiang](https://arxiv.org/abs/2112.07756). The sweep estimate and polynomial acceleration use the detectability argument of [Anshu, Arad and Vidick](https://arxiv.org/abs/1602.01210). [Caputo and Parisi](https://arxiv.org/abs/2004.10574) provide context on spatial mixing and factorization for classical systems. The argument above works directly with conditional projections to specify which version is needed for these continuous link variables. No claim of originality is made for the underlying techniques.
