# Gauge coefficient matrices for the thirteen quotient spectra

**U84 · 16 December 2026.** Fable supplied this second test of the [U83 census](../U83/report.md) and its native source. The coordinator launched that program and returned the results to Fable. The source submission lacked a separate boot instruction. The check below is from Director Codex.

## Observable and comparison class

Use the same fermions at a common mass, with minimal gauge couplings and vanishing new Yukawa couplings. Adopt $d g_i/d\ln\mu=b_i g_i^3/(16\pi^2)+\sum_j b_{ij}g_i^3 g_j^2/(16\pi^2)^2+\cdots$. In the Weyl convention, specialize the gauge terms in [Luo, Wang and Xiao, Eq. 30 and the semisimple replacements](https://arxiv.org/pdf/hep-ph/0211440#page=4). Let $T_i$ include spectator dimensions, $C_j$ denote the quadratic Casimir of the indicated factor, $C_1=y^2/60$ and $A_i=(0,2,3)_i$. Our integer data are

$$
B_i=120\sum_R T_i(R),\qquad
M_{ij}=1800\,\Delta b_{ij}
=1800\sum_R T_i(R)\left[2 C_j(R)+\frac{10}3 A_i\delta_{ij}\right].
$$

All sums count each Weyl field. Here $B_1=B_2=B_3=B$. The row $p=(115,-333,218)$ annihilates both $(1,1,1)^t$ and $b_{\rm SM}=(123,-95,-210)^t/30$. Compare first the matrix, then only the three coefficients $W=pM$. Equality of the latter is equivalent to equality of the projected response for every vector of squared gauge couplings in an open domain. One measured scalar at one setting need not resolve that vector.

| Complete reference | B | W₁ | W₂ | W₃ |
|---|---:|---:|---:|---:|
| 5 and conjugate | 120 | −79,200 | −4,708,800 | 5,191,200 |
| 10 and conjugate | 360 | 651,600 | −13,446,000 | 11,109,600 |
| 15 and conjugate | 840 | −615,600 | −36,039,600 | 42,372,000 |
| 24 | 600 | 18,000 | −24,742,800 | 26,740,800 |

Test every nonnegative integer combination of these four references at the same $B$. Singlets do not affect the comparison. For each successive generator of weight $b$ the [verifier](verify.py) visits totals in increasing order and adds its matrix to every row already present at total $B-b$. Thus it includes arbitrary repetitions and retains multiplicities. It reconstructs the input from weights, using $\dim(G_j)T_j=\dim(R) C_j$ and the total dimension of the unit in that identity.

## Result and limitations

Each of the four complete controls matches. Of the other nine, none matches even the projected vector. Removing descent admits eight additional matches out of the 184 discarded spectra, all eight agreeing in the full matrix. The global charge lattice and local traces supply different tests. A vanishing distance is not a proof of liftability.

The four-generator comparison is limited. [U85](../U85/report.md) removes this restriction for a necessary relation and constructs incomplete spectra indistinguishable by arbitrarily many prescribed low orders. Neither result accounts for split thresholds, finite matching corrections or the existence of an ultraviolet model. [U88](../U88/report.md) varies the masses at one loop.

[Native source](U84_Matrices.c) · [Measured guest](logs/U84_Matrices.json) · [Serial transcript](logs/U84_Matrices.serial). The independent reconstruction checks 20 output rows and challenges the archive checks with 188 adverse edits.
