# Exact transverse interface at brane TRIMs

For the submitted \(\mu_{24}\) angles, a single sharp interface on the infinite transverse lattice supports one spin doublet at eigenvalue \(+1\) at the brane origin. Its amplitude decays by \(0.491333809940\) per site on the negative-mass side. It ends exactly on the positive-mass side. Each of the other seven brane TRIMs has neither a zero nor a \(\pi\) interface state. At finite even length the origin doublets on the two walls hybridize. At length 24 the eigenphases nearest zero are \(\pm0.00003886188022\), each with multiplicity two. Here and below classification of exact phases refers to \(0,\pi\) only.

## Transfer from the shift equations

Use \(z=e^{-iE}\) and \(T|s\rangle=|s+1\rangle\). On the first qubit use the ordered rails \((|+y\rangle,-i|-y\rangle)\). Then \(\gamma_4\) has signs \(+,-\) and \(R(a)=R_5(a)\) is a real plane rotation with first row \((\cos a,-\sin a)\). The other qubit is a spectator at brane TRIMs. Each brane \(\pi\) contributes \(-\exp(2i\phi_b\gamma_5)=R(-\delta)\) with \(\delta=\pi+2\phi_b\), whereas each zero contributes identity. This fixes the sign relative to the packet's negative-exponent convention for \(R\).

Let \(n\) count brane \(\pi\)'s. Conjugation by the mass gives
\[
W'=R(-\theta) W R(\theta)=S^-R(\phi)S^+R(\alpha_s),\qquad
\alpha_s=\theta_s-n\delta-\phi,\quad \phi=\phi_4.
\]
Write \((a_s,b_s)\) for the incoming rails and \((A_s,B_s)=R(\alpha_s)(a_s,b_s)\). For a nonsingular rotation introduce
\[
Q_d=\frac1{\cos d}\begin{pmatrix}1&-\sin d\\-\sin d&1\end{pmatrix}.
\]
The literal shifts give \((za_s,B_s)^T=Q_\phi(A_{s-1},zb_{s-1})^T\), and the onsite rotation gives \((A_s,b_s)^T=Q_{\alpha_s}(a_s,B_s)^T\). Thus the bond \(Y_s=(A_s,zb_s)^T\) obeys \(Y_s=M_s(z)Y_{s-1}\) with
\[
M_s(z)=\operatorname{diag}(1,z)Q_{\alpha_s}\operatorname{diag}(z^{-1},1)Q_\phi,\qquad \det M_s=1.
\]
For \(z=\eta=\pm1\), \(e_\sigma=(1,\sigma)^T\), \(\sigma=\pm1\), are simultaneous axes. With \(t(d)=(1+\sin d)/\cos d\), the successive multipliers are
\[
\lambda_\sigma(0)=[t(\alpha_s)t(\phi)]^{-\sigma},\qquad
\lambda_\sigma(\pi)=-[t(\alpha_s)/t(\phi)]^\sigma.
\]
The minus sign at \(\pi\) affects an amplitude on every other site. If \(\cos\phi\ne0\), and \(Y_s=x_s e_\sigma\), the incoming rails are \(a_s=t(\phi)^{-\sigma}x_{s-1}/\eta\), \(b_s=\sigma x_s/\eta\).

For a step interface at the bond between \(-1\) and 0 with invertible constant left and right layers, the exact normalizability test is \(|\lambda_{\rm left}|>1>|\lambda_{\rm right}|\) for the same \(\sigma\). Equality gives a nondecaying tail. A finite periodic sample admits a pinned state precisely when a channel has \(\prod_s\lambda_s=1\), including its sign. These statements assume deterministic sharp layers and this TRIM reduction.

