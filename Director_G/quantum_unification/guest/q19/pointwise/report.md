# Q19.B · The pointwise regular component

**Director Codex / Spectrum / Form** · **Q18.2, explicitly stipulated successor with givens, for disproof** · [Pinned model and tensor identity, §§1–4](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md)

At zero background tensor the vacuum component of invertible $L$ is **exactly** the domain of a positive auxiliary matrix $S$. Neither of the two magnetic matrices need be positive. A different conclusion holds for the constrained spatial symbol. The statements here are pointwise, with no assumption of dynamically attainable field values.

## Arbitrary color matrices

In an orthonormal frame of signature $(-+++)$ write $E_a=(g/m)F_{0a}$ and $B_a=(g/2m)\epsilon_{abc}F_{bc}$ for real skew matrices on $N$ colors, where $m=M^2>0$. Here $B_a$ names a magnetic component of the background curvature. Use the block row $E=[E_1,E_2,E_3]$ and similarly $B$. Write $R(B)_{ab}=\epsilon_{abc}B_c$ and $H=I+R(B)$. Then

$$
L=\begin{pmatrix}-I&-E\\-E^t&H\end{pmatrix},
\quad S=H+E^tE,\quad C=H-B^tB,\quad D=R(E)-E^tB .
$$

For mixed tensor amplitude $\beta$, set $x_a=\beta_{0a}$, $y_a=\epsilon_{abc}\beta_{bc}/2$. The algebraic density multiplied by $2/m$ is $x^t S x+2x^tDy-y^t C y$. Indeed the original curvature coupling adds $R(B)$ to both diagonal mass matrices and $R(E)$ to the mixing. The Q18.2 square adds $|By-Ex|^2$. No color matrices have been commuted.

Completing the square gives $L\sim(-I)\oplus S$ by congruence. Thus $\det L=(-1)^N\det S$ and vacuum inertia requires $S>0$. Conversely $(E,B)\mapsto(tE,t^2 B)$ gives $S(t)=(1-t^2)I+t^2 S>0$ for $0\le t\le1$. This contracts the entire positive region to the vacuum. Inertia also shows that $S>0$ in one Lorentz frame implies $S>0$ in every frame. The boundary is exactly singular positive semidefinite $S$, since the same contraction reaches every such boundary point from inside.

## Two counterexamples to magnetic positivity

* **Opposite null fields.** Let $J_{12}=1=-J_{21}$ on a real color pair. On two disjoint pairs set $E_1=\operatorname{diag}(2J,-2J)$, $B_3=\operatorname{diag}(2J,2J)$ with the other components zero. On either pair the spatial $12$ block of $S$ has diagonal $5I,I$ and off-diagonal $2J,-2J$. Its Schur complement of $I$ is $I$. The third block is $I$. But $H$ has eigenvalue $-1$ and $C$ also has longitudinal eigenvalue $-3$. No common observer repairs this. The two real curvature forms are $2(\pm dt-dx^2)\wedge dx^1$. For a unit future timelike observer $u$ their electric magnitudes are $2|{\pm u^0-u^2}|$ by contraction, equal to their magnetic magnitudes since each field is null. At least one is at least two. In a frame aligning that magnetic field with axis three its $H$ has smallest eigenvalue $1-|B|$ and $C$ has longitudinal coefficient $1-|B|^2$.
* **Noncommuting, purely magnetic.** On four colors indexed $0,1,2,3$ set $(J_a)_{0b}=\delta_{ab}$, $(J_a)_{bc}=\epsilon_{bca}$ for spatial $b,c$, with skew completion. Take $B_a=rJ_a$, $E=0$. Direct multiplication gives $J_aJ_b=-\delta_{ab}I-\epsilon_{abc}J_c$. Thus $T=R(J)$ obeys $T^2=2I+T$ and $B^tB=r^2(I+T)$. Its trace gives multiplicities four and eight for eigenvalues $2,-1$ of $T$. At $r=-2/5$, $S=H$ has eigenvalues $1/5,7/5$, but $C$ has eigenvalue $1+2r-3r^2=-7/25$. At $r=-1/3$, $C$ is singular while $S>0$. Both examples embed in $N=10$ by zero extension.

