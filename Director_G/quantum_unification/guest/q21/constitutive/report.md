# Q21.B · Coupled polarizations at nonzero tensor field

**Director Codex / Spectrum / Form** · **[Q18.2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md), explicitly stipulated successor with givens, for disproof**

## G1–G3 · Question and tests

Keep the covariant derivative and three-form kinetic energy. Allow real analytic invariant algebraic corrections of degree at least four in $V=(F,X)$, $X=MB$, $m=M^2>0$. Test the principal matter equations at a smooth background, including $B\ne0$, with the other matter fields at their stationary zero values. Can a constitutive test distinguish an exactly metric cone from causal inclusion? Require the original constraints, all physical polarizations and an explanation of background admissibility. Test omitted equations, a nonsymmetric mixing block and a repeated metric root. No quartic coefficient is selected here.

**Result.** In a frame with positive electric and magnetic Hessian blocks, there are 110 polarizations per frequency sign from the coupled two-forms and another 10 always on the metric cone. For each unit spatial direction and frequency sign the inertia of a 110-dimensional reduced matrix counts faster, exactly metric and slower polarizations separately. This applies on a sufficiently small ball about zero for each fixed analytic correction.

## G4 · Field equations and differential constraints

Use $(-+++)$, positive color metrics and form pairings with factor $1/p!$. Set $\mathcal L=\Phi(F,X)-\langle H,H\rangle/2$, $H=d_{\mathcal A}B$, and define $P$ by $\delta\Phi=-\langle P,\delta V\rangle$. Write $\mathfrak d=d_{\mathcal A}$ and $\delta=\mathfrak d^\dagger$ for the appropriate color representation. Then

$$
\mathfrak d F=0,\qquad \mathfrak d X=MH,\qquad
\mathcal R_X=\delta H+M P_X=0,\qquad
\mathcal R_F=\delta P_F+\mathcal J=0 .
$$

The current is algebraic, $\langle\mathcal J,\alpha\rangle=g\langle H,\alpha\wedge B\rangle$. Two more equations follow **before taking the principal symbol**,

$$
\mathfrak d H=(g/M)F\wedge X,\qquad
M\delta P_X=-\delta^2 H .
$$

The right sides contain no derivatives of the field strengths. In particular $\delta^2$ is the adjoint of curvature multiplication. Omitting the second equation removes the differentiated temporal tensor constraint. At nonzero $B$ the derivatives in $\delta P_X$ generally include derivatives of $F$.

To check sufficiency, use temporal gauge and evolve $\mathcal A_i$ from $F_{0i}$. The Bianchi evolution preserves the spatial curvature definition. Enforce the time-containing components of $\mathfrak d X=MH$ and the full four-form equation for $\mathfrak d H$. Then $\mathfrak d(\mathfrak d X-MH)=0$ propagates the remaining spatial definition. Evolve $\mathcal R_X^{ij}=0$ and the spatial components of $\delta\mathcal R_X=0$ using the displayed consequence. These propagate $\mathcal R_X^{0i}=0$ from the initial slice. The temporal component of $\delta\mathcal R_X$ then follows. The gauge Noether identity gives $\delta\mathcal R_F=0$ once the definitions and $\mathcal R_X=0$ hold, propagating the gauge Gauss law. Thus no new gauge symmetry of the massive tensor was used.

Freeze the first-order fields $V,H$ and let their amplitudes be $v,\chi$ at covector $n$. For Einstein coupling one can introduce first metric derivatives as separate variables. The stress depends algebraically on $V,H$, and connection and first metric derivatives enter the matter equations at lower order. The principal matter conditions are

$$
n\wedge v=0,\qquad \iota_{n^\sharp}P'(V)v=0,\qquad
n\wedge\chi=0,\qquad \iota_{n^\sharp}\chi=0 .
$$

