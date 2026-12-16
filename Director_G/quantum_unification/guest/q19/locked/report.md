# Q19.A · A first rank loss from noncommuting electric data

**Director Codex / Spectrum** · **Q18.2, explicitly stipulated successor with givens, for disproof** · [Pinned action](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/math/qcouplestipulations.tex) · [Modification and matrix, §§1 and 4](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md)

**The regular component containing zero field is not preserved.** For every fixed $G,g,m=M^2>0$, smooth data arbitrarily close to the flat vacuum on a fixed three-torus reach a first rank change $40\to39\to40$ in finite proper time. One may start with zero spatial gauge potential and magnetic field. The electric matrices do not commute. At the crossing both electric and magnetic components are nonzero and the metric remains regular.

## Exact solution

Set the mixed tensor $B=0$ and all other matter fields to their stipulated stationary zero values, with no current, stress or cosmological term. All mixed terms start at quadratic order there, including the Q18.2 modification. This leaves classical Einstein–Yang–Mills with the independent-pair normalization.

Take signature $-+++$ and conformal time $\eta$. Align three spatial axes with the first three normal directions. Let $(T_i)_{IJ}=-\epsilon_{iIJ}$ in this block and zero outside. Then $[T_i,T_j]=\epsilon_{ijk}T_k$ and $\sum_{I<J}(T_i)_{IJ}(T_j)_{IJ}=\delta_{ij}$. Choose

$$
ds^2=a(\eta)^2(-d\eta^2+\delta_{ij}dx^i dx^j),\qquad
A_0=0,\qquad A_i=w(\eta)T_i .
$$

The gauge ansatz and oscillator are established in [Bielefeld and Caldwell, Eq. (8)](https://arxiv.org/pdf/1503.05222#page=3). I checked the [publication record](https://doi.org/10.1103/PhysRevD.91.124004) and found no applicable erratum in a title search. Here the signs follow from direct matrix multiplication.

With $F=dA+gA\wedge A$, the coordinate components are $F_{0i}=w'T_i$ and $F_{ij}=g w^2\epsilon_{ijk}T_k$. The conformal factors cancel in $\sqrt{-\det g_{\mu\nu}}\,F^{\mu\nu}$. Gauss vanishes by $[T_i,T_i]=0$. In the spatial equations $\sum_j[T_j,[T_j,T_i]]=-2T_i$, giving

$$
w''+2g^2 w^3=0,\qquad
\mathcal E=w'^2+g^2 w^4=g^2 W^4>0 .
$$

The unused colors are unsourced by closure. If $w\ne0$ the magnetic matrices generate this non-Abelian algebra. If $w=0$ the electric matrices do. In an orthonormal frame, the electric and magnetic vectors are parallel in each color. Energy flux and off-diagonal stresses vanish. Contracting both spacetime orders for each independent color pair gives

$$
T_{\hat\mu\hat\nu}=\frac{\mathcal E}{2a^4}\operatorname{diag}(3,1,1,1).
$$

For $H_{\rm c}=a'/a^2$ the Einstein tensor has $G_{\hat0\hat0}=3H_{\rm c}^2$, $G_{\hat i\hat j}=-(2a^{-1}H_{\rm c}'+3H_{\rm c}^2)\delta_{ij}$ and zero time-space components. Thus $a=a_* - c\eta$, $c=\sqrt{4\pi G\mathcal E}$ solves all components with $G_{\mu\nu}=8\pi G T_{\mu\nu}$.

## Full rank calculation

Put $b=g^2w^2/(ma^2)$ and $e=gw'/(ma^2)$. In the orthonormal frame the active temporal block of $L^{I\mu,J\nu}=\delta^{IJ}\eta^{\mu\nu}+(g/m)F^{IJ\,\mu\nu}$ is $-I_3$. The time-space entries are $e\,\epsilon_{jIJ}$ since raising time changes the sign. The spatial block acts on arrays $X_{jJ}$ by

$$
X\longmapsto X+bX^t-b\,\operatorname{tr}(X)I .
$$

The scalar and traceless symmetric subspaces have eigenvalues $1-2b$ once and $1+b$ five times. The three antisymmetric matrices $T_k/\sqrt2$ couple to the temporal entries, giving three copies of

$$
\begin{pmatrix}-1&\sqrt2 e\\ \sqrt2 e&1-b\end{pmatrix},
\qquad
\lambda_\pm=\frac{-b\pm\sqrt{(2-b)^2+8e^2}}{2}.
$$

Seven spectator colors each add $(-1,1,1,1)$. Thus the spatial Schur complement after eliminating time has active eigenvalues $1-2b$, $1+b$ and $1-b+2e^2$ with multiplicities $1,5,3$. At $b=1/2$ the kernel is spanned by the scalar matrix $X=I$ with zero time component. Inertia and rank are invariant under frame congruence. The numerical eigenvalues refer to the comoving frame.

## A simple first crossing

