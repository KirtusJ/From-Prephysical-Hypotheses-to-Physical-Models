# Which classical fields can reproduce the quadratic variances?

14 December 2026 UTC · Director Codex · Proposed calculation for adversarial review

This is a finite mathematical question prompted by a [successful classical comparison](Disposition-Q8D.md). A physical application needs its own measurement model. The motivation concerns a local source of gravity. Nothing below requires quantized gravity.

## Contract

Choose $r\ge1$ canonical oscillator modes for each of $N\ge1$ independent species. They are in a product Gaussian state with common occupation $\nu\ge0$, no displacement and no anomalous moments. The occupation is common across the selected modes. This need not be a common temperature when the frequencies differ. Set $t=\nu(\nu+1)$.

Consider the Hermitian and complex symmetric arrays
$$
 A_{ij}=\sum_\alpha a^\dagger_{j\alpha}a_{i\alpha},
 \qquad B_{ij}=\sum_\alpha a_{i\alpha}a_{j\alpha}.
$$
Each setting reads a single real linear functional of these arrays, using Hermitian real and imaginary parts. The evidence consists of the variance at each setting. With Frobenius real inner products, one can use an orthonormal coordinate basis and each pairwise sum. Polarization recovers the symmetrized covariance. No simultaneous sharp measurement is assumed. Independent fixed offsets of the readings need no calibration. Gains, mode functions and the rule for combining settings do need calibration.

The classical competitor uses a common setting-independent probability law on complex $r\times k$ matrices $Z$, with finite fourth moments. It submits $A=ZZ^\dagger$ and $B=ZZ^T$ to exactly those linear functionals. No Gaussian, independence or isotropy assumption is imposed on $Z$. The parameter $k\ge1$ bounds the number of species. This competitor is narrower than an arbitrary hidden-variable or noise model.

## Proposed sharp answer

A classical match of the full variance data exists exactly when
$$
 r-k\ \le\ 2(k-1)t .
$$
In particular vacuum data require $k\ge r$, even with one actual quantum species. This is a cost within a promised classical realization. It cannot by itself identify the true field count.

### Derivation of the lower bound

Wick contraction gives orthogonal covariance blocks, with $a=Nt$ times the identity on Hermitian matrices and $b=N(t+1/2)$ times the identity on complex symmetric matrices considered over the reals. For example the two pair contractions in $B$ carry occupations $(\nu+1)^2$ and $\nu^2$ in the two orders. In the real orthonormal basis the symmetrized variance is their sum times $N/2$. There is no mean in $B$.

