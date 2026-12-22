# A bounded gauge-invariant probe with a moving band of positive lattice energies

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Proposed result

Under the assumptions of [Proposition 4](Entropy.md), take the time limit first. Write
$$
 n=2^{\lfloor(\log_2\beta)/6\rfloor},\qquad
 \eta=\sqrt{\log\beta/n},\qquad
 s=\lfloor a \eta^{-1/2}\rfloor .
$$
Here $a>0$ is a sufficiently small **constant**, and spatial sides are dyadic and at least $2n$. Let $K$ be the positive gauge-invariant transfer contraction in [the bridge construction](Bridge.md) and $E=-\log K$ the lattice-energy variable. A zero transfer eigenvalue can be recorded at infinite energy.

**Proposed Proposition 5.** For some constants $0<u<v$ and $b>0$ independent of the cutoff and volume, a real, centered, gauge-invariant function $g$ of one spatial slice with $|g|\le1$ obeys
$$
 \langle g,{\bf1}_{[u/s,v/s]}(E)g\rangle\ge b . \tag{1}
$$
The function changes with the cutoff. It is obtained by conditioning an explicit slab observable. The positive-support lattice gap is consequently at most
$$
 C/s=O\big(\beta^{-1/24}(\log\beta)^{1/4}\big).
$$
At fixed $\beta$ the band statement also passes to a subsequential moment limit of the reflected observable. This is a stronger visibility statement than inferring a tiny nonzero spectral tail from the two-point function of a single square. It addresses another class of observables.

## 2. Definition and comparison

For each of the $s^3$ spatial bases in $\{0,\ldots,s-1\}^3$ and each time in $\{-s+1,\ldots,0\}$ take the spatial 12-plaquette based there. Include its edges even when a vertex lies on the upper face of the larger bounding box. Transport each plaquette to $(0,0,0,0)$ by a fixed coordinate path contained in the slab and of length at most $4s$. Denote the resulting product at the root by $U_P^o$. Set
$$
 Z_-=s^{-2}\sum_P\sqrt\beta\,\operatorname{pr}(U_P^o-I),
 \qquad F_-=\exp(-\|Z_-\|^2).
$$
Under a gauge transformation the arguments at the common root conjugate together, so $F_-$ is gauge invariant. Let $F_+(j)$ be its time reflection to times $j,\ldots,j+s-1$, with its own root at time $j$. Spatial plaquette orientations are unchanged. Define $D_\beta(j)=\operatorname{Cov}(F_-,F_+(j))$. Define $D_0(j)$ by substituting the Gaussian curls $G_P$ for the transported Lie algebra elements. Only $j=s,2s$ are required.

We claim
$$
 |D_\beta(j)-D_0(j)|\le C s^2\eta. \tag{2}
$$
Use the good-chart coupling (5) in [the mean action proof](Entropy.md). Choose one uniform translation of the full configuration of two slabs inside a tile. There are at least $c n^4$ choices since $4s+2=o(n)$. Every fixed relative plaquette then has mean squared error at most $C\eta^2$, where the expectation includes the translation. Orthogonal projection can only reduce that error.

Transport in the coordinate tree gauge needs a separate estimate. Each link has conditional fourth norm of its distance to identity at most $C n/\sqrt\beta$ by (2) in that proof. Here and below the conditioning is only on the tile being in its chart, whose probability tends to one. By telescoping the path, its product $W$ has $\|W-I\|_{L^4}\le C s n/\sqrt\beta$. The fourth norm of the rescaled plaquette is bounded. Hence conjugation changes a projected term by at most $C s n/\sqrt\beta$ in $L^2$, using Hölder and equivariance of the projection. This is $O(\eta)$ since $s\le n$ and $n^3\le\sqrt\beta$. There are $s^4$ terms with coefficient $s^{-2}$. The triangle inequality costs $C s^2\eta$, with no independence assumption. The map $z\mapsto\exp(-\|z\|^2)$ is bounded by one and 1-Lipschitz. Products and separate means obey the same error order. Removing the conditioning costs $O(h)$, and translation invariance applies to the **original** gauge-invariant functions. This proves (2).

## 3. The Gaussian signal stays separated

Denote the one-color variance of each Gaussian $Z$ by $V_s$ and their covariance by $c_s(j)$. Since the averaging vector has norm one and the curl covariance is an orthogonal projection, $0\le V_s\le1$. Using the Fourier identity of [§2](Transfer.md), set $D_s(x)=\sum_{a=0}^{s-1}e^{iax}$ and $L_s(\theta)=\sum_{a=0}^{s-1}e^{-a\theta}$. Then
$$
 c_s(j)=s^{-4}\int_{[-\pi,\pi]^3}
 \prod_{i=1}^3 |D_s(k_i)|^2
 L_s(\theta)^2
 \frac{\widehat k_1^2+\widehat k_2^2}{2\sinh\theta}
 e^{-j\theta}\frac{d^3k}{(2\pi)^3}.