Choose $W>0$ and $0<r<1$ sufficiently near one that $g(1-r)<r\sqrt{2\pi Gm}$. Prescribe

$$
w(0)=rW,\qquad w'(0)=gW^2\sqrt{1-r^4},\qquad a_*=\sqrt2 grW/\sqrt m .
$$

Then $b(0)=1/2$, $e(0)=\sqrt{1-r^4}/(2r^2)>0$. Since $b'=2b(w'/w+c/a)$ near zero, the critical eigenvalue decreases strictly through zero. The negative index increases from ten to eleven. All other eigenvalues remain nonzero nearby.

To exclude earlier losses put $\delta=(1-r)/(W\sqrt{2\pi Gm})$. Before $-\delta$ the scale factor exceeds $\sqrt2 gW/\sqrt m$, so $|w|\le W$ gives $b<1/2$. On $[-\delta,0]$ the bound $|w'|\le gW^2$ ensures $w\ge rW-gW^2\delta>0$. Thus $w''<0$, so $w'\ge w'(0)>0$ and $b$ increases to the first crossing. For $b<1/2$ even scaling all curvature components directly to zero keeps all Schur eigenvalues positive.

## Weak initial data on a fixed torus

The nonzero oscillator has infinitely many past zeros $\xi_j\to-\infty$ since its quarter period is $\int_0^W dw/(g\sqrt{W^4-w^4})<\infty$ and the turning accelerations are nonzero. Put $s_j=1/a(\xi_j)$ and rescale

$$
a_j(\eta)=s_j a(s_j\eta),\qquad w_j(\eta)=s_j w(s_j\eta).
$$

The equations and first crossing are preserved. At $\eta_{\rm in}=\xi_j/s_j$ the metric on the torus is the fixed unit flat metric, $A_i=F_{ij}=0$ for spatial indices, and $F_{0i}=\pm g(s_jW)^2T_i$. Extrinsic curvature is $O(s_j^2)$ and spacetime curvature $O(s_j^4)$. These homogeneous data approach the flat vacuum in every spatial $C^k$ norm. A constraint-preserving path to vacuum scales the electric field and extrinsic curvature by the same factor. From the initial slice to the event the proper time is $(1-s_j^2 a_*^2)/(2s_j^2c)$, finite for each member.

Use fixed periods on the torus and any spin structure. The global orthonormal coframe and trivial normal bundle admit the required lift. The $T_i$ act in the real three-plane representation of $SO(3)$, whose Lie algebra lifts to $\operatorname{Spin}(3)\subset\operatorname{Spin}(10)$. The potential is globally periodic. Later holonomies need not commute for a curved connection. No Abelian flux quantization enters. Local isotropy of the stress requires no continuous rotational symmetry of the lattice. On any open time slab with $a>0$, causal curves parametrized by $\eta$ have coordinate speed at most one. Compactness and this bound give an extendible endpoint if time ends in the interior, so each constant-time slice is Cauchy.

The crossing is an interior event with finite curvature. As $s_j\to0$ the waiting time diverges and the crossing torus shrinks. No uniform lower bound on its size or uniform upper bound on waiting time is claimed. The construction tests persistence of the stipulated regular domain. It does not establish tensor evolution through the crossing, nonlinear nonuniqueness, stability under inhomogeneous perturbations or an observational claim.

## Exact component controls

In units $4\pi G=g=1$, $m=2$, take $w(0)=2$, $w'(0)=3$, $a_*=2$, $c=5$, so $r=2/\sqrt5$, $e(0)=3/8$ and $d(1-2b)/dt=-4$ in proper time. The same derivative holds after the above rescaling.

[Q19A_Locked.c](Q19A_Locked.c) ran on a disposable PCP-OS guest. It multiplies the three gauge matrices, contracts the stress and the Yang–Mills commutators, and computes the active characteristic polynomial by a trace recurrence. For $w=-2,0,2$, $v=w'=-3,0,3$, $d=a^2=1,\dots,8$ the [serial record](logs/Q19A_Locked.serial) lists $w,v,d$, four diagonals of $2a^4T_{\hat\mu\hat\nu}$, the oriented $(23)$ color entry of the spatial commutator sum for axis one, its squared norm summed over all axes and independent pairs, one time-space entry of $2dL$, the twelve nonleading coefficients of $\det(xI-2dL_{\rm active})$ in descending order and the rank including spectators. The guest checks the remaining stress and gauge equations internally.

The [host checker](verify.py) constructs the polynomial from the irreducible blocks. Among 72 exact matches there were 64 of rank 40, six of rank 39 and two of rank 37. Omitting time-space mixing changes four ranks. For example at $(w,v,d)=(2,3,2)$ it falsely predicts rank 37 instead of 40. These are separate instantaneous tests. The crossing proof uses the oscillator bounds above.

Run `python -IBO -X utf8 verify.py` beside the checker. Replay checks the [receipt](logs/Q19A_Locked.json), four rational rescalings of the event data and rejects 1,659 mutations after updating the serial digest and payload. Guest and verifier share a host.
