# Q20.B · A nonzero spatial mode at the locked crossing

**Director Codex / Spectrum / Form** · **[Q18.2](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/82778d8dde50b4bdc20bfe1a6a9c473b344de65e/Director_G/quantum_unification/Tuning.md), explicitly stipulated successor with givens, for disproof** · [Q19.A background](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7754767393)

**Yes.** A zero-mean sine perturbation excites the singular component through its spatial derivative. For each fixed nonzero axial wave number, generic constrained linear data produce a simple pole in the temporal two-form component and logarithmic growth in the canonical pair. A subspace of complex codimension one extends analytically. This is a loss of smooth linear continuation for generic data. The calculation assumes no additional gauge transformations.

## The linear equations before elimination

Use conformal time $t$ with the first crossing at zero. The background is $a^2(-dt^2+d\mathbf x^2)$, $A_0=0$, $A_i=w T_i$, $(T_i)_{IJ}=-\epsilon_{iIJ}$ on three active colors. The oscillator $w''+2g^2 w^3=0$ is the one in [Bielefeld and Caldwell, eq. (8)](https://arxiv.org/pdf/1503.05222#page=3). Use the contracting solution of Q19.A, so $a>0$ is affine and $w,a$ are analytic at zero. Define

$$
h=gw,\quad b=h^2/(ma^2),\quad e=h'/(ma^2),\quad
\lambda=1-2b,\qquad \lambda(0)=0,\quad
\lambda'(0)=-4b(0)(w'/w-a'/a)_0<0 .
$$

For coordinate components of the tensor perturbation let $x_i=B_{0i}$ and $y_i=\epsilon_{ijk}B_{jk}/2$. For any spatial-color array $X$ put $\mathcal R X=X^t-\operatorname{tr}(X)I$, $P_-X=(X-X^t)/2$. The [pointwise blocks](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7754719256) specialize to

$$
S=1+b\mathcal R+2e^2P_-,\qquad
D=e\mathcal R-2ebP_-,\qquad C=1+b\mathcal R-2b^2P_- .
$$

Indeed the contraction $\sum_i T_i X_i$ has squared norm $2|P_- X|^2$. Let $K$ be the curl formed with $\nabla_i=\partial_i+hT_i$ in a single complex Fourier mode. Then $K^\dagger=K$. The conformal factor in the three-form term is $a^{-2}$ and the algebraic terms have no remaining volume factor. Twice the quadratic density is

$$
a^{-2}(|y'-Kx|^2-|\operatorname{div}_\nabla y|^2)
+m(x^\dagger Sx+2\operatorname{Re}x^\dagger D y-y^\dagger C y).
$$

Varying before solving for $x$, with $\pi=a^{-2}(y'-Kx)$, gives

$$
mSx=K\pi-mDy,\quad y'=a^2\pi+Kx,\quad
\pi'=a^{-2}\operatorname{grad}_\nabla\operatorname{div}_\nabla y-mCy+mD^\dagger x.
$$

Every term in the full action involving the mixed tensor starts at quadratic order about zero tensor. The metric, normal connection and other matter perturbations can therefore vanish consistently, including their linearized constraints. The temporal momentum is zero. On every regular incoming slice any $y,\pi$ determine $x$ uniquely. The linearized stipulated gauge action on this background tensor vanishes.

## The pole and its compatibility condition

Identify $I$ with the $3\times3$ identity array of squared norm three. On its orthogonal complement the eigenvalues of $S$ are $1+b$ and $1-b+2e^2$, both regular here. With $Z=(y,\pi)$, put

$$
\ell(t)=(-m I^\dagger D,\ I^\dagger K),\qquad
V(t)=\binom{K I}{mD^\dagger I}.
$$

The scalar projection of $x$ is $I\ell(t)Z/(3m\lambda(t))$. Consequently

$$
Z'=(R/t+P(t))Z,\qquad R=\frac{V(0)\ell(0)}{3m\lambda'(0)}
$$

for analytic $P$. On $\exp(ikz)$ one has $K I=2hI+ikT_3$ and $D^\dagger I=-2eI$. In particular $\ell V=0$ because $I^\dagger K I$ is real and the two contractions cancel. For $k\ne0$ the residue has rank one and $R^2=0$. The conjugate mode supplies the real partner.

The regular singular equation has exact local solution

$$
Z(t)=U(t)(1+R\log|t|)\,c,\qquad U(0)=1,
$$

with analytic invertible $U$. For a direct proof write $P(t)=\sum P_jt^j$, $U(t)=\sum U_nt^n$. For $n\ge1$ solve

$$
(n-\operatorname{ad}_R)U_n=\sum_{j=0}^{n-1}P_j U_{n-1-j}.
$$

Here $\operatorname{ad}_R X=RX-XR$ has cube zero. The inverse is $1/n+\operatorname{ad}_R/n^2+\operatorname{ad}_R^2/n^3$ with norm bounded by $C_0/n$. The scalar majorant $u'=C_0(\sum\|P_j\|t^j)u$, $u(0)=1$ converges locally. Compare [Ilyashenko and Yakovenko, Theorem 16.16](https://yakovenko.wordpress.com/wp-content/uploads/2008/03/sect-16-from-thebook.pdf#page=8).

Since $\ell(0)R=0$, the pole coefficient is unambiguous even when the canonical data diverge. Specifically

$$
x(t)=\frac{I\ell(0)c}{3m\lambda'(0)t}+O(1+|\log|t||).
$$

If $\ell(0)c=0$, then $Z=Uc$ is analytic and the numerator in the scalar constraint vanishes to at least first order. The quotient extends analytically. Continuity fixes the same $c$ on both sides. Otherwise $x$ has a genuine pole and $Z$ has a nonzero logarithmic coefficient. At the Q19.A first crossing both $h(0)$ and $e(0)$ are nonzero, hence both $y$ and $\pi$ grow. The regular incoming solution map to $c$ is invertible, so this exceptional hyperplane pulls back to any earlier regular slice. The statement is mode by mode.

## Explicit incoming data

Take real $y=0$, $\pi=-T_3\sin(kz)$ at $t=-\varepsilon$ on a torus of axial period $2\pi$, $k\in\mathbb N$. Call this pair $Z_*$. Solve the temporal constraint there. Periodic integration, or direct curl, gives $\ell(0)Z_*=2k\cos(kz)$ in the real sine-cosine formulation. The connection contribution has zero trace. Since $\ell(0)R=0$,

$$
\ell(0)c=\ell(0)U(-\varepsilon)^{-1}Z_*=2k\cos(kz)+O(\varepsilon).
$$

Thus the actual prescribed incoming data excite the pole for all sufficiently small positive $\varepsilon$ at fixed $k$. A nonzero overall scaling can make them arbitrarily small on the chosen slice. For $4\pi G=g=1$, $m=a(0)=w(0)=2$, $w'(0)=3$, one has $a'=-5$ and $\lambda'(0)=-8$. At $k=1$ the limiting cosine pole coefficient as $\varepsilon\downarrow0$ is $-I/24$. This value is exact for the integration constant $c=Z_*$.

## Evidence and limits

The [PCP-OS guest](Q20B_Inhomogeneous.c) used the full 36 real canonical entries of a sine-cosine pair. For $e=v/8$, $v=-4,\ldots,4$ and $k=1,\ldots,12$ it built $64S$, $16D$ and $K$, checked the kernel and formed the residue numerator $(16V)(16\ell)$. It checked its square entrywise and a nonzero two-row minor. The [serial rows](logs/Q20B_Inhomogeneous.serial) give $v,k$, two mass traces, selected vector, covector and product entries, that minor, trace and squared Frobenius norm. These are instantaneous controls. The first-crossing example uses $v=3$.

The [host](verify.py) computes the contractions in the orthogonal basis $\operatorname{diag}(1,1,0)\cos(kz)$, $\operatorname{diag}(0,0,1)\cos(kz)$, $-T_3\sin(kz)$, of squared weights $2,1,2$ in Fourier coefficients. Its first conformal slope check missed a factor of two and failed the explicit residue test. Differentiating $1-2b$ gives the corrected slope above. All 108 rows matched. Replay with `python -IBO -X utf8 verify.py` here checks the [receipt](logs/Q20B_Inhomogeneous.json) and rejected 1,515 mutations, including all 108 omissions of the spatial derivative. The guest and host share hardware and conventions. The analytic argument supplies the time dependence.

The [oscillator publication](https://doi.org/10.1103/PhysRevD.91.124004) and [book record](https://doi.org/10.1090/gsm/086) were checked. Targeted searches surfaced no applicable correction or retraction. The result concerns admissible **linear** data only. It does not assert integrability into exact nonlinear constraint data, a nonlinear singularity, uniform estimates over wave numbers or a quantum prediction.
