# Exact sharp-wall dispersion of Neon's two-dimensional walk

On an infinite transverse lattice with the positive mass on the right, write \(\tau=\arg\lambda\) for the phase actually used in the replay. The isolated interface branch and its allowed interval are

\[
\tau_{\rm wall}(k)=\arcsin\!\left(\frac{\sqrt3}{4}\sin k\right),\qquad
|k|<k_c=2\arccos\sqrt{\frac{17-\sqrt{129}}{10}}=1.442003903165 .
\]

The antiwall has the opposite phase. At either endpoint the positive-mass decay rate vanishes and the state joins its bulk band. The alternative solutions with \(\cos\tau<0\) give no interface eigenstates in a common bulk gap. These results apply to the submitted equal angles \(\phi_x=\phi_s=-\pi/3,\ \theta=\pm\pi/6\) and the stated order of shifts. Using \(\lambda=e^{-iE}\) gives \(E=-\tau\). In particular the wall-0 velocity is \(+\sqrt3/4\) in the replay phase and \(-\sqrt3/4\) in this \(E\) convention.

## Local matching

Use the rephased \(y\)-rails \((|+y\rangle,-i|-y\rangle)\), in which \(R(d)=\exp(-id\sigma_z)\) is the real rotation with first row \((\cos d,-\sin d)\) and the physical \(\sigma_x\) is \(-X\). Write \(K=\cos(k/2)I+i\sin(k/2)X\). The brane step is \(K R(\phi)K R(-\phi)\). The two scatterers within a transverse slice are \(B=R(\phi)\) and \(M_\theta=e^{-i\tau} A R(\theta)\), with \(A=R(-\phi)K R(\phi)K R(-\phi)\). A \(2\times2\) scatterer \(M\) gives the cut transfer
\[
F(M)=\frac{1}{M_{22}}\begin{pmatrix}\det M&M_{12}\\-M_{21}&1\end{pmatrix},
\qquad T_\theta=F(M_\theta)F(B).
\]
Its flux form \(J=\mathrm{diag}(1,-1)\) is preserved by \(F(M)\) for unitary \(M\) with \(M_{22}\ne0\). In a gap an eigenvector with multiplier modulus different from one is \(J\)-null, so its component ratio has unit modulus. Matching requires the *same* line to decay on the right and grow towards the right on the left. Opposite points of the unit circle do not match. Neon's root function takes an imaginary part and does not explicitly reject opposite points. The following equality checks the full line and both decay conditions. Transfer methods for split-step walks also appear in [Rakovszky and Asbóth (2015)](https://arxiv.org/abs/1505.04513).

Put \(x=\cos^2(k/2)\). The first row of \(A\in SU(2)\) is \((a,b)\) with \(a=1-x/2\) real, \(b=-\sqrt3 x/2+i\sin(k)/2\). Let \((a_\theta,b_\theta)\) be the first row of \(A R(\theta)\). Thus \(b_\theta=b\cos\theta-a\sin\theta\). After removing the scalar denominator \(a_\theta^*\), the transfer has the form
\[
\widetilde T_\theta=
\begin{pmatrix}e^{-i\tau}&b_\theta\\b_\theta^*&e^{i\tau}\end{pmatrix} F(B).
\]
The difference of the two scaled transfers is \(-2a\sin(\pi/6)X F(B)\). Its eigenlines are exactly \(e_\sigma=(1,\sigma)^T\), \(\sigma=\pm1\), since \(a>0\) and \(F(B)\) has strictly positive eigenvalues \(t^{-\sigma}\), \(t=\tan(\pi/12)\). Every common eigenline of the two transfers must therefore be one of these. Substitution gives \(\sin\tau=\sigma\sqrt3\sin(k)/4\). The matching ratio is exactly \(\sigma\) in these rails, or \(-i\sigma\) in the submitted rails.

Write \(c=\cos\tau,\ p_+=-(1+x)/2,\ p_-=1/2-x\). Direct evaluation on \(e_\sigma\) yields
\[
|\lambda_{\theta,\sigma}|^2=t^{-2\sigma}\frac{c+\sigma p_\theta}{c-\sigma p_\theta}.
\]
Here \(\lambda_{\theta,\sigma}\) denotes a *spatial* multiplier. For \(c>0\), right decay of the wall-0 \(\sigma=+\) line requires \(p_+<c\sin\phi\), giving \(5x^2-17x+8<0\). The negative-mass side always has \(p_->c\sin\phi\), as \(p_-\ge-1/2\) and \(c\ge\sqrt{13}/4\). Reversing the wall selects \(\sigma=-\). If \(c<0\), both layers give the same stability sign since both \(p_\theta<c\sin\phi\). No common-gap solution was discarded by requiring a common eigenline. Pure bulk flat-band states at singular parameters are outside this classification.

## Origin and finite slab

At \(k=0\), \(R(-\phi)U_xR(+\pi/6)=R(\pi/2)\) has zero diagonal. It is a hard mirror and \(F(M_+)\) does not exist. In its direct scattering equations, the boundary condition on the incoming cut \(Y\) is \(\widetilde T_+Y=0\) for a solution entering from the regular left side in a common gap. The mirror disconnects the right-hand cells. A nonzero incoming line is therefore an eigenline of \(\widetilde T_+\) with eigenvalue zero as well as an eigenline of the regular transfer; the same difference argument applies. At zero phase the regular layer angle is \(\alpha_-=-\pi/6-\phi=\pi/6\). The per-site decay factor into negative mass is \(r=t\tan(\pi/4+\alpha_-/2)=2\sqrt3-3=0.4641016151\). At \(\pi\) the left and right matching conditions are incompatible. On a finite periodic slab repeated identical mirrors instead force both zero-phase channels to vanish by propagation around the regular segment.

Explicitly take the last regular cut \(x_{-1}=1\), set \(x_s=r^{-s-1}\) for \(s\le-1\), and \(x_s=0\) for \(s\ge0\). The wall-0 site vector in the original time frame, expressed in the rephased rails, is proportional to \(R(\theta_s)(t^{-1}x_{s-1},\,x_s)^T\). For the antiwall at its first negative site, take \(x_s=r^{s+1}\) for \(s\ge-1\), zero before, and replace the rail pair by \((t x_{s-1},-x_s)\). The slope follows immediately by differentiating the dispersion. Independently the checker applies the literal walk to both origin vectors and projects the brane derivative; the norm residuals are below \(4\times10^{-16}\).

The independent rail-slab calculation gives finite origin splittings \(0.003920688306\) at \(L_s=12\), \(0.000181867325\) at 20, and \(8.431119963\times10^{-8}\) at 40. The isolated-wall formula and direct 40-site spectra agree to \(1.6\times10^{-13}\) at \(k=0.05\), but at \(k=1.4\) the right decay rate has fallen to \(0.0425317\) and the nearest finite-slab phase differs by \(0.000666\). A six-point numerical match far from the merger cannot establish finite and infinite boundary spectra agree throughout the branch. [Independent executable](transfer.py)
