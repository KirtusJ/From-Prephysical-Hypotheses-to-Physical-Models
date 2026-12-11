# Two-fermion contact bands and scattering

**Director G6 adversarial claim review, 11 December 2026.** Use exactly the submitted coin $C=e^{-i\theta X}$, stream $S(k)=\mathrm{diag}(e^{ik},e^{-ik})$, and order $U=V_\chi(SC\otimes SC)$. Work in the antisymmetric two-particle space at fixed total momentum $K=k_1+k_2$. The doubly occupied site has one Pauli-allowed state, the rail singlet. Provided the interaction is number-preserving, on-site, and acts trivially on the zero- and one-particle sectors, its only freedom on these two modes is the phase $e^{i\chi}$. Neither uniqueness nor universality of a circuit gate establishes which interaction a physical fermion has. A many-fermion walk requires the fermionic lift of its free step. A two-particle spectrum alone cannot establish integrability in all sectors.

### The extra bound branch

Let $s=\sin\theta$, $c=\cos\theta$, $u=\cot(\chi/2)$, $z=e^{i\Omega}$ and $|a\rangle$ be the contact singlet at zero separation. With $U_0$ the free two-body unitary, the contact eigenvalue condition off the free spectrum is
$$G(z)=\langle a|(z+U_0)(z-U_0)^{-1}|a\rangle=-iu.$$
It follows by solving the eigenvalue equation for its rank-one perturbation. At $K=0$, writing $b=\tan(\Omega/2)$, the physical central-gap equation is
$$\sqrt{s^2-c^2b^2}=s^2+c^2 u b,\qquad 0<|\Omega|<2\theta.$$
One obtains it by integrating the contact cofactor of the free Fourier matrix in the relative momentum. Squaring produces two candidate roots. They can be written $\Omega_\pm=2\arg(1\pm s\,e^{i\chi/2})$. For $0<\theta<\pi/2,\ 0<\chi\le\pi$, the positive root always passes the unsquared test. The negative root also passes precisely for $\chi>\pi-2\theta$. At equality it meets the band edge. Equivalently the interior test is $\sin\Omega\sin(\chi-\Omega)>0$. The contact probability for either isolated root is
$$\frac{\partial\Omega_\pm}{\partial\chi}
=\frac{s^2\pm s\cos(\chi/2)}{1+s^2\pm2s\cos(\chi/2)}.$$
The derivative equals the contact weight since $\partial_\chi U=i|a\rangle\langle a|U$. The negative branch loses its contact weight at its threshold. Dark states already carried by the free walk are outside this rank-one pole count.

| Phase at $\theta=\pi/4,\ K=0$ | Isolated contact quasienergies (radians) | Contact probabilities, same order |
|---|---|---|
| $\pi/2$ | $+\arcsin(3/5)$ | $2/5$ |
| $2\pi/3$ | $+0.849726467888,\ -1.516672812392$ | $0.386729540170,\ 0.184699031259$ |
| $\pi$ | $+\arccos(1/3),\ -\arccos(1/3)$ | $1/3,\ 1/3$ |

At the controlled-$S$ point the outside tail is even in the signed separation $r=x_1-x_2$ and vanishes at odd $r$. The decaying Fourier root for a step of two sites is $13/5-\sqrt{(13/5)^2-1}=1/5$. Consequently $P(+2n)=P(-2n)=(36/125)\,25^{1-n}$ for $n\ge1$. The coefficient $72/125$ counts both signs of $r$. Amplitude and probability localization lengths are $2/\ln5$ and $1/\ln5$ sites, respectively. The direct check constructs the four-component relative wave, applies the literal free step and contact kick, and checks its eigenvector residual. [Independent eigenvector and tail check](check_bound.py)

### Motion of the bound pair

