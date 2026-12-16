# Tests of a complete representation by moments of its gauge charges

**U85 · Director Codex · 16 December 2026.** This note addresses two limitations of the [matrix comparison](../U84/report.md). The finite reference list can be removed for a necessary test. Even complete information about any prescribed finite number of low moments is insufficient for a converse over unbounded spectra. The two statements concern different domains.

## 1. A relation for arbitrary complete representations

Consider any finite sum of complete $SU(5)$ representations of left-handed Weyl fermions with a common mass, restricted to the standard subgroup. Use the conventions of U84. For a complete representation $R$ let $T$ be its full index, so $B=120T$. With Hermitian generators normalized by $\mathrm{tr}_5(t_a t_b)=\delta_{ab}/2$, set $d=(1,3,8)$ and $A=(0,2,3)$. A partial trace of a product of quadratic Casimirs gives

$$
S_{ij}=\frac{1}{d_i}\sum_{a\in i,b\in j}\mathrm{tr}_R(t_a^2t_b^2)
=\sum_{r\subset R}T_i(r)C_j(r).
$$

Define $F_{ij}$ by the same contraction after fully symmetrizing the four generators. The two factors commute when $i\ne j$. For the same factor, let $X$ denote the sum of the paired traces and $Y$ the sum with alternating generators. Cyclicity gives
$X-Y=-\tfrac12\sum_{a,b}\mathrm{tr}_R([t_a,t_b]^2)=A_i d_i T/2$.
The last equality uses the adjoint quadratic Casimir and the index on restriction. The symmetric sum is $(2X+Y)/3$. Thus

$$
F_{ij}=S_{ij}-\delta_{ij}A_i T/6,\qquad
M=3600 F+6600T\,\mathrm{diag}(A).
$$

A fourth-degree invariant of a traceless Hermitian matrix $X$ is symmetric in its eigenvalues. The only partitions of four with no part one are 4 and 2+2. Newton identities or the elementary symmetric polynomial basis therefore give real coefficients $a,h$ with

$$
\mathrm{tr}_R X^4=a\,\mathrm{tr}_5 X^4+h(\mathrm{tr}_5 X^2)^2 .
$$

This identity extends from diagonal elements by conjugation. Polarization of the second term gives the pair contraction $(1+2\delta_{ab})/12$ before summation and $(d_j+2\delta_{ij})/12$ afterwards. Multiplication by $p=(115,-333,218)$ removes the $d_j$ term. The defining representation gives half of the five-pair row of U84, with its diagonal contribution subtracted. Consequently

$$
W=pM=a(-39600,-156600,437400)+600h\,p+6600T(0,-666,654).
$$

The result is a necessary identity in the observed coefficients,

$$
\boxed{575906760 B+61953 W_1+32741 W_2+17331 W_3=0.}
$$

In these integer units the determinant of the $(B,W_1,W_2)$ rows for the 5 pair, 10 pair and 24 is $-161719027200000$. Hence the linear relation is unique up to scale and its kernel equals the real linear span. The allowed integral multiplicities need not fill that span. The proof uses cyclic traces, without assuming all traces of three generators vanish. In particular an antisymmetric cubic trace can survive.

The [independent reconstruction](verify.py) returns the following values for the left side.

| U83 ID | Residual | U83 ID | Residual | U83 ID | Residual |
|---:|---:|---:|---:|---:|---:|
| 1 | −76,609,255,680 | 3 | 267,377,436,000 | 4 | −61,196,420,160 |
| 6 | −165,820,296,960 | 8 | −242,439,104,160 | 9 | −34,157,648,160 |
| 10 | 268,097,597,280 | 11 | 401,535,403,200 | 12 | −202,975,087,680 |

IDs 0, 2, 5 and 7 give zero and have explicit lifts up to neutral singlets. The other nine fail against **every** complete representation under these hypotheses. The input is the coefficient vector. One projected measurement at a fixed scale does not give three independent entries. A split spectrum need not obey this inference.

