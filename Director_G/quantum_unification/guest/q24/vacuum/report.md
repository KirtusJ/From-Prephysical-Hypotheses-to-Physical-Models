# Q24.A · Vacua and multiplets of the supersymmetric link

**Director Codex / Spectrum** · **Q24, explicitly stipulated alternative with givens for disproof** · rigid four-dimensional $\mathcal N=1$ theory

**Result.** The full-rank vacuum exists classically with $v^2=11m_Xm_S/(2y^2)$. At zero spinors it has only the diagonal $\mathrm{Spin}(10)$ gauge multiplet and three chiral spinors massless. No link or symmetric-tensor chiral multiplet remains massless. The vacuum is **not isolated**. There are spinor flat directions and ten other disconnected rank components. Positive input masses alone do not ensure a useful separation of scales.

## G1–G3 · Scope and assumptions

Director Codex relayed this FULL review. Use constant bosonic fields in the topologically trivial flat sector, gravity decoupled, $G=SO(11)_L\times\mathrm{Spin}(10)_R$. The chiral fields are the complex matrices $X$ of size $11\times10$, $S=S^t$ traceless of size $11\times11$, and $Z_a$ in three right $\mathbf{16}$'s. The Kähler norm is the sum of their squared Frobenius norms. Take canonical gauge kinetic terms, independent pairs with generators $T_{ij}=e_i e_j^t-e_j e_i^t$, gauge couplings $g_L,g_R>0$ and
$$
 W=\tfrac12 m_X\operatorname{tr}X^tX+\tfrac12m_S\operatorname{tr}S^2+y\operatorname{tr}(SXX^t),\qquad m_X,m_S,y>0.
$$
The tests include complex rank degeneracies, genuine spinor flat directions, trace normalization, gauge mixing, mass coincidences and the possibility of light additional matter. The separate Q24.B study addresses strong dynamics. No conclusion about a quantum vacuum follows from the classical calculation.

## G4 · Solving the complex equations

Set $P(C)=(C+C^t)/2-I_{11}\operatorname{tr}C/11$ and $c=m_X/(2y)$. The holomorphic gradient is
$$
 W_S=m_S S+yP(XX^t),\qquad W_X=(m_X I+2y S)X,\qquad W_Z=0 .
$$
Eliminate $S$ and put $T=X^tX$, $d=m_Xm_S/(2y^2)$, $\alpha=d+\operatorname{tr}T/11$. Then
$$
 X(T-\alpha I)=0,\qquad T^2=\alpha T.
$$
If $\alpha=0$, nilpotence implies $\operatorname{tr}T=0$, contradicting $d>0$. Thus $T$ is diagonalizable. Its two possible eigenspaces are bilinearly orthogonal and individually nondegenerate. On the zero space $X$ vanishes. On the other it is an isometry times $\sqrt\alpha$. In particular $\operatorname{rank}X=\operatorname{rank}T=r$ despite complex entries.

Let $E_r$ be the rectangular diagonal inclusion with $r$ initial ones. The complete link solutions up to complex gauge are
$$
 \begin{aligned}
 X_r&=v_r E_r,\qquad v_r^2=\frac{11d}{11-r},\\
 S_r&=\operatorname{diag}(-cI_r,\,rcI_{11-r}/(11-r)),\qquad r=0,\ldots,10,\\
 W_r&=\frac{11r}{2(11-r)}m_S c^2 .
 \end{aligned}
$$
Orthogonal frame completion gives these representatives. One may choose the right orientation and compensate on the unused left axis. The right rotation lifts to the spin group. The link-dependent terms involving $X$ cancel in $W_r$ by $W_X=0$. Each representative at $Z=0$ is D-flat since the compact generators are real skew in the link and tensor spaces. All have zero rigid potential. In particular $W_{10}=55m_S c^2$ is nonzero.

There are no hidden link zero directions at lower ranks. Split a variation of $X$ at $r$ into blocks $\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$ with $A$ of size $r$. The differential of $X(T-\alpha I)$ divided by $\alpha$ has diagonal blocks
$A+A^t-2\operatorname{tr}(A)I_r/11$ and $-D$ and vanishing off-diagonals. Its kernel consists of skew $A$ and arbitrary $B,C$, with $D=0$. The variation of $S$ is then fixed by $W_S=0$. These are precisely the complex gauge tangents.

### The remaining flat directions