$$
The two time sums give a square because the two lags add. This representation has no cancellation. On $1/s\le k_i\le2/s$ each $|D_s(k_i)|$ is at least a positive constant times $s$ by the sine quotient. There $\theta$ is between two positive multiples of $1/s$, $L_s(\theta)\ge c s$, the fraction is bounded below by $c/s$, and $e^{-s\theta}(1-e^{-s\theta})$ is bounded below by a positive constant. The integration volume is $s^{-3}$. Multiplication gives $s^{-4}s^6 s^2 s^{-1}s^{-3}=1$, so
$$
 c_s(s)-c_s(2s)\ge c_*>0,\qquad c_s(2s)\ge0 .
$$
The Gaussian integral for $p$ independent colors gives
$$
 D_0(j)=\big((1+2V_s)^2-4c_s(j)^2\big)^{-p/2}-(1+2V_s)^{-p}.
$$
Its derivative with respect to $c_s(j)^2$ is at least $2p\,9^{-p/2-1}$ for $0\le c_s(j)\le V_s\le1$. Hence $D_0(s)-D_0(2s)\ge d_*>0$. Choose $a$ in §1 sufficiently small that the sum of both errors in (2) is below $d_*/2$. The signal
$$
 D_\beta(s)-D_\beta(2s)\ge\delta>0 \tag{3}
$$
then survives. We may take $\delta<1/4$. All constants can be very small. No practical numerical onset is inferred.

## 4. Passage to a one-slice vector

In the infinite-time stationary measure let $g(X_0)=\mathbb E[F_-\mid X_0]-\mathbb E F_-$. Here $X_0$ denotes all spatial links at time zero. Gauge invariance gives a gauge-invariant version, and $|g|\le1$. There is no smoothing across the intervening gap. Given the spatial slices, temporal links on distinct steps are independent, with densities from their own temporal plaquettes. Integrating them gives the stationary nearest-neighbor spatial chain with the gauge-averaged transfer kernel. Time reflection sends a forward temporal link to a reversed one, preserves Haar measure and the real action, and takes the conditional function on the second slab to the same $g$ on its initial slice. The Markov property and invariance consequently give
$$
 D_\beta(j)=\langle g,K^j g\rangle .
$$
This step would generally fail if both measured slabs overlapped in time. The measure $\nu_g$ of $g$ has mass at most one. Equation (3) is
$$
 \int e^{-sE}(1-e^{-sE})\,d\nu_g(E)\ge\delta .
$$
For $sE<u=\delta/4$ the integrand is at most $u$. For $sE>v=\log(4/\delta)$ it is at most $e^{-v}$. Thus the contribution from outside $[u,v]$ is at most $\delta/4$ and (1) follows, for example with $b=\delta/2$. A zero-energy atom contributes nothing. For a spatial limit at fixed cutoff the measures on $x=e^{-E}\in[0,1]$ have subsequential weak limits. The difference is a continuous polynomial in $x$ and the mass bound survives. This yields the same band conclusion without assuming a globally unique infinite-volume vacuum.

## 5. Physical test

Take a candidate asymptotically free scaling with $\beta$ of order $\log(1/\alpha)$ in step size $\alpha$. The support size $s\alpha$ tends to zero. Every energy in (1) divided by $\alpha$ tends to infinity. Even a state with substantial norm in the band need have no low-energy limit. A physical gap is a lower bound in a different regime. Extrapolating (2) to $s$ of order $1/\alpha$ would make its error bound uninformative. The calculation constructs a lattice test and identifies that failure quantitatively.

## 6. An additional check on the Gaussian calculation

In fact $V_s=1/2$ exactly. The multiplier of the normalized box average in four dimensions has squared norm integrating to one, invariant under all permutations of the axes. Averaging the numerator of the 12 projection symbol over these permutations gives half its denominator. For fixed $k\ge1$ the limit of $c_s(ks)$ is
$$
 \int_{\mathbb R^3}\prod_i\left(\frac{\sin(w_i/2)}{w_i/2}\right)^2
 \left(\frac{1-e^{-|w|}}{|w|}\right)^2
 \frac{w_1^2+w_2^2}{2|w|}e^{-k|w|}
 \frac{d^3w}{(2\pi)^3}.
$$
To justify the limit substitute $w=s k_{\rm spatial}$ into §3. Both normalized sums are at most one, while the scaled fraction times the damping is bounded by $C |w|e^{-c|w|}$. This proves convergence and strict separation without a cut at finite momentum. The [numerical comparison](checks/lattice.json) at $s=1024$ gives a difference of about $6.57\times10^{-6}$ for three Gaussian colors. That is small enough to matter for any proposed finite-cutoff test. No finite Wilson sample or minimum working $\beta$ has been inferred from these numbers.
