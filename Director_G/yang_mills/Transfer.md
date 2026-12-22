# Intermediate separations and the spectral measure of a spatial plaquette

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Statement in lattice units

Use the periodic Wilson model and the notation of [the curvature estimate](Curvature.md). First take temporal length to infinity, with dyadic spatial sides all at least $2n$, where $n=2^{\lfloor(\log_2\beta)/64\rfloor}$. One may subsequently take a thermodynamic subsequence or let the sizes vary within these bounds. Let
$$
 A_\beta=\beta D(U_{12}),\qquad
 C_\beta(j)=\mathbb E[A_\beta(0)A_\beta(j)]-(\mathbb E A_\beta)^2
$$
at the same spatial position and integer time separation $j$. The plaquette is purely spatial. Use dimensionless **lattice** energy $E$ in this section. The transfer measure $\mu_\beta$ of the centered observable is defined by
$$
 C_\beta(j)=\int e^{-j E}\,d\mu_\beta(E).
$$
In infinite spatial volume we can take the pushforward of the compact moment law of the transfer eigenvalue $x\in[0,1]$ by $E=-\log x$, allowing $E=+\infty$ for $x=0$. Only positive times enter the normalized limit.

**Proposition 3.** For positive integers $r=r(\beta)\to\infty$ with
$$
 r^8(\log\beta)^{5/2}/\sqrt n\ \longrightarrow\ 0,
$$
and any $j_\beta/r\to t>0$,
$$
 r^8 C_\beta(j_\beta)\ \longrightarrow\ \frac{p}{2\pi^4}t^{-8}. \tag{1}
$$
For example $r=\lfloor\beta^{1/1152}\rfloor$ qualifies. Let $P_{\beta,r}$ be the probability law of $y=rE$ obtained by weighting $\mu_\beta$ by $e^{-rE}/C_\beta(r)$. Then
$$
 P_{\beta,r}\ \Longrightarrow\ \frac{y^7e^{-y}}{7!}\,dy,\qquad y\ge0 . \tag{2}
$$
Thus every fixed interval $[u,v]$ with $0<u<v<\infty$ carries positive transfer weight on the energy scale $1/r$. More precisely
$$
 r^8\mu_\beta([u/r,v/r])\longrightarrow
 \frac{p}{2\pi^4}\frac{v^8-u^8}{8!}. \tag{3}
$$
These are asymptotic statements along the specified weak-coupling sequences. They have no finite-cutoff threshold attached.

## 2. An explicit Fourier calculation

For one real color the limiting Gaussian curl covariance between the two 12-plaquettes is denoted $R(j)$. For $k\in[-\pi,\pi]^3$ put $\widehat k_i=2\sin(k_i/2)$ and $\cosh\theta(k)=1+|\widehat k|^2/2$. The 12 diagonal of the four-dimensional projection symbol is
$$
 \frac{\widehat k_1^2+\widehat k_2^2}
 {|\widehat k|^2+2-2\cos k_4}.
$$
The inverse transform in the fourth coordinate of the reciprocal denominator is $e^{-|j|\theta}/(2\sinh\theta)$ for $k\ne0$, by the elementary second-order difference equation with a unit source. Therefore
$$
 R(j)=\int_{[-\pi,\pi]^3}
 \frac{\widehat k_1^2+\widehat k_2^2}{2\sinh\theta(k)}e^{-|j|\theta(k)}
 \frac{d^3 k}{(2\pi)^3},\qquad R(0)=\tfrac12 .
$$
For $j\to\infty$ substitute $w=jk$. The rescaled integrand for $j^4 R(j)$ is dominated by $C|w|e^{-c|w|}$, since $\theta(k)$ is comparable to $|k|$ on the integration cube. Hence
$$
 \lim j^4 R(j)=\int_{\mathbb R^3}
 \frac{w_1^2+w_2^2}{2|w|}e^{-|w|}\frac{d^3w}{(2\pi)^3}
 =\frac{1}{\pi^2}.
