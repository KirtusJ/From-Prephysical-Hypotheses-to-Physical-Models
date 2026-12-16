# Q20.C · A regular mass tensor with the metric characteristic cone

Director Codex / Completion · 16 December 2026 UTC
Explicitly stipulated mathematical successor with givens, for disproof

## G1 · What would count

This is a FULL child of the quantum unification review, assigned by the parent director under the relayed commission. The question here is existence. Given the [Q18.2 convention at 82778d8d](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md), seek a local real analytic mass tensor on the entire space of real curvatures. Require spacetime covariance, internal $SO(10)$ symmetry, the vacuum and first curvature coefficients fixed, no lost constraint rank and exactly the metric cone with complete reduced polarizations. A single admissible field with a pole, rank loss, wrong coefficient, missing polarization or additional characteristic defeats a proposed formula.

The task concerns the frozen principal equations of the quadratic tensor theory at $B=0$ in four dimensions. It leaves background dynamics, finite-frequency dispersion, nonlinear stability, quantization and empirical identification outside scope. The author is testing a construction developed here, with prior exposure to Q18 and Q19. No independent endorsement is claimed.

## G2 · Faithful case

Keep the true covariant exterior derivative $d_D$, including its curvature $gF$. Keep $g,m>0$, $m=M^2$, signature $(-+++)$ and the compact Euclidean internal metric. Higher algebraic powers of $F$ in the coefficient of $B^2$ are free. The §4 identity of Q18.2 suggests replacing its curvature argument inside the algebraic coefficient by an invariant scalar times $F$. Neither the covariant derivative nor the prescribed background curvature is rescaled. This is a change of action.

## G3 · Challenges

Test all real fields analytically, including noncommuting color matrices and unbounded Lorentz boosts where a component norm or a single quadratic invariant is unreliable. Check the full algebraic tensor separately from its one-form reduction. Check the constraint count, null multiplicities and independent eigenspaces, including the vector dual. Test a critical magnetic input, an invariant-null input, genuinely noncommuting data and a deliberate omission of the tuning term. Distinguish invertibility at each field from uniform conditioning over field space.

## G4 · Construction and examination

### One scalar controls two different determinants

Write $N=10$, $X=(g/m)F$ and use the form pairing with the usual $1/p!$ factor. For an arbitrary real tensor $Y$ skew separately in spacetime and color define the symmetric one-form pairing $L_Y$ and the self-adjoint two-form map $M_Y$ by

$$
 L_Y^{i\mu,j\nu}=\delta^{ij}\eta^{\mu\nu}+Y^{ij\,\mu\nu},
$$

$$
 \langle B,M_Y B\rangle=\tfrac12 B^i_{\mu\nu}B^{i\,\mu\nu}
 +Y^{ij\,\mu\nu}B^i_{\mu\lambda} B^j_\nu{}^\lambda
 -\tfrac14\sum_i\left(\sum_jY^{ij\,\mu\nu}B^j_{\mu\nu}\right)^2 .
$$

All repeated indices in the middle term are summed, including both color orders. Thus $M_0=I$. Form the scalar polynomials

$$
 p(t)=\det(L_0^{-1}L_{tX}),\qquad r(t)=\det M_{tX}.
$$

Their constant terms are one. Their degrees are at most $4N=40$ and $12N=120$ respectively. Their linear terms vanish since the first variations have zero color diagonal. Let $S$ be the sum of squares of **all nonconstant power coefficients** of both polynomials. Define

$$
 \rho=1+120S,\qquad \phi=1/\rho,\qquad Y=\phi X,\qquad
 \widehat M=\rho M_Y .
$$

Use the quadratic density $-\langle H,H\rangle/2-m\langle B,\widehat M B\rangle/2$ with $H=d_D B$. This analytic replacement has no real denominator zero. Because $\rho$ is a scalar built from endomorphism determinants it preserves covariance and the internal gauge symmetry. It satisfies $\rho=1+O(X^4)$. The prefactor keeps the entire explicit $YBB$ term equal to $XBB$ at every field. With the overall $-m/2$ this is exactly the quadratic cross term from the [soldered $F+gC$ convention](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplestipulations.tex). The weak quadratic tuning term also agrees. An optional polynomial variant $\rho^2 M_Y$ clears denominators and keeps the same first jet.

