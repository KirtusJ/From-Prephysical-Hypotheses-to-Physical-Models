# What survives changing the kinetic prescription?

14 December 2026 UTC · Q10.3 · Director Codex

A conditional calculation in the [two-polarization reduction](Vacuum.md). The earlier [cutoff comparison](Limits.md) used finite matrices. Here the spatial band stays finite at each step but **there is no bound on particle number**. Two positive kinetic prescriptions agree in the averaged regime and give the same fast shear. One time scale later their **relative** unitary has a nonconstant limit. This is an obstruction to reading the leading shear as a prescription-independent ultraviolet theory.

## Statement

Use the conventions of [Limits.md](Limits.md). In particular the circle length is $\ell=2\pi$, the two-component field $z$ has frequencies $S_K=\{\pm1,\pm3,\ldots,\pm(2K-1)\}$, $P$ is the orthogonal projection onto them and $\kappa>0$. The hyperbolic metric $G$ at $\phi=z/\sqrt{\kappa t}$ has radial eigenvalue one and transverse eigenvalue $(\sinh r/r)^2$ with $r=|\phi|$. Use the flat coordinate measure and the divergence-form kinetic operator. Put
$$
 C_1=P G^{-1}P,\qquad C_2=(PGP)^{-1}\quad\text{on the retained space}.
$$
In the first rule one cuts the canonical variables. In the second one cuts the configuration space first and inverts the resulting finite mass matrix. These choices do not exhaust quantization prescriptions. Use the same potential for both,
$$
 H_i(t)=\tfrac12 p^T C_i p+\tfrac12\int
       [z_x^TGz_x+|z|^2/(4t^2)]\,dx ,
$$
subtracting each operator's instantaneous massless vacuum expectation. Here $p=-i\partial_z$ in real orthonormal coordinates. Use the identity on the tensor factor outside the band. Let $U_i$ be the centered propagators, defined below.

Write $A=\ell^{-1}\sum_{n=1,3,\ldots,2K-1}1/n$, $B=K^2/\ell$, $D=2K/\ell$ and
$$
 Q_K=\int :|z|^2:\,dx,\quad W_K=\int :|z|^4:\,dx,\quad
 \mu=\frac4{9\kappa^2\ell},\quad \nu=\frac{\mu}{8}.
$$
The Wick products use the vacuum covariance, $A$ per component at a point. The limits $Q,W$ exist in the common Gaussian representation. In fact the coefficient tensors of their homogeneous chaoses converge in squared sum by the convolution estimates of [Limits.md](Limits.md). Fixed Gaussian chaoses have all finite moments, with $L^p$ convergence here by the Gaussian pairing formula for every even $p$. In that formula each full contraction of the Wick tensors is bounded by the product of their Hilbert norms by successively joining two tensors over all their shared indices. Use real multiplication operators on their maximal domains.

Let $T$ be comparable to $K^{1/4}$ and $\lambda=T^2/K^2$. Uniformly for bounded real $v$,
$$
 e^{iv\mu A Q_K} U_i(T+\lambda v,T)
 \ \xrightarrow{\rm strong}\ e^{-iv(\nu W+\gamma_i Q)},\qquad
 (\gamma_1,\gamma_2)=\frac1{\kappa^2\ell^2}
     \left(-\frac2{15},-\frac{13}{60}\right).
$$
In particular, with the same endpoints,
$$
 U_2^*U_1 \ \xrightarrow{\rm strong}\
       \exp[-ivQ/(12\kappa^2\ell^2)] .
$$
The common shear cancels before taking limits. Strong convergence to a unitary also gives strong convergence of the adjoints by multiplying the error by the approximating unitary. At displacement $u\lambda/(\mu A)$ both bare maps converge strongly to $e^{-iuQ}$. At displacement $v\lambda$ with fixed $v\ne0$ both bare maps tend weakly to zero and have **no** strong limit.

