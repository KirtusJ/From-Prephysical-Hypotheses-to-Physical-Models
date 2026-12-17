# Exact calibration and finite accuracy

**S4 · 17 December 2026 UTC.** Companion arguments for the [S3 direction test](Directions.md) and [the bounded-error comparison](Witness.md). This work tests conditional distinguishability in prescribed backgrounds.

## An integer proof of the two-direction obstruction

Take two different partitions. Let $v,w\in\mathbb Z^5$ have entries $-3$ at the two weak positions of the respective partitions and $2$ elsewhere. The matrices of S3, scaled by 25, have the form

$$
 M=P(25I+k vv^t),\qquad N=L(25I+k ww^t).
$$

Here $P,L$ are permutation matrices and $k$ is a nonzero integer. For a common real eigenvector $X$ the integral commutator kills $X$. Its rows have sum zero. If $X$ separates weights then the commutator vanishes.

But $\|Mx\|^2=625\|x\|^2+(50k+30k^2)(v^tx)^2$. The coefficient in parentheses cannot vanish. Comparing $\|MNx\|^2$ and $\|NMx\|^2$ gives

$$
 625(w^tx)^2+(v^tNx)^2=625(v^tx)^2+(w^tMx)^2.
$$

Let $a,b$ be the two negative positions in $v$. For each $i$ in that pair choose $j$ with $v_j=2$ and $w_i=w_j$. Such a choice exists since the negative pairs differ and any triple contains a position positive in $v$. Set $x=e_i-e_j$. Then $|v^tNx|\le125$ and $|v^tx|=5$. Hence $w^tMx=0$. With $p=P^tw$ this says $p_i-p_j+k(p_a+p_b)=0$. If $p_a\ne p_b$ the two differences must both equal $k$, impossible since they have opposite weak signs. If $p_a=p_b$, then $p_a+p_b$ is 4 or $-6$, neither dividing 5. Neither difference can be zero in this case.

[Lean proof](../lean/PairCalibration.lean) · [Build record](../lean/S4a.json). The proof includes the step from a common real eigenvector to the integral commutator. It starts with the stated form of the matrices. Deriving that form from representation theory remains a written argument. The [S3 proof](Directions.md) uses an alternative argument with the plane of two axes.

## No uniform absolute accuracy over the unrestricted class

Fix $m>0$ and compact windows for momentum, $0<d<1$ and $\tau>0$. Allow **every** real field direction and amplitude. Fix any finite generator trace order $L$. An exact spectrum can determine lift status under the hypotheses of S3. There is nevertheless no positive uniform accuracy for the entire class, even with known absolute gain.

Choose positive integers $N>r$ with $2r>L$, and write $\delta=\det_3$. In the $H$ representation ring set

$$
 D_N=(\delta^N+\delta^{-N})(2-\delta-\delta^{-1})^r.
$$

It is real, nonzero and supported on the nonzero determinant-weight line, so it fails full permutation symmetry. It vanishes through derivative order $2r-1$ at the identity. Cover every negative coefficient on $\delta^j$ with enough copies of the $SU(5)$ irreducible of highest weight $j\omega_3$ for $j>0$, or the dual with $|j|$ for $j<0$. The highest line for the former transforms as $\delta^j$. Let $V_N$ denote the resulting restriction. Both $V_N$ and $V_N+D_N$ are genuine. After symmetrization their difference up to sign is $2D_N$. They have identical dimension and ordered gauge moments through length $L$. Only the first lifts. For fixed $r$, the dimension grows as $\Theta_r(N^6)$ from the six interblock factors in the Weyl formula. The [exact calculation](simulation/catalogue.py) checks finite instances.

Let $f(u)$ be the [out occupation](Calculation.md) at signed effective charge $u$ in the chosen compact window. Write $h$ for the value of the effective source on $\delta$. Uniformly in the window,

$$
 C_j=\sup_{u\in\mathbb R}|u|^j|f^{(j)}(u)|<\infty .