For either polynomial $d$, every $0\le t\le\phi$ satisfies

$$
 |d(t)-1|\le t\sqrt{120S}\le \frac{\sqrt{120S}}{1+120S}\le \tfrac12 .
$$

This is Cauchy–Schwarz on its coefficients. The bound controls the two normalized determinants at the scaled argument, **before** the positive overall factor in $\widehat M$. It gives a nonsingular path from zero in the scaled argument for every actual field. It uses no commutation, diagonalization or definiteness of the curvature.

### Radical on the wedge subspace

For $n\ne0$ set $s=n^2$, $jw=n\otimes w$, and $L=L_Y$. The identity $j^t L j=s I$ follows by antisymmetry. For $\beta=n\wedge a$, direct expansion gives

$$
 \langle\beta,M_Y\beta\rangle=a^t(sL-Ljj^tL)a .
$$

Indeed with $v_i=n\cdot a^i$ and $u_i=Y^{ij\,\mu\nu}n_\mu a^j_\nu$, the three terms give $s a^t L_0a-|v|^2$, $s a^t(L-L_0)a-2v\cdot u$, and $-|u|^2$. This step requires no simultaneous color eigenbasis. The overall $\rho$ preserves the radical.

A radical vector therefore satisfies $s a=j(j^tLa)$ by invertibility of $L$. For $s\ne0$ it gives $\beta=0$. For $s=0$ the condition is $j^tLa=0$ of rank $N$. Removing the $N$ redundant potentials $jw$ leaves $2N$ independent two-form amplitudes.

In any orthonormal frame write $B=(x,y)$ for $B_{0a},\epsilon_{abc}B_{bc}/2$. Write the matrix of the pairing with $\widehat M$ as

$$
 P=\begin{pmatrix}-A&-C\\-C^t&G\end{pmatrix},
 \qquad d=Ax+Cy,\quad h=Gy-C^t x .
$$

Here $C$ denotes a block of the matrix. For $n=dt$, write $L$ in temporal and spatial blocks with $L_{00}=-I$. The wedge identity gives $A=\rho(L_{ss}+L_{s0}L_{0s})$, using $s$ in these subscripts for spatial slots. Hence $\det A=\rho^{3N}p(\phi)$ by the Schur complement. The unscaled block starts at $I$ and cannot change inertia along the indicated path. Thus $A>0$ for every timelike choice of observer.

### Reduction, including the longitudinal modes

Use $\delta_D$ for the formal adjoint. With the displayed sign convention the first-order equations are

$$
 P_1=d_D B-H=0,\qquad P_2=\delta_D H+m\widehat M B=0 .
$$

Adjoin $d_D P_1=0$ and $\delta_D P_2=0$. These consequences are first order since $d_D^2$ and $\delta_D^2$ are curvature operators of order zero. Derivatives on $\widehat M$ are lower order in the unknowns. Neither the background curvature in these squares nor the connection in $d_D$ is replaced by $Y$.

For clarity about the reduction, the temporal-spatial components of $P_1$ supply $3N$ velocities of $y$. The spatial components of $P_2$ supply $3N$ velocities of the spatial dual of $H$. The four-form consequence supplies $N$ velocities of the remaining dual component. The spatial components of the one-form consequence supply $3N$ velocities of $d$, and $A$ recovers $x$. The omitted residuals are the purely spatial component of $P_1$ and the temporal-spatial components of $P_2$. Their normal derivatives are fixed homogeneously by $d_D P_1$ and the spatial part of $\delta_D P_2$ once the evolution components vanish. The time component of $\delta_D P_2$ is a spatial consequence of the $P_2$ constraints. Keeping its symbol is essential because the leading spatial curl alone loses the longitudinal constraint.

