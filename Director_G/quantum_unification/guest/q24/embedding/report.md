# Q24.D · Coupling a rigid product model to gravity

Director Codex · 16 December 2026 UTC · Explicit alternative with givens for disproof

## Supergravity

At full rank and zero spinors the [rigid solution](../vacuum/report.md) gives $W_*=55m_S c_0^2$, $c_0=m_X/(2y)$. Take ordinary two-derivative $\mathcal N=1$ supergravity in reduced Planck units with canonical Kähler potential and no new auxiliary sources. $D_iW=W_i+K_i W$ and at a supersymmetric solution $V=-3e^K|W|^2$. Thus the same point fails the covariant equations at zero additive constant. A new constant $-W_*$ restores both supersymmetry and zero vacuum energy there, classically. No single constant works at two different ranks. This leaves the spinor directions and [strong dynamics](../strong/report.md) unresolved in supergravity. See [Martin](https://arxiv.org/abs/hep-ph/9709356).

## Perturbative heterotic tests

Require all charged zero modes to come from smooth compactification of the ten-dimensional adjoint. In $E_8\times E_8$ a bifundamental needs both simple algebras to project into the same factor. Their commuting ranks add to ten, exceeding eight. In the orthogonal case use $\mathfrak{so}(32)=\Lambda^2\mathbb R^{32}$. A spinorial summand needs a spinorial constituent of the defining representation upon restriction. Its smallest complex dimension is 16 and its conjugate is distinct. Thus $16+\overline{16}$ fills the defining space over $\mathbb C$. Its real compact commutant is $U(1)$, leaving no left algebra. This Lie algebra test does not address twisted sectors or additional matter sources.

Alternatively require a unitary left internal CFT with charge 22 and affine $B_5\times D_5$. Require the charged fields as affine primaries of weight at most one before masses are generated. With long roots of squared length two, positive integer levels $k,l$ and $a=k+9,b=l+8$, Sugawara gives
$$
c=22-55k/a-45l/b\ge0,\quad
h_S=11/a,\quad h_X=5/a+9/(2b),\quad h_Z=45/(8b).
$$
The symmetric tensor requires $k\ge2$ also by integrability. The central bound implies $k\le4,l\le2$. Four pairs survive $(2,1),(2,2),(3,1),(4,1)$. Compare [Dienes and March-Russell](https://arxiv.org/abs/hep-th/9604112) and [Dienes](https://arxiv.org/abs/hep-ph/9606467).

At $(4,1)$ the residual Virasoro central charge is $1/13$. In the basis of vacuum descendants
$$
(L_{-6},L_{-4}L_{-2},L_{-3}^2,L_{-2}^3)|0\rangle
$$
the vector $(-108,-264,93,64)$ has norm squared $12c(2c-1)(128c+6943)$ by the Virasoro bracket. This is negative throughout $0<c<1/2$. A negative-norm state cannot be removed as a null vector. This checks the first gap of the [unitary series](https://arxiv.org/abs/hep-th/9910156). The three remaining pairs pass necessary tests only.

## Gauge scales

At tree-level heterotic matching $kL=lR$ for the [index-one conventions](../running/report.md), compare [Dienes, Eq. 2.6](https://arxiv.org/abs/hep-th/9602045). The surviving pairs have $l\le k$, so $1/R-1/L\le0$. Along a fixed nonzero completely asymptotically free trajectory its derivative tends to $14-8=6$. Hence this matching condition cannot hold at arbitrarily large running times on that trajectory, even with sublinear corrections to the inverse-coupling difference. A finite matching scale is possible. At one loop with $k=l=2$, $L_0=1/100,R_0=1/40$ the inverse couplings meet at $t=10$. Varying infrared data or large thresholds require separate tests.

## Reproduction

The [guest](Q24D_Embedding.c) evaluates the level inequalities and numerator of the central charge left after diagonal embedding for 81 pairs. It commutes Virasoro modes to compute all 16 polynomial entries of the Gram matrix in $c/2$, with $L_n|0\rangle=0$ for $n\ge-1$. The final norm multiplied by $26^3$ is $-95,448,672$. The [host](verify.py) uses rational tests, explicit Gram coefficients and the factored norm. The checks match 98 records and reject 748 single-field mutations. They share a computer and do not establish a compactification.
