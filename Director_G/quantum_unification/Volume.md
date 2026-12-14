# Can a volume choice remove the apparent kinetic difference?

14 December 2026 UTC · Q10.4 · Director Codex

**Yes, for the two prescriptions below and on the specified time scale.** In [the comparison in flat measure](Ordering.md), two kinetic rules left a relative quadratic phase. Here I change the integration measure in each rule, transport both wavefunctions to the same flat space and repeat the comparison. A term from the determinant of a finite matrix cancels the relative phase. Both evolutions still have an energy problem.

This is a conditional calculation in the [vacuum reduction](Vacuum.md). A useful precedent for separating the volume and ordering decisions is [Bastianelli, Corradini and Vassura, equation (2.3)](https://arxiv.org/pdf/1702.04247). A curvature potential is still possible even in a covariant particle Hamiltonian. Nothing here selects a unique prescription for quantizing gravity.

## Choices and conclusion

Use the notation of [Ordering](Ordering.md). The field $z$ has two real components, the spatial circle has length $\ell=2\pi$ and $P$ keeps signed odd modes $|n|<2K$. The metric $G$ at $\phi=z/h$ has radial eigenvalue 1 and transverse eigenvalue $(\sinh r/r)^2$ for $r=|\phi|$, $h=\sqrt{\kappa t}$. Write $D=2K/\ell$ and $R=1-P$. On configuration space in the original variable $\phi$, take the following **densities** relative to flat measure.

* With $C_1=P G^{-1}P$, use $\rho_1=\exp(D\int\log(\sinh r/r)\,dx)$. This is a local prescription normalized to the dimension of the band. It is a choice. It need not be the Riemannian volume of $C_1^{-1}$.
* With $C_2=(PGP)^{-1}$, use $\rho_2=\det(PGP)^{1/2}$ on the retained space. This is its finite-dimensional Riemannian volume.

Take the kinetic operator $-\rho_i^{-1}\operatorname{div}(\rho_i C_i\nabla)/(2\kappa t)$ in $\phi$. Keep the spatial potential, change of scale, quadratic phase and vacuum centering of the earlier comparison. Identify states first by multiplication by $\sqrt{\rho_i}$. Denote the resulting flat evolutions by $\widetilde U_i$. For $T\asymp K^{1/4}$, $\lambda=T^2/K^2$ and $v$ in compact real intervals,
$$
 e^{iv\mu A Q_K}\widetilde U_i(T+\lambda v,T)
 \ \xrightarrow{\rm strong}\
 \exp\left[-iv\left(\nu W-\frac{Q}{6\kappa^2\ell^2}\right)\right],
 \qquad i=1,2 .
$$
Here $Q,W$ are the integrated Wick square and fourth power of the two-component field, $A=\ell^{-1}\sum_{0<n<2K,\ n\ {\rm odd}}1/n$, $\mu=4/(9\kappa^2\ell)$ and $\nu=\mu/8$. The relative unitary now tends strongly to the identity. The common divergent shear remains.

## Derivation

Put $\sigma=\tfrac12\log\rho$. In the kinetic form the transformed derivatives are $\nabla-\nabla\sigma$. Integrating their cross term by parts gives the additional potential in $z$ coordinates
$$
 V_\sigma=\tfrac12 \operatorname{div}(C\nabla\sigma)
                  +\tfrac12(\nabla\sigma)^T C\nabla\sigma .
$$
The multiplication by the square root of the original density is **time independent in the original variables**. This order avoids a spurious extra time derivative. The raw form-domain construction in [Ordering](Ordering.md) applies with the measures multiplied by their positive smooth densities. Equivalently, use the same argument for the unflattened raw forms. On compact sets the densities have positive lower and finite upper bounds. At each fixed band the inverse density factors on the pulled-back trial vectors cancel the measure in their squared norms. Derivatives of the factors cost at most polynomial times exponential growth in the field norm. Compact cutoff approximation and the integrated residual estimate therefore still apply.

Write $H(u)=|u|^2I-uu^T$. The two logarithms start with the same quadratic part. Through degree four,
$$
 \begin{aligned}
 \sigma_1&=\frac{D}{12h^2}\int |z|^2
          -\frac{D}{360h^4}\int |z|^4+\cdots,\\
 \sigma_2-\sigma_1&=\frac{\operatorname{Tr}(P H(z) R H(z) P)}{72h^4}+\cdots .
 \end{aligned}
$$
Indeed $\sigma_1=\frac14\operatorname{Tr}(P\log G\,P)$. The linear terms of the two log expansions cancel, while the quadratic terms distinguish the square of the compression from the compression of the square. The quadratic metric jet is $H(z)/(3h^2)$. In particular the second difference would be lost by commuting the logarithm and the projection.

The leading gradient is $Dz/(6h^2)$, and $Cz=z$ exactly, so its divergence is a scalar and its squared contribution is $D^2\int |z|^2/(72h^4)$. The coordinate Laplacian of $\int |z|^4$ is $16D\int|z|^2$. The centered local correction is therefore $-D^2 Q_K/(120h^4)$ to this order.

For the second correction write the trace as the double integral of
$$
 P(x-y)R(x-y)(z(x)\cdot z(y))^2 .
$$
The kernels multiply here, with the delta in $R$ acting on smooth trigonometric polynomials. The two derivatives at the same point produce terms proportional to $\int P(s)R(s)\,ds=0$. The mixed derivative is $12P(x-y)z(x)\cdot z(y)$. Thus the additional Laplacian is diagonal with coefficient $12Y_r/\ell^2$ for external label $r$, where
$$
 Y_r=\#\{(p,q)\in S_K^2:|p+q+r|\ge 2K\},\qquad
 S_K=\{\pm1,\pm3,\ldots,\pm(2K-1)\}.
$$
The factor $1/2$ in the potential and the denominator 72 leave $Y_r/(12\ell^2 h^4)$. After division by $K^2$ the multiplier $Y_r$ tends to one on fixed labels. The squared error weighted by $1/r^2$ vanishes by the edge estimate in [Ordering](Ordering.md). This is the norm estimate needed on fixed polynomial vectors.

In units of $1/(\kappa^2\ell^2)$ the two shifts are $-1/30$ and $-1/30+1/12=1/20$. Adding these to $-2/15$ and $-13/60$ respectively gives $-1/6$ twice.

## Why higher derivatives of the determinant are harmless here

It is important to bound the Hessian as an operator, since bounding every entry separately and summing can cost an extra power of the band size. Measure variations $v,w$ in the spatial $L^2$ norm. Let $J=PGP$. Use
$$
 \partial^2_{vw}\log\det J=
 \operatorname{Tr}(J^{-1}J_{vw}-J^{-1}J_v J^{-1}J_w).
$$
In the following bounds suppress fixed polynomial factors in $1+\|z\|_\infty$ and exponentials $\exp(c\|z\|_\infty/h)$. The trace norm of a compressed multiplication with entries bounded by $|v w|$ is $O(D\|v\|_2\|w\|_2)$ by factoring it into two Hilbert–Schmidt maps. Indeed $\|vP\|_{\rm HS}^2$ per component equals $D\|v\|_2^2$. A single derivative inside a trace costs $O(D\|v\|_2)$ using the constant function as the other factor. Two separate first variations use the same pair of Hilbert–Schmidt bounds. The intervening operators use operator norm.

Expand the direct factors and their first two variations through order $h^{-4}$. For the inverse use $J^{-1}=I-E+E^2-J^{-1}E^3$, $E=J-I$, and $\|J^{-1}\|\le1$. The suppressed factors then bound the discarded gradient and Hessian in norm by $O(K h^{-6})$. The pointwise density obeys the same estimate by elementary Taylor remainders at zero and exponential bounds outside a fixed neighborhood. No convergent global log series is assumed.

For the quartic gradient in the divergence one may replace $C$ by $I$ at cost $O(K^2 h^{-6})$. The Hessian trace uses dimension $4K$ and $\|C-I\|=O(h^{-2})$. The sum of the differentiated rows costs $O(Kh^{-2})$, since each orthonormal sine or cosine has bounded supremum. Cross terms in the gradient square and all higher terms obey the same error estimate. The suppressed factors cost powers of $\log(eK)$ on every fixed particle ceiling by the grid estimate in [Ordering](Ordering.md). Multiplication by $T^2/K^2$ leaves a power of the logarithm divided by $T$, which vanishes. The added potential commutes with the shear. The graph-path argument now gives the stated propagator limit.

## Finite checks and limits

The cancellation is asymptotic. With $X_r=\sum'|p/q|$, $Z_r=r^2\sum'1/|pq|$ on the same exterior set as $Y_r$, the vacuum-to-pair coefficient of rule one minus rule two at order $h^{-4}$, after taking out the common $1/\ell^2$ and the coordinate-pair normalization, becomes
$$
 \frac{6X_r-3Y_r-3Z_r}{72}-\frac{Y_r}{12}
     =\frac{2X_r-3Y_r-Z_r}{24}.
$$
For $r=1$ this is strictly negative by the exact harmonic-sum identity in [Ordering](Ordering.md). At other labels both signs occur. [Direct differentiation of the compressed trace](checks/volume.py) counted 388,128 ordered contributions for 78 choices of $K,r$. The [saved comparison](checks/volume.json) has 54 negative and 24 positive residuals. Reversing the sign of the new term would already fail at $K=1$. [VolumeMatch](lean/VolumeMatch.lean) checks the coefficient arithmetic and selected identities.

The result concerns these measures on one fixed band in one coordinate choice. It neither removes the possibility of other counterterms nor proves a continuum limit at fixed positive time. It also leaves the preparation problem. What is the energy cost of approximating the common limiting phase?