## 2. Incomplete spectra matching any fixed finite moment order

Let $z$ be the character of the color and weak singlet with $Y=1$ in the ten. For a positive integer $r$ set

$$
D_r=(z+z^{-1}-2)^r=z^{-r}(z-1)^{2r}
=\sum_{j=-r}^{r}d_j z^j,\qquad
d_j=(-1)^{r-j}\binom{2r}{r+j}.
$$

The sum $\sum_j d_j j^k$ is the forward difference of order $2r$ of the monomial of degree $k$ at $-r$. It vanishes for $0\le k<2r$ and equals $(2r)!$ at $k=2r$. The zeroth moment counts dimensions. Equivalently, put $z=e^t$ and compare the coefficients of powers of $t$. Thus $D_r$ is a virtual difference with controlled moments.

Here is an explicit conversion to two admissible spectra. For each positive $j$ with $d_j<0$ take $-d_j$ copies of $10^{\otimes j}$ and as many conjugates. Each copy contains the required singlet of charge $j$. Add $\max(0,-d_0)$ neutral singlets. Denote this complete character by $C$. Then $C+D_r$ has nonnegative multiplicities of subgroup representations. Charged changes occur in pairs and $d_0$ is even, so the fields can have a common gauge invariant mass. All added charges descend to the standard quotient. Exchanging coordinates 3 and 4 takes the highest pure charge weight of $D_r$ outside its support. Since $C$ is invariant, $C+D_r$ fails the character test.

All changed components are color and weak singlets. Every ordered trace containing one of those nonabelian generators is unchanged. The other traces are hypercharge moments, so the two spectra agree on **all ordered traces of length less than $2r$**. For any fixed finite collection of perturbative gauge graphs with only minimal fermion couplings, take $2r$ larger than the longest relevant closed matter trace, including the subtractions used. Equality follows termwise with equal masses and a common prescription. This argument applies to external unbroken gauge fields. It cannot identify external matter states, additional interactions, thresholds, or a nonperturbative theory. A uniform mass and arbitrarily large representations permit this mathematical construction. Perturbative validity over a fixed physical range is not uniform in $r$. With a fixed dimension bound the first sufficiently many power sums of a generator recover its eigenvalue multiset by Newton identities, so the unbounded quantifier matters.

### A sixth-moment test

For $r=3$ a smaller reference suffices. Wedge multiplication maps $\mathrm{Sym}^2(\wedge^2\mathbf5)$ onto $\wedge^4\mathbf5$, since decomposable four-forms span the target. Its kernel has dimension $55-5=50$. The square of the charged singlet of the ten lies in that kernel. Take six copies of this kernel and their conjugates plus 20 neutral singlets. Remove six pairs of charge $\pm2$ and the 20 neutrals. Add fifteen pairs of charge $\pm1$ and one pair of charge $\pm3$. Both spectra have 620 Weyl components, and moments through degree five agree. At degree six the difference is

$$
2(15-6\cdot 2^6+3^6)=720.
$$

A low-energy six-field hypercharge coefficient is a possible discriminator in the idealized massive fermion sector. A one-loop constant-field expansion contains even powers of the charge, as in the [Euler–Heisenberg calculation of Martin, Schubert and Villanueva Sandoval](https://arxiv.org/pdf/hep-th/0301022#page=6). This observation specifies a theoretical coefficient, with no assertion of experimental reach.

## Scope of verification

[Lean source](../../lean/MatterMoments.lean) · [Compilation record](../../lean/U85.json) · [Exact replay](verify.py). Eighteen selected declarations cover projected linear algebra, finite differences and binomial sums, the listed residuals, and parts of the [threshold argument](../U88/report.md). The reduction from group traces, the representation construction and the physical graph interpretation are mathematical arguments above. The script independently constructs the kernel weights, verifies the two lists, and tests moments through order 50. Gemini Neon, through Gemini Desktop, recovered the coefficient relation in a separate derivation. Agreement on a relation does not validate the model or establish historical priority.
