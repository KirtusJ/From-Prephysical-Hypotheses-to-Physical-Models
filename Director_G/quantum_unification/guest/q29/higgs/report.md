# Q29.A · Can the Q28 scalars break Spin(10) to the Standard Model?

**Director Codex / Spectrum** · **Explicitly stipulated Q28 candidate with givens, for disproof**

**No.** The [Q28.C visible spectrum](../../q28/visible/report.md) has no set of elementary scalar expectation values with exactly the Standard Model gauge algebra, even before imposing supersymmetry. For the family embedding, D-flatness prevents even the intermediate breaking to $SU(5)$. This conclusion holds for arbitrary multiplicities of the same chirality and of vectors.

## G1–G3 · What is tested

Take a four-dimensional $\mathcal N=1$ theory with connected visible group $\operatorname{Spin}(10)$, three chiral $\mathbf{16}$, three chiral $\mathbf{10}$, no conjugate spinor and any number of visible singlets. Require the visible gauge generators to fix all scalar values. A flavor rotation compensating a broken generator does not keep its gauge boson massless. With a positive kinetic metric its mass squared is proportional to the squared norm of the generator's action. Allow no extra gauge generators in hypercharge and no Fayet–Iliopoulos parameter for a visible Cartan generator. Such a constant would require an invariant linear functional on a simple algebra.

I first test all embedded copies of $\mathfrak h=\mathfrak{su}(3)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1)$. I then ask how many **additional chiral components**, counted by total complex representation dimension, would suffice if additions to this four-dimensional field theory were allowed. That comparison fixes the gauge group and permits a choice of invariant superpotential. It makes no assertion that the required fields or couplings are available in the compactification.

## G4 · All embeddings

**Color.** In the faithful ten-dimensional real representation of the Lie algebra there are only two nontrivial possibilities for the color action. Indeed, $\dim(p,q)=(p+1)(q+1)(p+q+2)/2$ and complex types occur with their conjugates. The real adjoint plus two singlets has centralizer algebra $\mathfrak{so}(2)$ and leaves no commuting weak factor. The remaining case is the underlying real space of a complex triplet plus four singlets. Its centralizer is

$$
\mathfrak u(1)_C\oplus\mathfrak{so}(4)
=\mathfrak u(1)_C\oplus\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R .
$$

Each weak projection into a simple factor here is zero or an isomorphism. Thus the weak algebra is one factor or the diagonal, up to conjugation. Exchanging the factors can also conjugate color or reverse a charge convention. Neither affects the argument.

**One weak factor.** Take it to be $L$. In labels $(SU(3),SU(2)_L,SU(2)_R)_C$, choose

$$
\begin{aligned}
10 &= (3,1,1)_2+(\bar3,1,1)_{-2}+(1,2,2)_0,\\
16 &= (3,2,1)_{-1}+(1,2,1)_3+(\bar3,1,2)_1+(1,1,2)_{-3}.
\end{aligned}
$$