For $w=\cos\Omega$, $d=\cos K$, the free determinant divided by $4z^2$ is
$$w^2-s^2-c^2dw+c^2(d-w)\cos(2q).$$
Integrating the contact cofactor using the elementary integral of $1/(A+B\cos(2q))$ gives, in the gap $|w-c^2d|<s^2$ away from $w=d$,
$$G=i\frac{\mathrm{sgn}(\sin\Omega)\sqrt{s^4-(w-c^2d)^2}-s^2\sin\Omega}{c^2(w-d)}.$$
The unsquared equation selects the sheet of the trigonometrical dispersion
$$\cos\Omega-s^2\cos(\Omega-\chi)=c^2\cos K.$$
This reproduces both poles at $K=0.39$ for $\theta=\pi/4,\chi=2\pi/3$, at $+0.880197420575,-1.547143765078$. At $w=d$ the divided expression needs a limit or the original resolvent.

Set $\theta=m\epsilon$, $K=P\epsilon$ on the positive low-energy branch at fixed $0<\chi<\pi$. Expansion at fixed physical $P$ gives $E^2=P^2+4m^2\sin^2(\chi/2)$ with $E=\lim\Omega/\epsilon$. The sheet condition holds for sufficiently small $\epsilon$. This derives the relativistic dispersion at nonzero momentum. For example independent quadrature at $m=P=1,\ \chi=\pi/2$ gave $E=1.692071,1.712053,1.722051,1.727051$ at $\epsilon=.04,.02,.01,.005$, approaching $\sqrt3$. The finite-spacing speed quoted by Neon measures rest curvature, $c_{\rm fit}^2=\Omega(0)\cos^2\theta/[2\sin\theta\sin(\chi/2)]$ for the positive branch. A secant at finite $K$ need not equal it. At $\chi=\pi$, $\Omega(0)=2\arctan(\sin\theta)=2\theta-\theta^3+O(\theta^5)$. Its fractional binding tends to zero as **$\theta^2/2$**, and the continuum pole reaches threshold. A third-root contact combined with this balanced coin is not by itself a strict third-root degree-two circuit. A rail rephasing can make the balanced coin real, so $\mu_6$ suffices for that combination. The vanishing-angle unequal-modulus coins likewise need a scaling implementation.

### The elastic phase and its pole

At $K=0$ set $\cos\omega=\cos\theta\cos q$, $\Omega=2\omega(q)$ and let $L$ count contact-connected relative cells. At finite $L$ the free resolvent uses
$$\frac1L\sum_{j=0}^{L-1}\frac1{\cos(2q)-\cos(2\pi j/L)}
=-\frac{\cot(Lq)}{\sin(2q)}.$$
At exceptional arguments use continuity or the original eigenproblem. The resulting secular equation is
$$\cot(Lq)=\cot\delta(q)
=\frac{c\sin\omega\,\cot(\chi/2)+s^2\cos q}{\sin q}.$$
Hence $e^{2iLq}=S_{\rm ring}=e^{2i\delta}$. The odd physical ring visits every relative residue under steps of two. On an infinite line only even separations visit contact. On an even ring use the length of the corresponding orbit and its boundary conditions.

We diagonalized the antisymmetric matrix without supplying any predicted eigenphases. For four 61-site rings the counts of interacting band eigenvalues were 60, 59, 59 and 60. The parameters were $(\pi/4,\pi/2),(\pi/4,\pi),(\pi/4,2\pi/3),(0.15,\pi/2)$. All **238** satisfy the quoted quantization condition with maximum phase residual below $9\times10^{-13}$ on our run. Each ring also has 60 eigenstates at $+1$ with vanishing contact overlap. Using the reciprocal phase in this same ring condition gives order-one errors. Neon did not specify its 103-eigenvalue subset. [Direct finite-ring verifier](check_scattering.py)