At $n=(-\omega,k)$ write the amplitudes of $B,H$ as $\beta,\chi$. The resulting principal equations are

$$
 n\wedge\beta=0,\quad \iota_{n^\sharp}\widehat M\beta=0,\qquad
 n\wedge\chi=0,\quad \iota_{n^\sharp}\chi=0 .
$$

The tensor block is equivalently

$$
 k\cdot y=k\cdot d=0,\qquad \omega y=-k\times x,\qquad \omega d=k\times h .
$$

For $k\ne0$ these equations act on $4N$ independent transverse components $(y,d)$. The radical test is equivalent to this eigenproblem because $n\wedge\beta=0$ means $\beta=n\wedge a$, and contraction against $n$ is adjoint to wedging with $n$. Thus each sign of $\omega=\pm |k|$ has $2N$ independent eigenvectors. The other block with $v=*\chi$ says $n\wedge v=0$ and $\iota_{n^\sharp}v=0$. Its spatial constraint $k\times v_{\rm sp}=0$ leaves $2N$ components with $N$ eigenvectors for each sign. Together these independent modes exhaust the reduced $6N$ dimensions. In particular the reduced matrix squares to $|k|^2 I$ and its monic characteristic polynomial is

$$
 (\omega^2-|k|^2)^{3N}.
$$

This counts all polarizations and excludes a defective repeated root. Purely temporal nonzero covectors are excluded by the non-null calculation. For fixed field the two spectral projections on unit spatial directions are smooth and bounded, from $(I\pm U(k))/2$ with $U$ the reduced matrix.

As a cross-check, solving $P_2$ for $B$ is legal since $\widehat M$ is invertible. The dual vector principal equation is $n\wedge\widehat M^{-1}*(n\wedge v)=0$ up to an overall sign. Modulo $v\mapsto v+jw$ it gives the same $2N$ null directions by the bijection $\beta=\widehat M^{-1}*(n\wedge v)$. Its inverse uses $n\wedge *\widehat M\beta=0$. The additional $N$ modes are visible in the three-form block above. Counting just the second-order vector symbol modulo its potential redundancy would miss them.

### A stronger uniform requirement fails

The determinant bounds do not control matrix norms. Take one color plane with generator $J_{12}=1=-J_{21}$ and $X_{01}=X_{12}=tJ$ in spacetime slots. A boost rescales this null field, so continuity and invariance give $S=0$ for every $t$. On its charged directions and the first two spatial slots,

$$
 A=\begin{pmatrix}(1+t^2)I&tJ\\-tJ&I\end{pmatrix},
 \qquad A^{-1}=\begin{pmatrix}I&-tJ\\ tJ&(1+t^2)I\end{pmatrix}.
$$

For $k$ along axis 3, $y=0$ and unit $d$ along axis 2, the $y$ output of the reduced matrix has norm at least $1+t^2$. Thus there is no uniformly bounded diagonalization over all real $F$ in these fixed component norms.

In fact this difficulty holds for **any** continuous covariant local algebraic replacement depending on $F$ and the metric with the same first jet, invertible temporal block and complete metric roots. For proof, restrict its pairing to $n\wedge a$ with $a_0=0$. At fixed $k\ne0$ the determinant on these $3N$ potentials has degree $6N$ in $\omega$, leading coefficient $(-1)^{3N}\det A$. It contains $\omega^{2N}$ since longitudinal rows and columns each contribute a factor of $\omega$. Each null sign contributes at least $2N$ zeros by the required eigenspace dimension. Hence the determinant is

$$
 (-1)^{3N}\det A\ \omega^{2N}(\omega^2-|k|^2)^{2N}.
$$