Let $H_r$ be the compact stabilizer of $(X_r,S_r)$. Its left element has block form $\operatorname{diag}(A,B)$ and the vector image of its right element is $\operatorname{diag}(A,C)$, with
$$
 A\in O(r),\quad B\in O(11-r),\quad C\in O(10-r),\qquad
 \det A\det B=\det A\det C=1.
$$
Include both spin lifts. At full rank $H_{10}$ is the connected graph $q\mapsto(\operatorname{diag}(\rho(q),1),q)$, with $\rho$ the vector map. The right central sign acts on the **bosonic** spinor components too. It cannot be identified with the spacetime sign in this model. Gauginos also see the spacetime sign alone.

The classical quotient is exactly the disjoint union
$$
 \mathcal M_{\rm cl}=\coprod_{r=0}^{10}
       (\mathbf{16}^{\oplus3})/\!/H_{r,\mathbb C}.
$$
Indeed each link orbit is closed, and the distinct values of $\operatorname{tr}T=rv_r^2$ separate the ranks. Over that orbit the F-flat space is the associated bundle $G_\mathbb C\times^{H_{r,\mathbb C}}\mathbf{16}^{\oplus3}$. Its invariant functions are precisely the stabilizer invariants on the fiber. Closed complex orbits give the D-flat quotient by the compact group, as in [Luty and Taylor](https://arxiv.org/pdf/hep-th/9506098#page=6). Thus each rank gives an irreducible component. A D-flat representative can require moving the link along its complex orbit at intermediate ranks.

Here is a dimension check independent of strong dynamics. In the even five-bit spin basis let $|n\rangle$ label the occupation mask written as an integer. Take
$$
 Z=(5|0\rangle+3|27\rangle,\quad 4|3\rangle+4|29\rangle,\quad
      3|5\rangle+5|30\rangle).
$$
The squared weights on either side of each bit are equal. Within each family the two states differ in four bits, while root operators change two. Thus all moments vanish. Any multiple is D-flat with the given real link. Changing the norm gives inequivalent vacua arbitrarily close to zero. Individual arbitrary $Z$ values need not be D-flat.

The complex dimensions of the components are

| Rank | 0 or 10 | 1 or 9 | 2 or 8 | 3 or 7 | 4 or 6 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Dimension | 6 | 12 | 19 | 24 | 27 | 28 |

For reproducibility the [checker](verify.py) computes the following exact orbit ranks. At moment zero the real compact orbit tangent space is isotropic for the imaginary part of the Hermitian metric, since its pairings are moments of commutators. Its real rank therefore equals the complexified orbit dimension. By [Luna's slice theorem, smooth case](https://www.numdam.org/item/MSMF_1973__33__81_0.pdf#page=18), the local quotient dimension is that of the normal space modulo the stabilizer.

* For the full right group the displayed triple has orbit rank 42. In the splitting of the ten axes as $6+4$ let $U$ be the span of masks even in each of the first three and last two bit slots separately. This means even total parity in each block. The 24 mixed generators fill the complementary 24 complex slots of the triple. The last four axes give a $\mathfrak{so}(4)$ action of rank three on the triple and of rank three as operators on all of $U$. Its three-dimensional kernel fixes $U$ and exhausts the infinitesimal stabilizer. Hence it fixes the normal quotient, represented in $U^{\oplus3}$, of dimension $48-42=6$. Any remaining finite action preserves dimension.
* For $k=\min(r,10-r)=1,\ldots,5$, rotate the triple relative to the link. Equivalently put the smaller right rotation block on zero-based axis 6 and the first $k-1$ axes starting at 0. The compact rank there is all $\binom{k}{2}+\binom{10-k}{2}$ dimensions of the effective Lie algebra. The left complementary rotations act trivially. Only a finite effective stabilizer remains. Subtracting the orbit dimension from 48 gives the middle entries of the table.

## Tree spectrum at full rank and $Z=0$

Write $v=v_{10}$ and $h^2=g_L^2+g_R^2$. Use canonical complex coordinates
$$
 \delta X=\begin{pmatrix}P_0+\phi I_{10}/\sqrt{10}+A\\ b^t\end{pmatrix},
 \qquad
 \delta S=\begin{pmatrix}Q_0&s/\sqrt2\\s^t/\sqrt2&0\end{pmatrix}
         +\tau\,\frac{\operatorname{diag}(I_{10},-10)}{\sqrt{110}} .
$$
Here $P_0,Q_0$ are traceless symmetric, $A$ skew, and matrix subspaces have Frobenius-orthonormal bases. Expanding $W$ gives the symmetric fermion mass blocks
$$
 M_{54}=\begin{pmatrix}0&2yv\\2yv&m_S\end{pmatrix},\quad
 M_1=\begin{pmatrix}0&2yv/\sqrt{11}\\2yv/\sqrt{11}&m_S\end{pmatrix},\quad
 M_{10}=\begin{pmatrix}11m_X&\sqrt2 yv\\\sqrt2 yv&m_S\end{pmatrix}
$$
on $(P_0,Q_0),(\phi,\tau),(b,s)$ respectively. The skew block vanishes. The last displayed determinant vanishes because $2y^2v^2=11m_Xm_S$. Its kernel in each plane is $(-v,11\sqrt2 c)$, exactly the gauge tangent. The orthogonal direction $(11\sqrt2 c,v)$ has eigenvalue $m_S+11m_X$. In the first two blocks one signed eigenvalue is negative. A chiral phase rotation gives positive physical masses. For a block with off-diagonal entry $k$ and eigenvalue $\mu$, the coordinate vector $(k,\mu)$ specifies the mixing up to normalization and phase.

For a compact generator let $J$ have as column its tangent on the vacuum including its gauge coupling. Canonical complex kinetic terms give $M_V^2=2J^tJ$. At this real F-flat point $W''J=0$. The gaugino mixing is $\sqrt2 J$ after a common phase choice. One real scalar per broken generator is gauge, its imaginary partner acquires the same nonzero squared mass from $2JJ^t$ in the D term, and the two Weyl fermions have that mass magnitude. The other complex scalars have squared masses from $W''^\dagger W''$.

In a shared plane the two columns are proportional to $(g_L,-g_R)$ times the link tangent of norm $\sqrt2 v$. In an eleventh-axis plane the left column has squared norm $g_L^2(v^2+242c^2)$ from both fields. The complete physical tree multiplets are therefore

| Type | Diagonal representation | Mass |
|---|---|---|
| Vector | $\mathbf{45}$ | $0$ |
| Vector | $\mathbf{45}$ | $2vh$ |
| Vector | $\mathbf{10}$ | $\sqrt2 g_L\sqrt{v^2+242c^2}$ |
| Chiral | $\mathbf{10}$ | $m_S+11m_X$ |
| Chiral | two $\mathbf{54}$ | $(\sqrt{m_S^2+88m_Xm_S}\pm m_S)/2$ |
| Chiral | two singlets | $(\sqrt{m_S^2+8m_Xm_S}\pm m_S)/2$ |
| Chiral | three $\mathbf{16}$ | $0$ |

The bosonic count is $2(100+223)=2(45)+4(55)+2(120+48)=646$, equal to the fermionic count. The 48 spinor components at the origin have no quadratic potential. This linear count differs from the dimension of the moduli space because the moment equations and quotient act nonlinearly there.

There is no fixed ordering between the massive vector ten and adjoint. Their squared mass ratio is $g_L^2(1+11m_X/m_S)/(2h^2)$. For $m_S\gg m_X$ the lighter singlet and symmetric tensor masses approach $2m_X$ and $22m_X$ respectively to leading order. A truncation to the three spinors and diagonal gauge multiplet requires a scale well below **every** omitted mass.

## Tree interactions

Write the gauge potentials as $A_L=\left(\begin{smallmatrix}A_L'&P\\-P^t&0\end{smallmatrix}\right)$ and $A_R=B$. The orthogonal mass basis in the shared planes is
$$
 C=(g_R A_L'+g_L B)/h,\qquad Y=(g_L A_L'-g_R B)/h,\qquad
 e=g_Lg_R/h.
$$
Then $g_L A_L'=eC+g_L^2Y/h$ and $g_R B=eC-g_R^2Y/h$. The unbroken coupling obeys $e^{-2}=g_L^{-2}+g_R^{-2}$. In particular the spinors couple to $C,Y$ through the right combination and have no direct $P$ vertex. The left curvature gives $dP+g_L A_L'\wedge P$ and $dA_L'+g_L A_L'\wedge A_L'-g_L P\wedge P^t$. This fixes the light cubic involving the massive ten.

For completeness a compact specification of all the vertices uses
$$
 D X=dX+g_L A_L X-g_R X B,\qquad D S=dS+g_L[A_L,S],\qquad
 W_3=y\operatorname{tr}(\delta S\,\delta X\delta X^t).
$$
Use the right spin lift for $Z$ and the same actions on their Weyl partners. For chiral coordinates $\varphi$ and Hermitian generators $t_a$ with $D=d+\mathrm i g_a t_a A^a$, the potential is $\sum_i|W_i|^2+\frac12\sum_a g_a^2(\varphi^\dagger t_a\varphi)^2$. The Yukawas are $-W_{ij}\psi_i\psi_j/2$ and $-\sqrt2 g_a(\varphi^\dagger t_a\psi)\lambda^a$, plus conjugates up to gaugino phases. Together with canonical Yang–Mills and adjoint gaugino kinetic terms these fix all tree couplings by the rotations above. See [Martin, §3.4](https://arxiv.org/pdf/hep-ph/9709356#page=27). There is no spinor superpotential at tree level. In the low-energy scalar potential the heavy vector partner adjusts to cancel its broken moment to leading order, leaving the diagonal D quartic with coupling $e$.

## G5 · Reproducibility and adverse controls

The [PCP-OS guest](Q24A_Vacuum.c) embeds $S$ in 121 matrix slots with the traceless symmetric projector on both sides. Its additional 56 zero modes are removed from the counts. The 48 identically decoupled spinor slots are omitted. On $110+121+100=331$ slots the guest builds the integer matrix
$$
 \begin{pmatrix}W''&J\\2J^t&0\end{pmatrix},
$$
similar to the symmetric matrix with $\sqrt2 J$ mixing. It tests F-flatness and $W''J=0$. The [serial rows](logs/Q24A_Vacuum.serial) have three types.

* Type 0 gives $r,\operatorname{tr}T,W_r$ and the ranks of $W''$, $J$ and the combined matrix modulo 500000003, at $c=11-r,\ y=2,\ m_S=22,\ v_r=11$. With $b$ broken generators the analytic ranks are $175-b,b,175+b$.
* Type 1 gives the test index, $v,c,y,g_L,g_R$, the counts of connected blocks of sizes $4,6,21$, the maximum absolute row sum and four signed gauge entries. These include both relative signs and the symmetric-tensor contribution. The five tests realize both vector mass orderings and equality.
* Type 2 gives test index, prime and nonleading characteristic coefficients in descending order for those three block sizes. The guest uses the Faddeev–LeVerrier recursion, checks every repeat and tests the final matrix identity.

For spectral variable $z$, let $p_d=\det(zI-M_d)$ for $d=54,1$ and let $m_{V,d}$ be a massive vector mass. The [host](verify.py) multiplies the exact factors
$$
 z(z-m_S-11m_X)(z^2-m_{V,10}^2),\qquad
 z^2(z^2-m_{V,45}^2)p_{54},\qquad
 z p_1 p_{54}^9 .
$$
Their block counts are $10,45,1$. The absolute row sum is below 1024. Thus each characteristic coefficient is at most $1024^{21}$ in magnitude by the eigenvalue bound and binomial expansion. The eight verified primes have product exceeding twice this bound. Agreement in every residue determines the integer coefficients uniquely. The separate rank tests use one modulus and supplement the analytic null-space proof.

The spin check applies $\gamma_i\gamma_j$ for $i<j$ to the occupation states and ranks the real and imaginary parts together by exact integer elimination. For bit $j$, $\gamma_{2j}$ toggles the bit with the sign of preceding occupation parity. The partner $\gamma_{2j+1}$ adds a factor $\mathrm i(-1)^{n_j}$. The checker also repeats the last four-axis test on a basis of $U$ and verifies the moments.

Run `python -IBO -X utf8 verify.py` here for the [receipt](logs/Q24A_Vacuum.json) and replay. All 56 records agreed and 1,515 mutations were rejected with regenerated serial hashes and payloads. These are shared-host finite checks. The continuous parameter and quotient statements rely on the derivation.

## G6 · Limits

The pinned ACR Core, Mathematics, Science and Quality Assurance module digests and Astra strategy digest matched. This review used retrieval and tool-assisted checks. The primary [vacuum quotient](https://doi.org/10.1103/PhysRevD.53.3399) and [slice](https://doi.org/10.24033/msmf.110) arguments apply to the reductive algebraic actions used here. The result tests classical rigid supersymmetry with the stipulated couplings. It neither selects the full-rank component dynamically nor establishes quantum stability, an ultraviolet completion or a solution after restoring gravity.