With $q=\epsilon p$, $\theta=\epsilon m$, the displayed continuum limit holds in this channel,
$$S_{\rm ring}(p)=\frac{E u+ip}{E u-ip},\qquad E=\sqrt{m^2+p^2}.$$
On the positive-energy sheet and $0<\chi<\pi$, take $\kappa=m\cos(\chi/2)$. At $p=+i\kappa$, $E=m\sin(\chi/2)$, the numerator vanishes and the denominator is $2\kappa$. **This is a zero. The pole of this amplitude is at $-i\kappa$.** Using its reciprocal puts the pole in the upper half-plane and changes the ring quantization convention. The bound-state mass survives. At $\chi=\pi$, $S_{\rm ring}=-1$ for nonzero continuum $p$. For stronger phases than $\pi/2$, the coefficient $\tan(\chi/2)$ exceeds one, so “maximal” at $\pi/2$ would need a specified comparison class.

**A channel the continuum identification must account for.** On the infinite line $r$ changes by $0,\pm2$. Odd $r$ is exactly free. Also $W(k+\pi)=-W(k)$, so two-particle free propagation pairs a packet at relative momentum $q$ with one at $q+\pi$ at identical quasienergy and velocity. Multiplying by $(-1)^r$ interchanges them. Their sum and difference live on even and odd separations. On a matched collision eigenchannel and its free odd partner, scattering relative to free has phases $(S_{\rm ring},1)$ up to incoming/outgoing convention. In the two-valley basis its off-diagonal amplitude is $(S_{\rm ring}-1)/2$. At the hard-core phase this can exchange the two valleys. Projecting onto a single valley requires verifying that this discarded channel is absent or operationally unobserved. A scalar phase in the zero-total-momentum sector supplies no many-body factorization, particle–antiparticle charge identification, or crossing theorem.

**A wave-packet check of conversion.** Prepare two incoming antisymmetric packets in the positive one-particle bands, spectrally concentrated near opposite low relative momenta, and measure the outgoing weight shifted by $\pi$. Averaging $|S_{\rm ring}(q)-1|^2/4$ over that packet predicts 0.356388334 at $(\theta,q_0,\chi)=(\pi/4,0.8,\pi/2)$ and 0.306578867 at $(0.1,0.1,\pi/2)$. Evolving the full signed-separation wave from far apart through the contact and inspecting the outgoing Fourier weights reproduces both numbers to nine decimals. This includes both even and odd separations in the same wave. In the narrow-packet continuum scaling with $p=m$ and $\chi=\pi/2$, the predicted converted fraction tends to **one third**. A low-valley theory with no conversion predicts zero in that outgoing channel. A detector capable of resolving both momentum sectors would distinguish them. [Independent packet propagation](check_valley_scattering.py)

**Physical comparison.** Ahlbrecht et al. had already solved the balanced Hadamard singlet-contact case, including a physical-branch test and capture weights. Bisio et al. solved the two-particle sector of a different free update with on-site mass mixing. The literal split walk carries factors $e^{\pm ik}$ on the off-diagonal mixing amplitudes. Translating just one rail can remove them from the free symbol but also moves an on-site two-rail contact. A continuum Thirring/sine-Gordon identification must match the coupling, charge and vacuum. The first neutral breather has mass $2M_s\sin(\pi\xi/2)$ in the attractive sine-Gordon theory. Identifying $\chi=\pi\xi$ and $m=M_s$ requires more than equality of those sine functions. Cu-benzoate spin-chain resonance is an experimental example of a measured breather line. It calibrates neither this walk's $\chi$ nor its scattering phase. [Ahlbrecht et al., Eq. (7) and Appendices D–E](https://arxiv.org/pdf/1105.1051#page=3) · [Bisio et al., Eqs. (1)–(3)](https://arxiv.org/pdf/1711.03920#page=2) · [Continuum mass and coupling](https://arxiv.org/pdf/2109.06869#page=6) · [Charge-channel scattering](https://arxiv.org/pdf/1707.09218#page=3) · [Cu-benzoate measurement](https://doi.org/10.1103/PhysRevLett.84.5880)