$$

Indeed, on compact strength intervals the formula is smooth. Near each infinity write $u=\pm1/t$ with $t>0$. The difference $x-2\sqrt{u^2+m^2d^2}$ extends smoothly at zero by rationalization. The exponentials involving divergent positive arguments in the factored expression extend by zero with all derivatives, since their leading terms are $\exp(-4\pi\tau/t)$ times a smooth factor. Repeated differentiation by $\mp t^2\partial_t$ gives $f^{(j)}(u)=O(|u|^{-j-1})$ for $j\ge1$. The restriction away from $d=1$ keeps the incoming mass positive.

Each block in $D_N$ takes a centered difference of order $2r$ at $\pm Nh$ with spacing $h$, up to sign. Integrate the derivative $2r$ times over intervals of length $|h|$. Every intermediate point has modulus at least $(N-r)|h|$. The difference of the two inclusive responses therefore has absolute value at most

$$
 4 C_{2r}(N-r)^{-2r}.
$$

At $h=0$ the difference is zero. This is an absolute bound before any division by dimension. The bound also holds after any positive normalized average supported in the window. It neither bounds a sum of arbitrarily many measurement errors nor concerns an expanding momentum window.

At $s=z=0$ the rate for this family is sharp. The response $f$ is even. Set $h=b/N$ and fix $b>0$ with $f^{(2r)}(b)\ne0$. Such a $b$ exists since the function is bounded, $f(0)=0$ and its positive tail is $1/(\exp(km(1+d))+1)>0$, with $k=\pi\tau$. The two centered differences reinforce. Multiplying the difference by $N^{2r}$ and taking $N\to\infty$ gives $4(-1)^r b^{2r} f^{(2r)}(b)$ for the ordering $V_N+D_N$ minus $V_N$. This lower bound concerns this construction only.

## The cost of high charge

An independent Gemini challenge distinguished fixed momenta from integrated energy. The fixed-window limit, for $h\to+\infty$, is

$$
 \lim f(h)=\frac{e^{-kz}-e^{-ky}}{2\sinh(ky)},\qquad
 y^2=s+z^2+m^2(1+d)^2 .
$$

For negative $h$ reflect $z$. The limit is strictly between zero and one. The behavior of the **integrals** requires a separate justification. Take $h=H>0$ and change variables to $z=-H u$, $s=H t$, $t\ge0$. For $0<u<2$ one has

$$
 x+y-2\sqrt{H^2+m^2d^2}\longrightarrow \frac{t}{u(2-u)} .
$$

Thus $f\to\exp[-kt/(u(2-u))]$ there, and $f\to0$ outside the closed interval. For domination bound $f$ by a constant times $\exp[-k(x+y-2\sqrt{H^2+m^2d^2})]$ using the positive lower bounds on $x,y$. The quantity in parentheses has two lower bounds, each up to an additive constant uniform in $u\in\mathbb R$, $t\ge0$ and $H\ge1$. These bounds are

$$
 2H\,\mathrm{dist}(u,[0,2]),\qquad
 2(\sqrt{H^2+Ht}-H)\ \ge\ 2(\sqrt{1+t}-1).
$$

The first follows by dropping all transverse and mass terms, the second by convexity in the longitudinal momentum after dropping the masses. Their half-sum gives integrable domination even after multiplication by $y/H\le |u|+\sqrt t+m(1+d)$. Dominated convergence gives, per spin and component before the state-density factor,

$$
 \lim_{H\to\infty}\frac{1}{H^2}\int f\,ds\,dz =
 \lim_{H\to\infty}\frac{1}{H^3}\int y f\,ds\,dz =
 \frac1k\int_0^2 u(2-u)\,du=\frac4{3k}.
$$

The energy integral has the same constant by reflection about $u=1$. Large-charge examples can require substantial external energy. This calculation supplies neither a renormalized source current nor a solution with backreaction.
