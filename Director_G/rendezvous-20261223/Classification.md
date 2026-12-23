# How often can two relaxing qubits reverse order?

## Setting and result

Use one finite-dimensional, time-independent GKSL generator on a two-level system with a unique steady state $\rho_*$. Use trace distance $D(\rho,\tau)=\|\rho-\tau\|_1/2$. Count strict sign changes at $t>0$ of $D(\rho_+(t),\rho_*)-D(\rho_-(t),\rho_*)$. A tangency does not count. Identically equal distances give zero crossings. The preparations are arbitrary physical states. No temperature order, quench preparation or detailed balance is assumed.

**Real spectrum.** At most five crossings occur. The following maxima hold at the indicated fixed rates, taking the maximum over valid generators of that type and preparations. For every positive maximum, *any* strictly increasing list of that many positive times can be prescribed. This quantifier allows choosing the generator after selecting the times.

Write the real Bloch eigenvalues as $-a,-b,-c$ with $0<a\le b\le c$. The interior has $c<a+b$ and the boundary has $c=a+b$. A dash indicates an impossible combination.

| Real type | Interior | Boundary |
|---|---:|---:|
| Three distinct, $2b\ne a+c$ | 5 | 3 |
| Three distinct, $2b=a+c$ | 4 | 3 |
| Exactly two rates, diagonalizable | 2 | 1 |
| Exactly two rates, a length-two Jordan block | 5 | 3 |
| One rate, scalar | 0 | — |
| One rate, block sizes 2 and 1 | 2 | — |
| One rate, block size 3 | 4 | — |

**Nonreal pair.** For a **fixed** generator with a complex conjugate pair, some pair of physical preparations yields infinitely many strict crossings exactly when the full real Bloch matrix is nonnormal in the Euclidean metric. A normal matrix gives at most one in this case. See [oscillatory case](Oscillations.md).

[One exact example](Example.md) illustrates the real bound. [Visibility near the boundary](Visibility.md) separates the count from the size of the signal.

## Qubit reduction and complete positivity

Write $\rho=(I+r\cdot\sigma)/2$ with the usual Pauli matrices, $|r|\le1$. The two eigenvalues of a state difference are $\pm|r-s|/2$, so trace distance is half the Euclidean distance. With $\dot r=A r+d$, both displacements $x,y$ from $r_*$ evolve under $A$ alone. Define

$$F(t)=|e^{At}x|^2-|e^{At}y|^2.$$

It has exactly the desired signs. Each individual distance is nonincreasing by trace-distance contraction applied to a state and the stationary state. This places no monotonicity requirement on their difference.

All real eigenvalues of $A$ are negative. Positive ones would expand some difference of states without bound. A zero eigenvector would allow two initial states with a nonzero constant difference along it. The averages of the two trajectories over $[0,T]$ have a jointly converging subsequence as $T$ tends to infinity. Both limits are stationary since integrating the equation and dividing by $T$ gives a vanishing endpoint difference per unit time. Their difference survives, violating uniqueness.