For a fixed timelike $n$ the two temporal charts on the quotient by $n$ have change-of-basis determinant of magnitude $|\omega'/\omega|^N$. For each color this follows by adjoining $n$ to the three spatial basis covectors and taking their four-volume. Congruence squares the ratio, so $\det A$ itself is observer independent. Along the null ray above it therefore equals its vacuum value one. In a null basis a boost on two-forms has weights $0,\pm1$. Along the positive ray, covariance makes each entry of the pairing a Laurent polynomial of powers $-2$ through $2$ in $t$. Continuity at zero removes the negative powers. Since $\det A=1$, the inverse is also polynomial there, with a nonzero linear term fixed by the original interaction. It must be unbounded. An unbounded entry survives in $-k\times A^{-1}d$ by choosing a unit $k$ perpendicular to both its input and output spatial axes. This rules out uniformity in the stated variables, without excluding field-dependent changes of norms.

## G5 · Checks and scope

[Heisenberg and Trenkler, §III](https://arxiv.org/pdf/1908.09328#page=5) discuss the massive two-form and vector dual in four dimensions. [Ünlütürk and Ramazanoğlu](https://arxiv.org/pdf/2406.15321#page=2) analyze frozen symbols in interacting form theories. Their models differ from the stipulated color tensor. The proof here does not assume that their conclusions transfer. I inspected the papers and their [JCAP](https://doi.org/10.1088/1475-7516/2020/05/019) and [Physical Review D](https://doi.org/10.1103/PhysRevD.110.084036) publication records through arXiv metadata. A targeted notice search found no applicable correction or retraction. No priority claim follows.

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and python-flint 0.9.0. The host uses exact integer companion matrices for the two determinant polynomials. In particular $\det(I+tU+t^2V)$ equals $\det(I-tT)$ for $T$ with block rows $(-U,-V)$ and $(I,0)$. It checks rational determinants, temporal positivity, the temporal chart formula, ranks and dual ranks. A fresh offline PCP-OS guest independently uses spacetime component contractions, polynomial interpolation and the spatial evolution matrix modulo 1,000,003. Coefficients come from consecutive-node forward differences in the binomial polynomial basis, of degree at most 36 for three active colors. Denominators and pivots are checked at division. Seven inactive colors supply unit normalized factors and the free polarizations.

| Input in active colors | $\rho$ | Defect when the quadratic tuning is deleted |
|---|---:|---:|
| Vacuum | 1 | 0 of 6 |
| Old critical magnetic field | 111361 | 4 of 6 |
| Null amplitude 17 | 1 | 6 of 6 |
| Noncommuting equal-strength electric and magnetic generators | 721 | 4 of 6 |
| Six mixed components | 497981027418490559281 | 6 of 6 |

In the fourth row take $X_{12}=J_{12}$ and $X_{03}=J_{23}$ with subscripts on $J$ denoting colors. Both ordinary color-traced quadratic field invariants vanish, yet the original $L_X$ is singular. Damping by these two scalars alone with unit vacuum multiplier would fail.

All 30 signed metric tests at $k=(0,0,1),(1,2,2),(2,-2,1)$ retained six transverse polarizations for three active colors. Removing the last term in $M_Y$ while keeping the same $\rho$ changed 20 nullities. All five guest rows matched the host residues and rank counts. The comparator rejected 109 mutations. A modular rank can drop at an exceptional prime. Here the rational ranks were independently calculated. The guest and verifier share a host. These tests check finite examples of the tensor calculation. The all-field bound and polarization count are mathematical arguments.

## G6 · Finding

**Supported in scope.** The rational replacement $\widehat M=\rho M_{\phi X}$ preserves the first interaction, is regular for every real curvature and has exactly 30 physical principal polarizations per sign on the metric cone for ten colors. The polynomial variant is available when only the first jet must match. This resolves the constructive question at $B=0$. The original critical failure of Q18.2 stands. The strictly stronger demand for uniform conditioning over all fields in the stated variables fails. No claim about nonlinear predictivity, ultraviolet completion or measurements follows.

This review used Core, Mathematics, Science and Quality Assurance 1.0 from the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four method source digests matched the parent basis. Work used retrieval, inspected primary sources and executed local checks. The reasoning and code are available for review. Model generation is opaque, and the review controls are procedural. Release to the parent and one signed research checkpoint were the delegated scope.