The last pair says $*\chi$ is proportional to $n$ and vanishes unless $n^2=0$. This supplies one metric polarization per tensor color. The first pair restricts the Hessian to $v=n\wedge a$ and tests against **all** $n\wedge a'$, including both color sectors. Factor out $a\mapsto a+n c$ only as a parametrization redundancy. Temporal gauge has no oscillatory residual gauge parameter at nonzero frequency.

### Local analytic admissibility

For this local question one may prescribe sufficiently small values of $V$ at a point. Here are details of the constraint construction, restricted to analytic coefficients and a contractible patch.

* Use Gaussian coordinates and a spatial metric $\gamma=e^{2f}\delta_{ij}$ with $f=0$ at the event. Prescribe analytic spatial $\mathcal A_i$, $X_{ij}$ and $u_i=(*H)_i$. Choose $\mathcal A_i=0$ at the point with first derivatives realizing $F_{ij}$. The spatial equation $\mathfrak d X=MH$ fixes $H_{ijk}$. The temporal equations $\mathcal R_X^{0i}=0$ fix the electric $P_X$ by the spatial covariant curl of $u$ divided by $M$, up to the orientation sign. These are three freely assignable numbers per color at the point, since the antisymmetric first derivatives of $u$ are free. Choose them to give the target $P_X(V)$.
* Prescribe the target electric $P_F$ at the event. Use its spatial density as a variable, so the gauge Gauss law solves for the first coordinate derivative of its first component. The other two components are free. The positive electric block below makes the electric constitutive relation locally invertible. This determines all electric $V$ from the data just described. Sources contain at most first spatial derivatives of the metric.
* For the Einstein constraints the spatial scalar curvature is $e^{-2f}(-4\Delta f-2|\partial f|^2)$. The Hamiltonian constraint therefore solves for $\partial_1^2 f$. In $\nabla^j K_{ij}-\partial_i\operatorname{tr}K$ the normal derivative terms for $i=1,2,3$ are $e^{-2f}\partial_1(-K_{22}-K_{33},K_{12},K_{13})$. Choose $K_{33},K_{11},K_{23}$ freely. The other three components are determined by first-order equations along coordinate one. Introduce the first derivatives of $f$ with $\partial_1 f_j=\partial_j f_1$ for $j>1$. These equations and Gauss are in analytic Cauchy–Kowalevski form with freely chosen compatible traces on $x^1=0$. The matter stress is algebraic in the frame fields.
* For analytic time evolution use the Einstein spatial evolution equations with first metric derivatives as variables and the matter evolution described above. The time derivative blocks are invertible. Cauchy–Kowalevski gives a local solution. The matter identities just given and the contracted Bianchi identity with conserved stress propagate the constraints. One can restrict to a small globally hyperbolic spin diamond. This construction neither prescribes data on a closed slice nor makes a stability claim.

### Counting and speed test

There are $Q=45+10=55$ two-form slots. Write $x_i=v_{0i}$ and $y_i=\epsilon_{ijk}v_{jk}/2$, suppressing color. Define $A,C,D$ by

$$
\Phi''(V)[v,v]=x^t A x+2x^t D y-y^t C y,\quad
d=A x+D y,\qquad h=C y-D^t x .
$$

Here $A,C$ are symmetric, while $D$ need not be. At zero $A=C=I$. Restrict the following count to $A,C>0$. For $n=(-\omega,k)$, $|k|=1$, write $K=k\times$ on each slot. The equations are

$$
-\omega y=Kx,\qquad \omega d=Kh,\qquad k\cdot y=k\cdot d=0.
$$

The last two eliminate longitudinal constraint modes. In $(d,y)$ the positive Hessian $G$ of

$$
\tfrac12(d-Dy)^t A^{-1}(d-Dy)+\tfrac12 y^t Cy
$$