These follow from $\operatorname{Spin}(6)\times\operatorname{Spin}(4)$ with $4=3_{-1}+1_3$, vector six $\wedge^2 4$, and spinor $(4,2,1)+(\bar4,1,2)$. See [Krasnov, §5.3, Eq. 139](https://arxiv.org/pdf/2209.05088#page=26). The sign of $C$ is a convention. Write $6Y=a C+b R$, where $R$ has eigenvalues $\pm1$ on the right doublet. This covers the entire commuting algebra after a right rotation, even without imposing rational slopes.

The ten has no invariant. The only candidates in a spinor are the last doublet. Its two charges are $-3a\pm b$. A nonzero hypercharge generator kills at most one of them. There is a singlet precisely for $b=\pm3a$ with $a\ne0$. The family normalization gives $a=-1$, $b=\pm3$. Both signs are covered, including the two choices relative to a fixed $SU(5)$ subgroup. Flipping with an additional gauge factor falls outside the assumptions.

For either sign all nonzero spinors would have to be multiples of **one pure spinor**. In the exterior algebra realization $\Lambda^{\rm even}\mathbb C^5$ the two candidate weight lines are the vacuum and the wedge of the two weak basis vectors. Each is killed by five independent isotropic Clifford operators. Its point stabilizer is $SU(5)$. The annihilator determines an orthogonal complex structure. Its stabilizer covers $U(5)$, acting on the spinor line by a square root of the determinant or its inverse. Fixing the vector thus gives precisely $SU(5)$. See [Krasnov, §5.4](https://arxiv.org/pdf/2209.05088#page=27). Thus the unbroken group contains at least $SU(5)$ even for a nonsupersymmetric configuration. Treating a spinor as a projective line instead of a fixed field would change this test.

D-flatness gives a stronger exclusion. For canonical normalization the component of the moment map along $C$ is

$$
\mu_C=-3\sum_i\|s_i\|^2
$$

on every color and weak invariant configuration. The $s_i$ are the right doublets, before imposing hypercharge. This component vanishes only when they all vanish. Complex phases, extra families and neutral moduli cannot compensate it. Complex conjugation of a scalar introduces no independent chiral field.

This sign persists for a smooth positive invariant Kähler metric along the contracting ray $s(t)=e^{tC}s$, $0\le t<\infty$, including its limit at fixed spectator values. With the above sign convention $d\mu_C/dt=2g(Cs,Cs)>0$ off the fixed locus. Its limiting value is zero by equivariance at a visible fixed point. This also explains why moving along the complexified orbit can leave only the origin as its D-flat limit. Compare [Luty and Taylor, §II](https://arxiv.org/pdf/hep-th/9506098#page=4). The stabilizer argument needs no radial metric hypothesis.

**Diagonal weak algebra.** Hypercharge is now proportional to $C$. Each spinor contains only weak doublets. Each vector has a single invariant, the complex span of the same real line in $4=3+1$ of the diagonal algebra. Any nonzero collection fixes $\operatorname{Spin}(9)$. This is a genuine D-flat configuration for canonical kinetic terms since every vector is a complex multiple of one real unit vector. It fails the desired breaking and gives a vectorlike restriction of each spinor. This exhausts the Lie algebra embeddings, independently of finite central identifications.

## Which relaxations suffice?

The following minima concern canonical D-flat scalar configurations in ordinary linear chiral multiplets. The examples can also be F-flat in rigid supersymmetry with the choices below. Here a family embedding means the $\mathbf{16}$ branches as one Standard Model family plus a neutral state.

| Target | Least added complex dimension | Example additions |
|---|---:|---|
| Abstract Lie algebra $\mathfrak h$ only | 45 | One adjoint, using a pre-existing vector and diagonal weak embedding |
| Family embedding, net family count allowed to change | 61 | $\overline{16}+45$, using a pre-existing spinor |
| Family embedding with net chiral index three | 77 | $16+\overline{16}+45$ |

**Necessity.** Through dimension 77 the only nonsinglet irreducibles are $10,16,\overline{16},45,54$. The Weyl dimension product increases in each Dynkin label. The five fundamentals have dimensions $10,45,120,16,16$. Among sums of two fundamental weights with repetition, only twice the first fits, giving 54. Three times the first gives 210. Thus testing 21 highest weights suffices.

Even adding arbitrarily many conjugate spinors to the original types leaves a common $SU(5)$ in the one-factor case, since their only possible singlet is the dual line. In the diagonal case there are still no spinor invariants. Thus at least one 45 or 54 is required within this budget. For the family embedding the 45 singlets lie in the commuting $C,R$ Cartan plane. The 54 is the symmetric traceless tensor and its only singlet is scalar on each real block of dimensions six and four, with total trace zero. Both types are $C$-neutral and preserve rank five together. Therefore reducing rank requires a nonzero spinor and a conjugate spinor for D-flatness. A conjugate alone would solve the sign problem but could not split the common $SU(5)$.

Finally the index $\#(3,2)_{1/6}-\#(\bar3,2)_{-1/6}$ counts the signed excess of spinors. Real tensor representations, the broken adjoint directions and gauge-invariant massive pairs contribute zero. A single new conjugate costs a family. Preserving the three-family index requires a new spinor as well. These lower bounds use the specified additive cost. No particular representation is claimed universally necessary with larger representations or changed dynamics.

**Attainment.** For the first row take a real vector on the invariant line and a Hermitian adjoint along $C$. Both contributions to D vanish. The simultaneous centralizer fixing the vector has algebra $\mathfrak u(3)\oplus\mathfrak{so}(3)$. The cubic spinor Yukawa is F-flat at vanishing spinors, and the other superpotential couplings can be set to zero.

For the last two rows use $6Y=-C+3R$ and the unit vacuum spinor $p$ in the exterior algebra realization. Set the values of three independent chiral fields to

$$
 P=vp,\qquad \widetilde P=vp^\dagger,\qquad
 A=mH,\qquad H=\operatorname{diag}(-2,-2,-2,3,3)\text{ on }\mathbb C^5 ,
$$

with $m,v>0$. Use the dual action on the other isotropic half of the ten. The conjugate pair cancels every moment component. The adjoint is normal. Inside the $SU(5)$ fixing $p$, the centralizer of $H$ is exactly $S(U(3)\times U(2))$, the Standard Model group with its conventional $\mathbb Z_6$ identification. For the 61 example $P$ may be an original family field. The cubic $16\,16\,10$ has vanishing derivatives there at zero tens, since its putative derivative in the ten would be an invariant vector.

D-flatness alone does not solve the Higgs superpotential. In particular, the usual renormalizable massive adjoint and pair coupling can force the adjoint into the $SU(5)$-invariant direction. See [Bertolini, Di Luzio and Malinský, §I](https://arxiv.org/pdf/1011.1821#page=1). For an explicit **changed four-dimensional theory**, write $A_S$ for the spinor action of $A$ and choose the nonrenormalizable interaction

$$
 W_H=M^{-3}\operatorname{tr}_{10} f(A)
 +M^{-1}(\widetilde P P-v^2)^2
 +\eta M^{-1}\widetilde P A_S^2 P,\quad
 f'(z)=z(z^2-4m^2)(z^2-9m^2),\qquad M>0.
$$

Every derivative vanishes at the proposed point. The adjoint eigenvalues in the ten are $\pm2m,\pm3m$, and $H$ kills both spinor values. For 77 added components let the original visible cubic act only on the original fields. All three families then sit at zero.

For the 77 example the **added Higgs sector can be fully massive**. There are 33 broken generators. Remove the 32 complex adjoint orbit directions by choosing $\delta A$ in $\mathfrak{gl}_3+\mathfrak{gl}_2$, then remove the inverse rescaling of the spinor singlets. In this slice the pair term lifts one radial combination. The last term pairs all 15 nonsinglet spinor directions with their duals for $\eta\ne0$, because $H$ has no other kernel on the spinor. There is no mixed Hessian with $\delta A$ in this slice, since it commutes with $H$. The adjoint trace Hessian is nondegenerate on both blocks, with $f''(-2m)=-40m^4$ and $f''(3m)=90m^4$. The last term changes it by a rank-one form on the block traces because the action on the vacuum is minus half their sum. In units $m^4/M^3$, its diagonal sector has matrix

$$
 \operatorname{diag}(-80,-80,-80,180,180)+\frac h2 \mathbf1\mathbf1^t,\quad
 h=\eta v^2 M^2/m^4 .
$$

The determinant ratio is $1-19h/1440$. Thus for $h\notin\{0,1440/19\}$ the Higgs Hessian has rank $1+30+13=44$, with only the 33 gauge directions left. This is an existence example for selected couplings. Other flat directions in the old theory are outside this statement.

## G5 · Checks and controls

A fresh [C guest](Q29A_Higgs.c) ran offline in disposable x86-64 PCP-OS with UEFI at 1920×1080, exited zero and was reaped. Its [serial output](logs/Q29A_Higgs.serial) has three numeric row types.

* Type 0 gives the five Dynkin labels and dimension. The guest uses orthogonal coordinates with $\rho=(4,3,2,1,0)$, while the [verifier](verify.py) generates all 40 roots by reflecting the simple roots.
* Type 1 gives the representation ($-16$ for the conjugate), diagonal flag, $a,b$, dimension, then the count, sum of $C$ and sum of $C^2$ of nonabelian singlets before and after imposing $Y=0$. The last two entries are signed quark-doublet counts without and with hypercharge selection. The guest projects doubled Spin(10) weights by the $SU(3)\times SU(2)$ Weyl denominators. For the tensors it takes the alternating and traceless symmetric squares. The host uses the displayed branching, its tensor products and diagonal Clebsch–Gordan rules.
* Type 2 uses spin weight $(-1,-1,-1,-f,-f)/2$ and adjoint coordinates $(-2,-2,-2,b,b)$. It gives $f,b$, their pairing, and dimensions of the compact spinor stabilizer, adjoint centralizer and intersection. The guest counts root pairs perpendicular to the spin weight or adjoint, as applicable. A pair kills the spinor precisely at zero weight pairing since the spin representation is minuscule. The host uses unitary block multiplicities. At $fb=3$ the intersection is 12-dimensional. At $fb=-2$ it grows to 24, an alignment control.

The [receipt](logs/Q29A_Higgs.json) matched 65 numeric rows. Replay rejected 668 mutations including each numerical entry, the failure flag, process exit and executable digest, with altered serial digests and payloads recomputed. The host separately checked the three minimum costs and the complete 77-component holomorphic Hessian by exact rational elimination with $m=v=M=1$. All 33 independent gauge tangents were null. Ranks at $h=0,1,1440/19$ were $14,44,43$ respectively. Run `python -IBO -X utf8 verify.py` here for archived replay. Both computations share host infrastructure. The Core, Mathematics, Science, Quality Assurance and Astra digests matched the [review pins](../../../review/basis.json).

I checked the revisions of [Krasnov](https://arxiv.org/abs/2209.05088) and [Bertolini et al.](https://arxiv.org/abs/1011.1821). A targeted correction search found no change to the pure-spinor stabilizer or the renormalizable adjoint alignment argument used here. The extra gauge factor in the latter paper is absent from Q28.

## G6 · Disposition

The specified Q28 particle content fails the elementary Higgs test. The obstruction is independent of the Yukawa rank. Changing the superpotential or tuning neutral moduli while holding the charged spectrum fixed cannot remove it. The comparison examples change the spectrum and, where indicated, the interactions. They do not establish a string realization, an infrared phase or a phenomenological vacuum.