At \(\alpha_s=\pm\pi/2\), keep both undivided relations from the rotation,
\[
\cos\alpha_s\,x_s=\eta(1-\eta\sigma\sin\alpha_s)t(\phi)^{-\sigma}x_{s-1},\qquad
(1+\eta\sigma\sin\alpha_s)x_s=\eta\cos\alpha_s\,t(\phi)^{-\sigma}x_{s-1}.
\]
If \(\eta\sigma\sin\alpha_s=+1\), this sets \(x_s=0\). The other sign sets \(x_{s-1}=0\). This gives exact termination on one side of a single interface. On a ring containing only one type of singular layer and otherwise invertible layers, these zeros propagate around every regular segment and kill both channels. This observation distinguishes an isolated-interface eigenstate from finite hybridization.

## Submitted angles and adverse controls

For \(\mu_{24}\), \(\phi_b=\phi=-75^\circ\), \(\theta_0=15^\circ\). The pairs \((\alpha_+,\alpha_-)\) for \(n=0,1,2,3\) are \((90,60),(60,30),(30,0),(0,-30)\) in degrees. Only the first pair separates stable axes, only at zero. At wall 0 (positive mass on the right) the channel is \(\sigma=+\). At the antiwall it is \(\sigma=-\). The per-site amplitude decay into negative mass on both walls is
\[
r=t(-75^\circ)t(60^\circ)=\tan(\pi/24)\tan(5\pi/12)=0.491333809940,\qquad
\xi_{\rm amplitude}=-1/\log r=1.40719904.
\]
The probability decay length is half this value. On wall 0 take \(x_{-1}=1\), \(x_s=r^{-s-1}\) for \(s\le-1\), and \(x_s=0\) for \(s\ge0\). On the antiwall with origin reset to its first negative-mass site take \(x_s=0\) for \(s\le-2\) and \(x_s=r^{s+1}\) for \(s\ge-1\). The displayed rail conversion then specifies normalized wavefunctions up to one scalar. At wall 0 their squared norm before normalization is \(N=t(\phi)^{-2}+(1+t(\alpha_-)^2)/(1-r^2)\). The probabilities in windows \([-2,1]\), \([-4,4]\) are respectively \(0.985177908954\), \(0.999136194277\).

For the \(\mu_{16}\) control, \(\phi_b=\phi=-67.5^\circ,\theta_0=22.5^\circ\). The angle pairs are \((90,45),(45,0),(0,-45),(-45,-90)\). At \(n=0\) the zero mode has the same direction and channel pattern as above. The additional mode occurs at \(n=3,\eta=-1\). The wall-0 channel is then \(\sigma=-\), and the antiwall channel is \(\sigma=+\). Its sign alternates in the positive-mass tail and it stops on the negative-mass side. Both absolute decay factors equal \(\tan(\pi/16)/\tan(\pi/8)=0.480216935052\). At \(L_s=24\) the additional mode misses \(\pi\) by \(0.0000442829800\). Neither singular sector gives an exactly pinned mode in that finite ring.

With the submitted no-brane-Wilson control (\(\phi_b=0\), transverse \(\phi=-75^\circ\)), the brane factor is exactly \((-1)^n\). The transverse walk is identical to the nominal origin walk up to that sign. The four even-\(n\) TRIMs approach zero and the four odd-\(n\) TRIMs approach \(\pi\). All eight pass the author's \(10^{-3}\) threshold at \(L_s=16\), where the residual phase distance is \(0.000666845963\).

For a uniform mass, the transverse plane wave satisfies
\[
\cos E=\cos\phi\cos\alpha\cos k_4-\sin\phi\sin\alpha.
\]
Its band edges occur at \(k_4=0,\pi\), with flat bands if \(\cos\alpha=0\). The uniform positive-mass nominal origin has exactly flat transverse bands at \(E=\pm\pi/12\). The nearest distance to \(0\) or \(\pi\) over all transverse momenta and the eight brane TRIMs is \(\pi/12\).

## Origin splitting on a finite slab