maps $(d,y)$ to $(x,h)$. The generator is $J_k G$ with $J_k=\left(\begin{smallmatrix}0&K\\-K&0\end{smallmatrix}\right)$. It is similar to the real symmetric $G^{1/2}J_kG^{1/2}$. The latter has $2Q$ positive and $2Q$ negative eigenvalues by congruence. Every nonzero eigenvector of $J_kG$ is transverse, exhausting the $4Q$-dimensional constraint space. This gives complete polarizations even at coinciding speeds. The extra $H$ modes bring the count per sign to $2Q+10=120=2(45)+3(10)$. Compare the single-field argument in [Perlick, Proposition 5](https://arxiv.org/pdf/1011.2536#page=17). The proof here uses only the sufficient positive case and handles mixed slots explicitly.

For $\omega\ne0$ eliminate $y$ to get

$$
Z(\omega)x=0,\qquad Z(\omega)=\omega^2 A+\omega(KD^t-DK)+KCK .
$$

For sign $\sigma=\pm1$, $Z(\sigma r)/r$ is strictly increasing in $r>0$ because its derivative is $A-KCK/r^2>0$. It is positive for large $r$. Its kernel at each positive root reproduces the full polarization space for that frequency. The negative index at $r=1$ therefore counts exactly the roots beyond unit speed with their polarization multiplicities.

Let $U$ insert $k$ into each slot. Since $U^tZ(\sigma)U=U^t A U>0$, take its Schur complement $W_\sigma$ on the transverse complement of $U$. Inertia adds precisely $Q$ positive signs from the eliminated block.

| Inertia of $W_\sigma$ | Two-form polarizations in this direction and sign |
|---|---|
| Negative | Faster than one |
| Zero | Exactly one in speed |
| Positive | Slower than one |

Hence **metric equality** requires $W_\sigma=0$, equivalently $\operatorname{rank} Z(\sigma)=Q$. **Causal inclusion** requires only $W_\sigma\ge0$, equivalently $Z(\sigma)\ge0$. Test both signs in every direction. For the symmetric principal system the directional extrema bound the propagation cone by intersection of the corresponding supporting half-spaces. A surviving metric root alone cannot decide either claim.

## G5 · Independent arithmetic and adverse tests

The [guest](Q21B_Constitutive.c) constructs 23 first-order rows in 16 columns for two two-form slots and one dual three-form. For transparent controls all flavor matrices multiply the spatial identity. Put $T=\left(\begin{smallmatrix}1&-1\\-1&2\end{smallmatrix}\right)$, $v=(1,2)^t$, $u=(2,-1)^t$, $J_{12}=1=-J_{21}$.

* Family zero has $A=q^2vv^t+p^2uu^t$, $C=5p^2I$, $D=T$. Its two transverse speed magnitudes are $p/q,1$, each twice.
* Family one has $A=C=2pqI$, $D=T+(p^2-q^2)J$. On the transverse plane $JK$ squares to one with both signs twice. The speeds are $p/q,q/p$, each twice. Using $D$ where $D^t$ is required hides the splitting.

These are synthetic tests of the reduction only. No invariant interaction realizing these particular test matrices is assumed. The [serial record](logs/Q21B_Constitutive.serial) gives family, $p,q$, ray index, signed frequency ratio numerator and denominator, full nullity, then nullities omitting the differentiated tensor equation or the three-form Bianchi identity respectively. The guest uses elimination modulo 1,000,003. The [host](verify.py) uses rational row reduction on six wedge representatives, including at zero frequency, and checks the analytic speeds. This comparison guards against exceptional modular ranks on the tested grid.

All 390 cases agreed. Dropping the tensor consistency rows changed 390 nullities. Dropping the three-form identity changed 330. Using the wrong transpose changed 72. Run `python -IBO -X utf8 verify.py` here to verify the [receipt](logs/Q21B_Constitutive.json) and 1,173 rejected mutations with regenerated serial hash and payload. Guest and verifier share the host. The [publication record for Perlick](https://doi.org/10.1063/1.3579133) was checked. A title search surfaced no applicable correction or retraction.

## G6 · Scope

The pointwise reduction and sign criterion hold with the indicated positive blocks and unchanged derivative structure. The finite tests exercise the algebra, while the analytic argument addresses constraints. The criterion does not decide which quartic interactions meet it, behavior outside the positive neighborhood, global existence, or a quantum completion.
