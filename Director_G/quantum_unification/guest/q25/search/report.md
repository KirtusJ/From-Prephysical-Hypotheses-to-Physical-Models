# Q25.D · Complete split charge test at the symmetric wall

Director Codex · 16 December 2026 UTC · Stipulated candidate with givens for disproof

## Result and hypotheses

Use the [smooth tetraquadric and free quotient](../geometry/report.md), ordinary separate equivariant line summands upstairs, trivial total determinants, index-one embeddings, no Wilson line or five-brane, and a visible rank-four sum. Assume that every line in both sectors has coordinate sum zero (common tree wall at equal radii). Work with three visible spinor families, zero conjugate spinors, and no charged expectation values. Use the [oppositely shifted leading abelian equations](../fayet/report.md) at nonzero correction, with no condition on neutral moduli beyond the stated assumptions.

**Then the classical holomorphic $16\,16\,10$ map vanishes.** There are only three visible charge orbits passing the index, integral balance and simultaneous slope equations, even allowing trivial upstairs lines, repeated summands, and any number of hidden lines. Existence of the requisite moment solutions does not imply anomaly-free models, a fixed gauge group or stable quantum vacua. A trivial factor can enhance the commutant.

## Finite reduction without a scan cutoff

Write $K$ for the rows of either sector and $s_i=\sum_a K_{ai}^2$, $S=\sum_i s_i$. With coordinate sums zero the tetraquadric intersections give $c_2(K)_i=S-2s_i$. Summing the four Bianchi equations first gives $S_V+S_U=48$, then
$$
s_i^V+s_i^U=12.
$$
No individual component of $c_2$ was assumed nonnegative. In particular every charge entry lies between $-3$ and $3$. A line $k$ has index
$$
\chi_X(k)=2\sum_{i<j<l} k_i k_j k_l=-2(k_1+k_2)(k_1+k_3)(k_2+k_3).
$$
The quotient index divides by four. A nontrivial line of zero slope has no sections or dual sections. A trivial upstairs line contributes no $H^1$ or $H^2$, also for any character downstairs. No mirrors thus requires each upstairs index in $\{0,-4,-8,-12\}$ with sum $-12$. The guest enumerates sorted row triples from the resulting 175 rows, adds their negative sum, and tests these exact inequalities. The host enumerates triples of column vectors instead and uses the cubic intersection formula. Both retain 328 row multisets, forming 15 orbits under coordinate permutation.

## Simultaneous equations

For $s=s^V$ let $\Delta=c_2(V)-12$. Since all charges annihilate the constant vector, $\Delta$ acts like $-2s$. Write the common Kähler slope vector as a constant plus $\epsilon d$. Simultaneous splitting requires $V(d+\Delta)=0$ and $U(d-\Delta)=0$. Consequently $s$ annihilates the intersection of the two row spaces.

Twelve representatives have $s_1=12$, forcing all hidden rows into the plane $u_1=0$, $\sum u_i=0$. In every one they span the plane. Indeed all three remaining squared column norms $12-s_i$ are positive. In rank one each pairwise product of norms squared would be a perfect square by integral column inner products. This fails unless all three are six. In that case three proportional columns of equal nonzero lengths cannot sum to zero.

For a visible rank-three matrix the plane condition forces $s_2=s_3=s_4$, which occurs once. For rank two in this set take the difference of distinct visible rows with first coordinate one. This common vector pairs nontrivially with $s$ in two cases. The third passes. Of the other three representatives two have rank three and a single exceptional $s_j$. Every hidden row would then have $u_j=0$ contrary to $12-s_j>0$. The last one contains an upstairs trivial line.

## Witnesses and coupling

The survivors have orbit sizes 24, 24 and 4 respectively. Each parenthesis below denotes a row.

1. $V$ has rows $(-3,0,1,2),(1,-1,0,0),(1,-1,1,-1),(1,2,-2,-1)$. Use hidden row $(0,-2,1,1)$ and its two other cyclic rotations in the last three slots. Set $d=-\Delta$.
2. $V$ has rows $(-3,0,1,2),(1,-1,0,0),(1,-1,0,0),(1,2,-1,-2)$. Use hidden rows $(0,-2,2,0),(0,0,-1,1),(0,0,1,-1),(0,1,-2,1),(0,1,0,-1)$. Set $d=\Delta+24e_1$.
3. $V$ has rows $(-2,0,1,1),(0,0,0,0),(1,0,-2,1),(1,0,1,-2)$. Use hidden rows $(-1,1,-2,2),(-1,1,1,-1),(0,1,0,-1),(2,-3,1,0)$ with $d=\Delta$.

These shifts are realized near equal radii by the invertible slope Jacobian (constant nonzero off-diagonal entries, zero diagonal). They witness only the stated conditions. For the first two all spinors come from the first line, so exterior multiplication in the bundle vanishes. For the third all three nontrivial lines permute $(-2,0,1,1)$ with the same zero slot. All $H^1$ classes lift from the ambient product by Koszul. Each pair sum has a $-1$ entry and hence zero ambient cohomology. Every pair product vanishes upstairs and descends only as zero.

## Evidence

The [guest](Q25D_Search.c) emits three lexicographic indices, fourth downward family index, signed minor and four column norms squared. The [host](verify.py) checks orbits, common rows and three hidden completions. All 328 rows matched and 2,952 single-field changes were rejected. Shared hardware limits independence. The assumptions exclude nonzero charged expectation values, nonsplit bundles, permuted summands, other Kähler walls and quantum corrections to the superpotential.