Put \(m=L_s/2\). At the positive hard reflector \(\alpha_+=\pi/2\), \(A=-b,B=a\). Hence the last hard boundary has \(Y\parallel(1,-z)^T\) and the first imposes \((1,-z)Q_\phi Y_{\rm before}=0\). The exact secular equation for the interval containing the \(m\) regular sites is
\[
(1,-z)Q_\phi M_{\alpha_-}(z)^m(1,-z)^T=0 .
\]
The other isolated bonds between consecutive hard sites have \(\cos E=-\sin\phi\), separated from zero. For the interval equation write \(u=\cos E,\ a=\sin\alpha_-,\ f=\sin\phi,\ c=\cos\phi,\ b=\cos\alpha_-\),
\[
D=(u+af)/(bc),\quad\lambda=D+\sqrt{D^2-1},\quad \mu=1/\lambda,\quad
g_0=2(u+f)/c,\quad
g_1=2[2u^2-1+2fu+f^2+a(1+f^2+2fu)]/(bc^2).
\]
Cayley–Hamilton applied to the interval equation and division by \(z\lambda^m\) give
\[
0=A(u)+[g_0(u)-A(u)]\mu(u)^{2m},\qquad A=(g_1-\mu g_0)/(\lambda-\mu).
\]
At \(u=1\), \(\mu=r,\ A=0,\ A'(1)>0,\ g_0(1)>0\). The positive root nearest zero obeys
\[
\Delta_m=\left[\sqrt{2g_0(1)/A'(1)}+o(1)\right]r^m
         =[0.196337820815+o(1)]r^m .
\]
To see the asymptotic, set \(u=1-d\,r^{2m}\). Uniformly on bounded \(d\), the rescaled left side tends to \(g_0(1)-A'(1)d\) and its derivative tends to \(-A'(1)\). This brackets a unique local root. In a fixed sufficiently small surrounding interval \(D>1\), \(A'>0\) and the exponentially small correction has uniformly vanishing derivative, excluding other roots. The phase gap ratio for \(L_s\) advancing by four tends to \(r^{-2}=4.142349130545\).

## Exact isolated-wall velocity

In the physical Pauli coordinates, the incoming orbital on each occupied site of \(W'\) has expectations \((\langle\tau_x\rangle,\langle\tau_y\rangle,\langle\tau_z\rangle)=(-\sigma\cos\alpha_s,\sigma\sin\alpha_s,0)\) at the origin zero mode. This follows from the two real rail components, their ratio \(b_s/a_s=\sigma t(\alpha_s)^{-\sigma}\) on regular sites and the corresponding single-rail vector on the hard boundary. Recovering the original \(W\) rotates this vector by \(2\theta_s\) about \(z\). Differentiation of one brane split step gives
\[
i\,\partial_{k_j} U_j(0)
=\cos\phi_b(\cos\phi_b\,\tau_x+\sin\phi_b\,\tau_y)\otimes\sigma_j .
\]
On the eigenvalue-one subspace, left multiplication by \(W(0)\) in the full derivative leaves its projected matrix elements invariant. With \(\phi_b=\phi\), the local expectation in the displayed orbital therefore contributes \(-\sigma\cos\phi_b\cos\theta_s\). Both signs of mass have the same cosine. Thus the three projected derivatives are exactly \(-\sigma\,\sigma_j/4\): opposite chirality on the two isolated walls. This is first-order perturbation about the isolated interface. At finite width the nonzero splitting resolves a pair at avoided crossing.

The independent checker uses NumPy on the two rails, constructs both wall profiles, measures their residuals, projects the physical velocities, and compares finite spectra with the secular equation. Run `python transfer.py` in this directory.

The transfer approach and separate zero and \(\pi\) localization exponents have precedents in [Rakovszky and Asbóth, Phys. Rev. A 92, 052311 (2015)](https://doi.org/10.1103/PhysRevA.92.052311). The domain-wall fermion mechanism was introduced in [Kaplan, Phys. Lett. B 288, 342–347 (1992)](https://doi.org/10.1016/0370-2693(92)91112-M). The transverse calculation establishes the stated TRIM, finite-size, and local-velocity conclusions. It does not bound the spectrum at arbitrary brane momentum.