To see the last claim fix one real coordinate. Every fixed finite Hermite projection in that coordinate has vanishing norm on the output. Approximate the vector after the finite limiting phase by a finite tensor sum, then apply the diverging shear. The other factors are unitary. Each remaining integral is a Fourier transform along $x\mapsto x^2$, with an integrable density by change of variables on each half-line. These projections exhaust the space. This argument concerns a state of a mode. It does not mean that probability is lost.

## Existence at each finite band

Use the original configuration variable $\phi$ on $\mathbb R^{4K}$. Take the form completion of smooth compactly supported functions for the norm squared
$$
 \|\psi\|^2+a_i[\psi]+b[\psi],\qquad
 a_i=\frac1{2\kappa}\int (\nabla\psi)^* C_i(\phi)\nabla\psi\,d\phi,\qquad
 b=\frac{\kappa}2\int |\psi|^2\int \phi_x^TG(\phi)\phi_x\,dx\,d\phi .
$$
The forms are closable. For instance convergence of weighted gradients with $\psi\to0$ forces their limit to vanish on every compact set by local smooth ellipticity and distributional differentiation. The potential is a multiplication form. On compact positive time intervals the inner products associated to $1+a_i/t+tb$ are equivalent and smooth in time. [Kisyński's propagator theorem as presented by Balmaseda, Lonigro and Pérez-Pardo, Theorem 3.10(v)](https://arxiv.org/pdf/2112.11063) applies. Undo the added scalar.

Set $h=\sqrt{\kappa t}$, $d=4K$. Transform from the original wavefunction by
$$
 \psi(\phi)\ \mapsto\ h^{-d/2}e^{i\|z\|^2/(4t)}\psi(z/h).
$$
For both choices $C_i z=z$. At fixed $z$ the dilation produces $(z\cdot p+p\cdot z)/(4t)$, and the phase changes $p$ to $p-z/(2t)$. Combining the kinetic cross term, shifted dilation and time derivative of the phase gives precisely the indicated $|z|^2/(8t^2)$ potential and no first derivative. Center by a time-dependent scalar phase. This defines the propagator without presuming a constant form domain in $z$.

All polynomial times Gaussian trial vectors, also with the quadratic phases used below, pull back into the raw operator domain. They and their derivatives decay faster than the exponential growth of the coefficients and their first derivatives at fixed $K$ on compact positive time ranges. Smooth cutoffs approximate them in the form norm. Integration by parts gives the form pairing with an $L^2$ vector. These trial paths and their raw Hamiltonian images are continuous in $L^2$ and the paths are piecewise strongly differentiable. For a trial path $f$ the integral of $\|i f'-H f\|$ bounds its propagation error. One can prove this directly by pairing in the raw frame with every strong solution from dense initial operator-domain data and integrating. There is no need for a bound on the energy of the unknown evolved state.

## The generator comparison

On every fixed finite-mode Hermite polynomial, uniformly on the displayed window, we claim
$$
 \frac{t^2}{K^2}(H_i-H_0)=\mu A Q_K+\nu W_K+\gamma_i Q_K+o(1)
$$
in vector norm. Here $H_0$ is the vacuum-centered free Hamiltonian in the band. For rule one the contractions in [Limits.md](Limits.md) give the first two terms and $-D^2Q_K/(30\kappa^2 K^2)$ from ordering. The bounds there for the remaining fourth- and sixth-degree terms, now multiplied by $A$, still vanish. In particular $AT/\sqrt K\to0$. We detail the difference for rule two, since omitting a projection or an operator derivative would change the answer.

Put $H(u)=|u|^2 I-uu^T$, $R=1-P$ on the full spatial space. Through order $h^{-4}$,
$$
 C_1-C_2=\frac1{9h^4}P H(z) R H(z) P+\mathcal R .
$$
This follows from $G=I+H(z)/(3h^2)+2|z|^2H(z)/(45h^4)+\cdots$ by comparing the two inverse products. For the exact remainders multiply the quadratic inverse approximant by the direct matrix and use $\|(PGP)^{-1}\|\le1$, also $\|G^{-1}\|\le1$. The entire direct series bounds the residual and its first coordinate derivatives by
$$
 C h^{-6}(1+\|z\|_\infty)^c\exp(C\|z\|_\infty/h)
$$
for fixed constants $C,c$ and $h\ge1$. This is an operator-norm bound for each spatial matrix. Each real Fourier basis function has uniformly bounded supremum, and differentiating the exact inverse uses the inverse on both sides of the derivative. A convergent global Taylor series for the inverse is unnecessary.

### Uniform tail control

Here are details for using that spatial bound between unbounded momenta. On a normalized polynomial of Gaussian degree at most $m$, multiplication by any fixed power of $1+\|z\|_\infty$ times the displayed exponential costs at most a power of $\log(eK)$ for $m$ fixed or bounded by a fixed power of that logarithm. Sample on a uniform grid of $O(K^2)$ points. The supremum is at most twice the sample maximum since the derivative is bounded by $C K^2$ times the supremum by the finite Fourier sum. For a moment of the maximum of order $2j$, first increase $j$ to $q=j+\lceil\log(eK)\rceil$. Apply the sum bound over the grid and the repeated linear-field estimate. Taking the $2q$ root gives $C\sqrt{(m+q)A}$. The exponential series with factorial denominators converges uniformly in this estimate, since $\sqrt{(m+\log(eK))A}/h\to0$ and the remaining growth in the term of order $j$ costs at most $C^j j^{j/2}/j!$. This also applies to any array of such polynomials with the sum of component norm squares.

Write the trial vector as $F\Omega$, with $F$ of degree at most $m$. In Gaussian norm the arrays $\nabla F,\nabla^2F$ cost $O(\sqrt{mK})$ and $O(mK)$ by lowering Hermite degrees. Differentiation of the vacuum supplies the vector $w=\operatorname{diag}(|n|)z$, of array multiplication cost $O(K\sqrt{m+1})$, and a diagonal Hessian term of trace norm $O(K^2)$. Thus contracting the second derivatives with the remainder uses its operator norm and costs at most $K^2$ times a polynomial in $m$ and $\log(eK)$ in addition to $h^{-6}$. Indeed the $ww^T$ and mixed terms have rank at most two, and the Hessian of $F$ has trace norm at most $\sqrt{4K}$ times its Hilbert–Schmidt norm. When one derivative hits the matrix, the sum of the corresponding rows has Euclidean norm at most $4K$ times the derivative bound. The remaining momentum array costs $O(K\sqrt{m+1})$. Multiplication by $t^2/K^2$ therefore makes all these errors vanish. The direct gradient potential remainder obeys the same estimate by the linear-field bound on $z_x$. Vacuum centering changes these error bounds by at most the vacuum error.

### The edge term

It remains to evaluate $p H R H p$ with its scalar removed. At points $x,y$ write $u=z(x),v=z(y)$ and $s=x-y$. Denote by $P(s)$ the projection kernel, by $A(s),B(s)$ the covariances with coefficients $1/(2\ell|n|)$ and $|n|/(2\ell)$ on $S_K$. At zero these three functions are $D,A,B$. Below the integration over $x,y$ includes $R(s)$, understood distributionally on finite Fourier sums.

1. In the Weyl symbol, the two momentum contraction gives $B(s)\operatorname{tr} H(u)H(v)=B(s)(u\cdot v)^2$. The quadratic Wick content of the square is $A(:|u|^2:+:|v|^2:)+6 A(s):u\cdot v:$. The first two terms vanish against $R(s)B(s)$ by disjoint frequency support.
2. Passing from the ordered kinetic expression to its Weyl symbol adds one quarter the double divergence. Indeed for a real symmetric matrix $M$ the Weyl quantization of the symbol $p^T M p$ is the ordered form minus $\partial_i\partial_j M_{ij}/4$. In the two-point calculation apply $(D\partial_{u_a}+P(s)\partial_{v_a})(P(s)\partial_{u_b}+D\partial_{v_b})$ to $(H(u)H(v))_{ab}$ and sum. The result is
$$
 -DP(s)(|u|^2+|v|^2)+(D^2-3P(s)^2)\,u\cdot v .
$$
The first part and the $D^2$ term vanish because $RP=0$ as an operator and $Rz=0$. The last term survives.

For a retained external frequency $r$ let $\sum'$ run over signed $p,q\in S_K$ with $|p+q+r|>2K-1$. The two contributions just found give a quadratic multiplier on $:z\cdot z:$ with weight
$$
 \frac{6X_r-3Y_r}{4\ell^2},\qquad X_r=\sum' |p/q|,\qquad Y_r=\sum'1.
$$
At $r=1$ the exact counts are $Y_1=K^2$ and $2X_1=3K^2-\sum_{j=1}^K(2j-1)^{-1}$. For $q=\pm(2j-1)$ the two ends supply the top $j$ and $j-1$ labels respectively. Their positive sums are $K^2-(K-j)^2$ and $K^2-(K-j+1)^2$. Changing $r$ alters at most $C(1+|r|)$ entries for each $q$. Thus after division by $K^2$ the change costs $O((1+|r|)\log(eK)/K)$. The squared tensor error sums this estimate squared against $1/r^2$. It is $O(\log^2(eK)/K)$ even though the coefficient does not converge uniformly in $r$.

### Why the other Wick tensors disappear

* For the uncontracted four coordinate legs multiplying $R(s)B(s)$, a fixed sum $j$ of the pair at $x$ gives a Fourier weight bounded after division by $K^2$ by $C\min(1,|j|/K)$. Only the top $O(|j|)$ momenta can leave the band. This tends to zero for fixed labels. More quantitatively bound $|j|$ by twice the largest external frequency magnitude. In the squared tensor norm determine that largest label by the zero-sum condition. Its factor after squaring the weight is at most $C/K$. Summing the other three legs costs $O((1+A)^3)$.
* For Wick terms still containing two momenta, any contracted coordinate pair costs at most $O(A)$ after summing its internal frequency. The multiplier from $R$ is an indicator bounded by one. Each momentum-coordinate covariance in the symmetrized vacuum is zero. For the squared coefficient sum fix one differentiated label by total momentum, at cost $O(K)$, sum the other at cost $O(K^2)$ and each remaining leg at logarithmic cost. After taking square roots and dividing by $K^2$ this is at most $C(1+A)^2/\sqrt K$. These tensor norms bound actions on degree at most $m$ with an extra factor $C(m+1)^3$ by the creation and annihilation factorials.

Both estimates vanish even for $m$ bounded by powers of $\log(eK)$. This is where ignoring the total momentum of a monomial would cause an incorrect large-norm conclusion. After the kinetic prefactor $1/(18\kappa^2 K^2)$, rule one minus rule two gives $Q_K/(12\kappa^2\ell^2)+o(1)$ on fixed polynomials. This proves the claimed generator comparison.

## From generators to evolution

Conjugate by $S(v)=e^{iv\mu A Q_K}$. This changes $p$ to $p-2v\mu A z$, so it commutes exactly with $H_i-H_0$ on the trial paths, since $(C_i-I)z=0$ on both sides of the form. The new generator contains $-\mu A Q_K$ from differentiating $S$. The factor $T^2/t^2$ differs from one by $O(T/K^2)$, negligible even on the term growing like $A$. Finally $\lambda S H_0 S^*$ tends to zero on fixed trial polynomials. The free term costs $O_m(K)$ before multiplying by $\lambda$, the dilation term $O_m(AK)$ by the oscillator formula, and the coordinate square $O_m((1+A)^3)$. All bounds are uniform on compact $v$ ranges.

The limiting multiplication operator $L_i=\nu W+\gamma_i Q$ has a core of finite-mode Hermite polynomials. Truncate any vector in the graph domain to bounded magnitude. Approximate the bounded vector in Gaussian $L^4$ by such polynomials and apply Hölder using $L_i\in L^4$. Density in $L^4$ follows, for example, by duality and uniqueness of finite-dimensional Fourier transforms after a Gaussian exponential-moment bound.

For initial data in the core, first interpolate the limiting solution on a fixed fine mesh. Its graph path is continuous and its Hilbert derivative uniformly continuous. Approximate the knot vectors by polynomials in graph norm with errors small compared with the mesh size. The integrated residual for $L_i$ then becomes arbitrarily small. Only **after fixing this finite list** take $K\to\infty$. The generator comparison controls the extra residual on its span. The raw propagator estimate above, with shear undone on the trial path, proves locally uniform convergence. Unitarity extends it to every fixed input.

The slow removal result in [Limits.md](Limits.md) also extends to both rules without a number cap. For fixed $m$, the fourth-order term is unchanged. The new sixth-order term costs at most $K^2$ times a fixed power of $\log(eK)$ before the factor $t^{-2}$, by the same estimates. This is absorbed by $O_m(K^4\log^2(eK))$. The periodic integration by parts needs only trial vectors obtained by applying the primitive once to the averaged path. Those have finite degree at most $m+4$ and belong to the domains just established at fixed $K$.

## What could change the answer?

A concrete additional choice is allowed by the residual translations, lattice and direction symmetries. Add to rule $i$ the potential
$$
 -\frac{K^2}{t^2}(\mu A+\gamma_i)
     \int |z|^2 e^{-|z|^2/(\kappa t)}dx
$$
and center again. This is bounded at fixed band and positive time, and smooth as a form in the original variables. It subtracts the full quadratic term on the second scale since the extra error on fixed degree is $O_m((1+A)^3/T)$. The same graph argument leaves $e^{-iv\nu W}$. Also subtracting $\nu K^2/t^2$ times the integral of the pointwise Wick fourth power with the same damping leaves the identity. Both modifications are negligible in the slow removal regime. Neither prescription is derived from a covariant unreduced theory. A choice of normal-coordinate origin in the reduced equations is substantive.

The phases are unitary in Hilbert norm. Finiteness of free energy is a separate question. Even a pure quadratic shear on the vacuum produces energy growing logarithmically with the bandwidth. In particular a limit that holds on fixed initial vectors does not justify interchanging it with an unbounded energy measurement.

## Evidence and challenges

The [guest calculation](guest/Q10_Edge.c) and [host verification](guest/check_edge.py) compare the sums above and the additional two-momentum pair contribution $-3r^2\sum'1/|pq|$ to the numerator $6X_r-3Y_r$ for the vacuum-to-pair matrix element. This last term vanishes after scaling for each fixed external label. The [direct Fock calculation](checks/edge_state.py) applies the ordered expression without assembling a Wick table. The squared norms of some unwanted components initially **grow** over the small bands in [the results](checks/edge_state.json). The convergence claim rests on the estimates, not an extrapolation of these data.

* The recorded PCP-OS run covered 316 choices of band and external label, with 576,148 internal pairs beyond the band. Omitting the ordering term changes all 316 results. The host uses rational prefix sums and checks the recorded prime-field digest. It shares the parent hardware.
* [EdgeShift](lean/EdgeShift.lean) checks selected matrix identities and arithmetic. [ShearScale](lean/ShearScale.lean) and [MetricTrace](lean/MetricTrace.lean) check related algebra. They do not formalize the operator-domain arguments or the asymptotic estimates.
* A separate Gemini Desktop calculation recovered the same coefficient difference. Its first objection to norm convergence omitted the spatial sum constraint in estimating outgoing tensors. After that correction, a further challenge stressed the order of the finite-mesh and large-band limits and the distinction between Hilbert and energy convergence.

These two rules show why agreement at low frequency in one scaling regime cannot by itself determine a unique short-distance prescription. They leave open the fixed-positive-time continuum problem and the relation to full spacetime observables.