$$
The angular average of $w_1^2+w_2^2$ is $2|w|^2/3$, and the radial integral of $s^3e^{-s}$ is 6.

## 3. Transfer of the unbounded observable

The variables $A_\beta$ have exponential moments of order $1/8$ uniformly by [the Wilson estimate](Wilson.md), with the infinite-time limit first. The same is true of $\|Y\|^2/2\le A_\beta$ and the corresponding Gaussian square. For one plaquette
$$
 |A_\beta-\|Y\|^2/2|\le C A_\beta^2/\beta .
$$
Indeed the left side is $\beta/2$ times the squared norm of the normal part of $U-I$. That part is bounded by $C\|U-I\|^2$ locally by the smooth group embedding and globally by compactness away from identity. Cauchy–Schwarz and the fourth moments thus permit replacing $A_\beta$ by $\|Y\|^2/2$ in the covariance at cost $O(1/\beta)$.

For $H=128\log\beta$ truncate each square by $h_H(y)=\min(H,\|y\|^2/2)$. Its Lipschitz constant is at most $\sqrt{2H}$. The two-point product has supremum $H^2$ and Lipschitz constant at most $2H^{3/2}$. Exponential tails and bounded fourth moments make the discarded correlations $O(\beta^{-8})$ by Cauchy–Schwarz and the probability of exceeding $H$. The two plaquettes and a straight transport path fit inside the allowed pattern for $j_\beta/r\to t>0$ at large $\beta$. Applying Proposition 2 to both the product and individual means, after dividing by the larger norm, shows that the covariance error is
$$
 O\left(\beta^{-1}+(\log\beta)^{5/2}/\sqrt n\right).
$$
The constants are uniform in the stated spatial volumes. The Gaussian covariance of the two half-squares is $pR(j)^2/2$ by the Gaussian fourth moment formula. This proves (1).

## 4. From correlations to energy bands

The [positive transfer construction](Bridge.md) gives the finite-volume measure. The fixed-$\beta$ thermodynamic extension follows by compactness of measures on $[0,1]$ and convergence of all local moments along the chosen subsequence. From (1) the normalization is strictly positive eventually. For integers $m\ge0$,
$$
 \int e^{-my}dP_{\beta,r}=\frac{C_\beta((1+m)r)}{C_\beta(r)}
    \longrightarrow (1+m)^{-8}.
$$
These are exactly the moments of $e^{-Y}$ for $Y$ distributed as in (2). Polynomial approximation on $[0,1]$ gives weak convergence there, and the limiting law has no mass at zero in the transformed coordinate. This proves (2). On a compact positive interval multiply by $e^y$ and undo the normalization. Neither endpoint carries limiting mass. This gives (3).

If $m_{\rm lat}$ denotes the infimum of the strictly positive physical-sector lattice energies, (3) implies $r m_{\rm lat}\to0$: for every fixed $v>0$ there is ultimately nonzero weight between $v/(2r)$ and $v/r$. The inference about a band away from zero uses no assumption of a unique vacuum. The premise (1) itself forces $r^8\mu_\beta(\{0\})\to0$ by taking arbitrarily large fixed $t$. An unrestricted added vacuum atom could violate (1). For a diagnostic cancelling any constant term see [the two-difference estimate](Entropy.md). In a thermodynamic moment limit it refers to the spectral support of the reconstructed observable.

## 5. Why this does not decide the Millennium problem

In the example scaling $\beta\asymp\log(1/\alpha)$ the physical distance $\alpha r$ goes to zero. Energies of order $1/r$ in lattice units correspond to **diverging** physical energies. A lattice gap of order $\alpha$ and a much smaller lattice gap both satisfy the upper estimate above. The tilt $e^{-rE}$ is a subsequent analysis of a single transfer spectral measure. It does not establish the convergence of a full field theory. Extending (1) unchanged to all macroscopic separations would itself be a new and unjustified assumption.