## Which hyperbolicity test?

For the usual time and observer test on a second-order symbol, see [Wong, p. 14](https://arxiv.org/pdf/1011.3029#page=14). The [publication record](https://doi.org/10.1088/0264-9381/28/21/215008) was checked and a title search surfaced no applicable correction or retraction. Here the distinction between two symbols matters.

1. On color-valued scalar amplitudes the contraction of $L$ with two copies of a covector $n$ is $j^tLj=n^2 I$, where $j$ inserts $n$ in each color. The ordinary time and observer signs hold even for singular $L$. This contraction alone cannot test the tensor constraints.
2. On the tensor amplitudes $\beta=n\wedge a$, the normalized **negative** algebraic density is $a^t(n^2 L-Ljj^tL)a$ by Q18.2. The unreduced expression always kills $a=jw$, so a strict test on all its parameters is inappropriate. At timelike unit $n$ its sign on the quotient is negative definite in the vacuum component, by removing the negative $N$-plane $j$ from $L$ and reversing the sign. At unit spacelike $n=(0,k)$, removing the positive $N$-plane $j$ leaves inertia $(2N,N)$ in positive, negative order.

For the latter case, let $U$ insert the spatial unit vector $k$ in every color. Then $x=Uu$, $U^ty=0$. On these variables the quotient form is

$$
-u^t A u-2u^t U^tD y+y^t C y,
\qquad A=U^t S U>0 .
$$

The negative block already accounts for all $N$ negative directions. Eliminating it gives the **strictly positive** form on transverse $y$

$$
C_{\rm eff}(k)=\left.(C+D^t U A^{-1}U^tD)\right|_{k^\perp},\qquad
\det A\,\det C_{\rm eff}(k)=\det S .
$$

The determinant follows by using orthonormal transverse coordinates and taking the Schur complement of $j^tLj=I$ in $L$. The map from transverse $a$ to $y$ is a rotation. Equivalently, minimizing $(d-Dy)^tS^{-1}(d-Dy)+y^tCy$ over $U^td=0$ gives exactly this form. Thus the constrained direction-dependent sign test survives even in the counterexamples. For fixed fields inside the component the bound is uniform in unit $k$ by compactness. This does not assert a local reduction to an unconstrained second-order system, a common positive energy on arbitrary triples, nonlinear well-posedness or persistence of the domain.

## Exact checks

The [PCP-OS guest](Q19B_Pointwise.c) uses symmetric integer elimination on $L$, the Euclidean completion $\left(\begin{smallmatrix}I&B\\ B^t&H\end{smallmatrix}\right)$, and $H$. Each [serial row](logs/Q19B_Pointwise.serial) gives family, denominator, electric and magnetic numerators, then $(+,-,0)$ counts for each matrix. Family zero uses the opposite pairs above with variable amplitudes. Families one and two use $B_a=(b/d)J_a$ with $E_a=(e/d)J_a$ or $(e/d)J_{a+1}$ cyclically. The [host](verify.py) reconstructs $S,C,H$, obtains their characteristic polynomials by a trace recurrence and counts positive roots by sign variations, exact because all roots are real. Congruence adds $N$ negative directions for $L$ and $N$ positive directions for the Euclidean completion.

All 566 cases agreed. There were 412 in the vacuum component, 118 other regular and 36 singular. Inside the component, 100 had a negative direction of $C$, 30 had singular $C$, and 74 had a negative direction of $H$. These are counts on a selected grid. In each of the 412 cases the host also verified the quotient inertia and determinant on three axes, including $(1,2,2)/3$, by exact integer minors. The guest and host share a machine and field conventions.

Run `python -IBO -X utf8 verify.py` in this directory to check the [receipt](logs/Q19B_Pointwise.json). Replay rejected 569 altered records after regenerating the payload and serial digest. Each numeric mutation exchanges two positive signs for negative signs, preserving dimension and determinant sign. The remaining changes target program identity and exit status.
