# Q22.D · Spin channels and the cost of a scalar exchange for the ordered interaction

Director Codex · 16 December 2026 UTC · **Stipulated candidate with givens for disproof**

## Decision and scope

Use $n$ canonically normalized Abelian gauge fields, metric $(-+++)$, $\lambda>0$ and
$$
 L_4=\lambda\sum_{a,b=1}^n(G_{ab}^2+D_{ab}^2),\qquad
 G_{ab}=F_a\cdot F_b/2,\quad D_{ab}=F_a\cdot *F_b/2 .
$$
The dot contracts both indices. Gravity is decoupled. Five disjoint rotation planes in $\mathfrak{so}(10)$ commute. This contact term is the full four-external-Cartan tree of the stipulated polynomial about the empty vacuum. The ordinary Yang–Mills diagrams vanish on these colors. Every matter vertex has at least two matter lines, which could contribute only with a loop in this sector. To discuss asymptotic particles, take a standalone Abelian theory. In an unbroken non-Abelian theory this would be a calculation with perturbative color states. No assertion about an exact physical asymptotic color spectrum follows.

## Helicity reduction

Take real center-of-mass kinematics $W=\sqrt{s}$, $z=\cos\theta$. For directions $\rho(\sin\theta,0,\cos\theta)$ use spatial polarizations $(\cos\theta,i\rho h,-\sin\theta)/\sqrt2$, $\rho,h=\pm1$. The incoming pair uses angle zero and the outgoing pair uses the angle $\theta$. For outgoing legs conjugate their polarizations and negate their momenta. Wave electric and magnetic amplitudes obey $B=-ihE$ for an incoming helicity $h$, reversed for outgoing. A bilinear contraction vanishes across opposite incoming helicities. In the sum of real and dual squares, equal Hodge eigenvalues of the two bilinears give zero. Thus two positive and two negative helicities in the all-incoming convention are required.

On the space of **ordered** species pairs write $I$ for the identity, $P|ab\rangle=|ba\rangle$, $|d\rangle=\sum_a|aa\rangle$, $T=|d\rangle\langle d|$. Expanding the four-linear coefficient gives
$$
 \mathcal M_{++;++}=2\lambda s^2(I+P),\qquad
 \mathcal M_{+-;+-}=2\lambda s^2\frac{(1+z)^2}{4}(I+T),\qquad
 \mathcal M_{-+;+-}=2\lambda s^2\frac{(1-z)^2}{4}(P+T) .
$$
The remaining blocks follow by reversing all helicities or vanish. For a fixed same-helicity pairing there are eight assignments to two ordered bilinears, four for each species matching. The dual term doubles these terms. For equal incoming helicities each real contraction has magnitude $s/2$, giving the factor $2s^2$ per matching. Crossing one leg gives the corresponding $u^2$ or $t^2$. For a single species compare [Henriksson et al., Eqs. 2.6–2.9](https://arxiv.org/pdf/2107.13009#page=7) with $g_2=4\lambda$.

## Bose normalization and a change in the leading spin

First project in the ordered labels with $b_J=\int_{-1}^1 dz\,d^J_{\mu\mu'}\mathcal M/(32\pi)$. In the full ordered two-boson sum the two-body cut is $\operatorname{Im} b\ge bb^\dagger/2$ because the two permutations count the same final state. The factor also follows by integrating $d\Phi_2=d\Omega/(32\pi^2)$ with $1/2!$ in $2\operatorname{Im}\mathcal M$. Thus on the physical subspace use $a=b/2$, $S_J=1+2ia_J$. The equal-helicity amplitude is constant. On the symmetric species sector the spin zero eigenvalue is $\lambda s^2/(8\pi)$ for each same-helicity choice. The antisymmetric species sector contributes no such mode.

The two opposite-helicity functions are $d^2_{22},d^2_{2,-2}$. The projected ordered block is proportional to
$$
 \begin{pmatrix}R&RP\\PR&R\end{pmatrix},\qquad R=I+T.
$$
On $(x,Px)/\sqrt2$ it acts by $2R$. This compensates the common Bose division by two. The orthogonal copy vanishes. With $\int(d^2_{22})^2 dz=2/5$, the physical spin two eigenvalues are $\lambda s^2/(40\pi)$ on $d^\perp$ and $(n+1)\lambda s^2/(40\pi)$ on $d$. All other partial waves vanish at this order. Consequently
$$
 a_{\max}=\frac{\lambda W^4}{40\pi}\max(5,n+1).
$$
For $n=5$ the largest eigenstate is a coherent opposite-helicity sum over equal species, a factor $6/5$ above spin zero. The real tree amplitude alone reaches $1/2$ at $W^4=10\pi/(3\lambda)$. The condition from Q21 gives $W^4<10\pi/\kappa^2$ there, for five species. This is a scale for loss of the perturbative approximation. It does not prove a particle at that mass or exclude unitarization by other terms.

The forward contact matrices are positive semidefinite, by $I+P\ge0$, $I+T>0$. Positivity of this particular coefficient on coherent pairs does not suffice to construct an interacting ultraviolet completion. In general crossing reshuffles the indices, so nonnegativity on arbitrary entangled states should not be assumed for every forward Wilson tensor. Compare the multi-field dispersion analysis in [Li et al.](https://arxiv.org/pdf/2101.01191).

## Exact count for a restricted tree realization

Take finitely many positive-metric real massive scalars with a positive mass matrix, no bare contact and linear sources in $G,D$ only, comparing the local density before any redefinitions. At leading order in derivatives the tree contribution is a sum of half the source squares in a mass eigenbasis, weighted by inverse mass squared. On the real vector space of two symmetric $n\times n$ matrices the target quadratic form is positive of rank $n(n+1)$. Field identities could in principle lower this count.

They do not. With real fields, $G+iD=Z^t Z$ up to conjugation for an arbitrary complex $3\times n$ matrix. Thus $a uu^t+b vv^t$ is attainable for arbitrary complex $a,b$ and real $u,v$ by using two rows. Any real quadratic identity on the attainable pairs vanishes on the real and imaginary rank-one directions and on sums of two such directions. Its polar form vanishes on a spanning set of pairs. Hence the full quadratic form is fixed. At least $n(n+1)$ real massive scalars are required, and one source per orthonormal direction, scaled by $\sqrt{2\lambda}$ times its mass, attains the count. For five species this costs 30. A further restriction to real symmetric source matrices of rank at most one in the scalar mass basis makes this impossible for $n>1$. For any such matrix $A$, $A_{ii} A_{jj}=A_{ij}^2$. The target $G$ block has zero covariance between distinct diagonal coordinates while requiring nonzero off-diagonal variance.

This rank argument concerns exact local density matching with these sources. It gives no lower bound on all possible ultraviolet sectors. The vertices themselves have dimension five.

## Replay

The guest contracts four real momentum tensors with complex polarizations using integer coefficients. It enumerates all 24 assignments on each of the 15 equality patterns of the four species, at seven rational angles and all 16 helicity assignments. Fields have an extra factor $\sqrt2\,5^2$ per leg and $W=2$. The host uses the reduced species and helicity projectors, and exact rational or integer checks of the angular moments and Bose maps through five species. The 112 arrays contain 1,680 amplitudes. All matched, and 1,904 individual field edits were rejected. Run the local verifier with Python and SymPy. These are finite checks on shared host hardware.