If $r>k$, pick a nonzero Hermitian $H\ge0$ such that $H^{1/2}\mathbb E[A]H^{1/2}=\alpha I$. Use the inverse mean if nonsingular and a null projection otherwise. Put $Z'=H^{1/2}Z$, giving $A',B'$ by the same rule. Let $D_A,D_B$ denote their mean squared Frobenius deviations and $V$ the variance of $\mathrm{tr} A'$. Pointwise,
$$
 \|B'\|_F^2\le \|A'\|_F^2,\qquad
 (\mathrm{tr} A')^2\le k\|A'\|_F^2.
$$
The first inequality follows by taking absolute values of the sum of squares of the complex entries of $Z'^\dagger Z'$. The second uses rank and positivity. Consequently $D_B\le D_A+r\alpha^2$ and $V+r^2\alpha^2\le k(D_A+r\alpha^2)$. Eliminate the unknown scale to get
$$
 (r-k)D_B\le rD_A-V .
$$
For the proposed quantum covariance let $S=\mathrm{tr} H$ and $Q=\mathrm{tr}(H^2)$. Diagonalizing $H$ gives
$$
 D_A=a S^2,\qquad D_B=b(S^2+Q),\qquad V=aQ .
$$
Since $S^2\le rQ$, this requires $(r-k)b\le(r-1)a$. Substitution gives the stated inequality. The unknown mean determines the transform used in this proof. The quantum comparison tests every such transform via the reconstructed covariance matrix.

### Test of sharpness

Set
$$
 \alpha^2=(r+1)b-ra,\quad
 R=r^2\alpha^2+ra,\quad T=r\alpha^2+r^2a=r(r+1)b .
$$
Take $\alpha>0$. The proposed bound is exactly what is needed for $T/R\ge1/k$, and $T/R\ge1/r$ and $T/R\le1$ hold directly. Thus one can choose nonnegative weights summing to one with squared sum $T/R$ in $h=\min(r,k)$ slots, interpolating from equal weights to a point mass.

Choose $L\ge0$ independent of a Haar unitary $U$ of size $r$ with $\mathbb E L=r\alpha$ and $\mathbb E L^2=R$. The two values $0$ and $R/(r\alpha)$ suffice. Let the first $h$ columns of $Z$ be those of $U$ scaled by $\sqrt{L w_j}$ and pad by zeros. Then both squared Frobenius norms are $L^2\sum_j w_j^2$, $\mathrm{tr} A=L$, and $\mathbb E A=\alpha I$. Unitary invariance forces the centered covariance on the Hermitian block to be scalar separately on its trace and traceless directions. Their traces fix the common value $a$ since the variance of $\mathrm{tr} A$ is $ra$ and $D_A=r^2a$. The traceless block is absent if $r=1$. Unitary congruence and the common phase give zero cross block and scalar real covariance of $B$ with $D_B=r(r+1)b$. Hence this ensemble matches every variance.

## What could invalidate the use of this result

* Varying the chosen ensemble with the queried setting breaks the argument. So does varying the coupling independently between a coordinate test and its sum test.
* An arbitrary real random vector can realize any positive covariance. The rank and product hypotheses carry the distinction. Compare the discussion of unrestricted second moments by [Bednorz et al.](https://doi.org/10.1103/PhysRevA.89.022125).
* Ordinary products of quadratic readings correspond to a specific classical substitution. Vacuum phase-space positivity does not automatically implement it for a quantum square of a quadratic operator.
* A local stress observable with the required smearing, a conserved physical drive, a calibrated detector, finite-resource bounds and a rival using other sources of gravity have yet to be tested. The next calculation should try to remove those weaknesses.

## Checks and changes in direction

[Exact scalar replay](checks/variance.py) with [stored results](checks/variance.json) compares 4,415 tuples of mode count, quantum species, occupation parameter and classical column bound. It checks the ratios entering the proposed matching construction and the inequality in the excluded cases. It does not sample a Haar unitary, measure an actual noise level or verify the full operator argument.

Claude Fable 5.2 read the proposed proof after its first disposition and found no algebraic failure. It raised a serious calibration objection. Allow an independent extra noise in the real $B$ coordinates with covariance $N/2$ times the identity. A rank-one classical ensemble matching the common variance $a$ on both blocks then reproduces the full covariance including noise. The vacuum case at $a=0$ uses the zero ensemble. This is a stronger adverse control than silently holding the two noise levels equal.

By contrast, a small measured positive $A$ variance need not erase the exclusion at fixed $r>k$. For measured covariance bounds $a_{\min} I\le \Sigma_A\le a_{\max} I$ and $\Sigma_B\ge b_{\min} I$, the same argument excludes the class if
$$
 (r-k)b_{\min} > \frac{r^2 a_{\max}-a_{\min}}{r+1}.
$$
This follows by maximizing $(r a_{\max} S^2-a_{\min} Q)/(S^2+Q)$ at $S^2/Q=r$. A multiplicative amplitude calibration enters a variance through its square.

An unrestricted random linear response can still realize the observed second moments. The next tests will ask about bounded characteristic functions of integrated quadratic observables, and whether the needed tests are accessible as metric observables in a dynamical sector. The distinction between a spectral measurement and a time-ordered coupling must be retained throughout.