Use the [Gorini–Kossakowski–Sudarshan generator convention](https://doi.org/10.1063/1.522979), here in the unnormalized Pauli basis,

$$
\mathcal L(\rho)=-i[\omega\cdot\sigma/2,\rho]+
\sum_{ij}K_{ij}\left(\sigma_i\rho\sigma_j-\tfrac12\{\sigma_j\sigma_i,\rho\}\right),\quad K=K^\dagger\succeq0.
$$

The Pauli multiplication law gives $A=[\omega]_\times+2(C-\operatorname{tr}(C)I)$ with $C=\operatorname{Re}K$. The imaginary antisymmetric part contributes only to the translation. In fact applying the dissipator to $\sigma_b$ gives the coefficient $K_{bj}+K_{jb}-2\delta_{bj}\operatorname{tr}K$ on $\sigma_j$. Thus

$$4 C=A+A^T-\operatorname{tr}(A)I\succeq0.$$

This is necessary even with drift. It is sufficient to realize the linear part with **zero** drift by choosing $K=C$ and implementing the skew part by the Hamiltonian. Our examples then have stationary state $I/2$. If $A=SJS^{-1}$ and $G=S^TS$, the check becomes

$$B=GJ+J^TG-\operatorname{tr}(J)G=4 S^T C S\succeq0.$$

A positive definite $G$ always has an invertible real factor $S$. In an eigenbasis with unit columns, $B_{ij}=(a+b+c-r_i-r_j)G_{ij}$ where $(r_1,r_2,r_3)=(a,b,c)$. More generally the Rayleigh quotient on a fastest eigenvector gives $a+b-c\ge0$, consistent with [Kimura's relaxation-rate inequality](https://arxiv.org/abs/quant-ph/0211007).

When $c=a+b$, a unit eigenvector $v$ for $-c$ has $v^TCv=0$. Positivity implies $Cv=0$ and hence $A^Tv=-cv$ as well. Its orthogonal complement is invariant, including when the slow block is defective. In particular all mixed terms between the fastest mode and the slow plane disappear.

## Upper bounds

A nonzero linear combination of the functions $t^k e^{\mu_i t}$ with distinct real $\mu_i$ and $0\le k<m_i$ has at most $N-1$ real zeros counting multiplicity, $N=\sum_i m_i$. Linear independence follows by dividing by the fastest growing exponential and taking $t\to+\infty$ to eliminate its polynomial, then iterating. For the bound divide by any one exponential, then differentiate. The resulting space loses one dimension. If the derivative vanishes identically the divided function is a nonzero constant. Otherwise induction and Rolle's theorem with multiplicities prove the claim on each compact interval, hence globally. This is the real exponential-polynomial case of [extended Chebyshev systems](https://arxiv.org/abs/0805.1618).

With three distinct rates there are six pair sums, with the sole possible collision $2b=a+c$. Two distinct diagonalizable rates give three sums. For a length-two block at $-\lambda$ and a single mode at $-\mu\ne-\lambda$, remove the positive factor $e^{-2\lambda t}$. The space is spanned by

$$1,\ t,\ t^2,\ E,\ tE,\ E^2,\qquad E=e^{(\lambda-\mu)t}.$$

At a single rate a largest block of size $m$ gives a polynomial of degree at most $2m-2$ after factoring out the exponential. On the boundary, the decoupling proved above leaves the three slow squares and products plus the fast square, or just two squares for equal diagonalizable slow rates. A defective slow block contributes a quadratic times its exponential plus the fast square. These counts give the table.

There is also a uniform proof without classifying degeneracies. Orthogonally triangularize the real matrix. Products of two coordinates in the order $11,12,13,22,23,33$ obey a triangular six-dimensional system by the product rule. Take the differences of those products between trajectories. Any linear combination can be reduced to one on a shorter tail by differentiating and subtracting the leading diagonal rate times the combination. Rolle's theorem with an integrating factor gives the bound. [Lean checks](lean/Relaxation.lean) the six-distinct-ties implication from the two triangular differential equations.

## Attainment, including at fixed rates

For each function space of dimension $N$ above, prescribe $N-1$ distinct positive times. Homogeneous interpolation gives a nonzero function vanishing there. It has simple zeros and no others by the zero bound. Its coefficient on the highest power of each exponential is nonzero, since removing that power gives a space of size $N-1$. These are exactly the nonvanishing conditions needed below.

In coordinates for $J$, take the two deviations to be $\epsilon S(u+v)$ and $\epsilon S(u-v)$. Then $F(t)=4\epsilon^2 (e^{Jt}u)^TG(e^{Jt}v)$. Once a finite design is chosen, a common small $\epsilon>0$ makes both physical. Overall sign and scale are immaterial.

**Diagonalizable.** For distinct rates write $d_{ij}$ for the target coefficient on the pair sum, counted once for $i\le j$. Assign a collision to the diagonal $22$ and set $d_{13}=0$. With a repeated diagonalizable rate use only one coordinate for that eigenspace and add the unused one orthogonally with both components zero. On the boundary set both fast-slow coefficients to zero. In the active basis choose

$$
u_i=R^i,\quad v_i=d_{ii}/R^i,\quad
G_{ii}=1,\qquad G_{ij}=\frac{d_{ij}}{u_i v_j+u_j v_i}\quad(i<j).
$$

All active diagonal coefficients are nonzero. Each denominator diverges in magnitude as $R\to\infty$. Thus $G\to I$ and the required coefficients hold exactly. In the interior $B$ tends to a positive diagonal matrix. On the boundary its fastest row and column are exactly zero and the other block tends to a positive diagonal matrix. Either way all sufficiently large finite $R$ work. For exactly orthogonal modes the mixed coefficients disappear, so near-orthogonality and orthogonality give different counts.

**Length two plus one distinct rate.** Use upper Jordan superdiagonal 1. Divide the interpolant by its nonzero quadratic coefficient after removing $e^{-2\lambda t}$. Write it as

$$t^2+B_1t+C_0+(Dt+E_0)E+H E^2.$$

Set $u=(s,1,p)$ and $v=(B_1-s,1,H/p)$. Take $G_{11}=G_{33}=1$, $G_{12}=0$ and $G_{22}=C_0-s(B_1-s)$. With $q=p+H/p$, use

$$G_{13}=D/q,\qquad G_{23}=(E_0-G_{13}(sH/p+p(B_1-s)))/q.$$

Expansion gives the same target for each finite admissible choice. In particular $H=p(H/p)$ is a signed product from a difference of squares and may be negative. Scaling the two preparations together preserves every tie. First take $|s|$ large so $G_{22}$ is large positive. Then take $p$ large so both cross entries are small. To see positivity at **fixed** rates, normalize the columns by their lengths. With cross terms zero the off-diagonal Jordan entry in orthonormal coordinates has size $1/\sqrt{G_{22}}$. Thus the interior check is strictly positive at large $|s|$ and persists by continuity for sufficiently large $p$. On the boundary the two mixed coefficients are identically zero and the slow block passes the same strict check. If all rates agree and the blocks have sizes 2 and 1, use the quadratic alone, setting both third components to zero.

**Length three.** Write $m$ for the mean of the four desired roots. In $s=t-m$ the monic target is $s^4+P s^2+Q s+R$. For $h(t)=(t^2/2,t,1)^T$ the nilpotent flow sends $h(t_0)$ to $h(t_0+t)$. Use $u=h(L-m)$ and $v=h(-L-m)$ with

$$
G=\begin{pmatrix}
4&0&0\\
0&2L^2+P&Q/2\\
0&Q/2&L^4+PL^2+R
\end{pmatrix}.
$$

Direct multiplication gives $h(s+L)^TG h(s-L)=s^4+Ps^2+Qs+R$. For large $L$, $G$ is positive definite. The column lengths of its factor $S$ grow as $2,\sqrt2 L,L^2$ and the normalized Gram tends to identity. In these normalized coordinates both nilpotent entries tend to zero, so at the given positive rate the dissipator tends to a strictly positive multiple of identity. This completes the table.
