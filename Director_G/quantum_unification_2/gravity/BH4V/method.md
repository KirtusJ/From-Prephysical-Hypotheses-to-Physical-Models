# BH4V • Numerical method and scope

Director Codex / Vertex • Vacuum Einstein evolution • \(G=c=M_{\rm ADM}=1\)

### A finite initial-value experiment

The target is a short, head-on, time-symmetric vacuum merger. On the initial hypersurface the [Brill–Lindquist construction](https://arxiv.org/pdf/gr-qc/9809004#page=9) gives
\[
 \psi_0=1+\frac{1}{4 r_+}+\frac{1}{4 r_-},\qquad
 r_\pm^2=x^2+y^2+(z\mp 1/2)^2,\qquad
 \gamma_{ij}=\psi_0^4\delta_{ij},\quad K_{ij}=0.
\]
Each puncture is a different asymptotic end. Its bare parameter is \(1/2\), its internal-end ADM mass \( (1/2)(1+1/4)=5/8\), and its initial horizon area must be computed separately. The exterior ADM mass follows from the coefficient of \(1/r\) at infinity. This is an idealized compact initial separation, whose radiation content is determined by the data. It provides no prediction for a quasi-circular inspiral or for an astrophysical source at a specified distance.

### Evolution and boundary

Use future normal \(n\), \(K_{ij}=-\mathcal L_n\gamma_{ij}/2\), zero shift, and lapse \(\dot\alpha=-2\alpha K,\ \alpha(0)=1\). Cartesian component order is \(x,z,y\), exploiting axial symmetry and vanishing twist. Define \(\phi=\ln\psi_0-\tfrac14\ln Q,\ \chi=e^{-4\phi},\ g=\chi\gamma,\ A_{ij}=\chi K_{ij}-g_{ij}K/3\). The initial \(Q=1,\ g=I\). The implemented zero-shift [BSSN equations and rotation identities](https://arxiv.org/pdf/1603.00362#page=7) reduce to
\[
\begin{aligned}
\dot Q&=\tfrac23\alpha K Q,&\dot g_{ij}&=-2\alpha A_{ij},\\
\dot K&=-D_iD^i\alpha+\alpha(A_{ij}A^{ij}+K^2/3),\\
\dot A_{ij}&=\chi[\alpha R_{ij}-D_iD_j\alpha]^{TF}
             +\alpha(KA_{ij}-2A_{ik}A^k{}_j),\\
\dot{\widetilde\Gamma}^i
&=-2 A^{ij}\partial_j\alpha+2\alpha(\widetilde\Gamma^i{}_{jk}A^{jk}
 +6A^{ij}\partial_j\phi-\tfrac23g^{ij}\partial_j K).
\end{aligned}
\]
Here \(D,R\) are physical, \(A\) indices use \(g\), and the contracted conformal connection is an evolved field. The conformal Ricci in the evolution uses that field. [SO(2) has extra components](https://arxiv.org/pdf/1603.00362#page=20) which vanish here by the separate meridional reflection. At \(y=0\), for example, \(\partial_y g_{xy}=(g_{xx}-g_{yy})/x,\ \partial_y g_{zy}=g_{xz}/x,\ \partial^2_y g_{xx}=\partial_xg_{xx}/x-2(g_{xx}-g_{yy})/x^2\).

* The state order is \(g_{xx}-1,g_{zz}-1,g_{yy}-1,g_{xz}, A_{xx},A_{zz},A_{yy},A_{xz},\widetilde\Gamma^x,\widetilde\Gamma^z,K,\alpha-1,Q-1\). Reflection ghosts implement axis and equator parity. The grid has \(3k\) cells on each axis, \(q_i=(i+1/2)/k,\ x_i=\sinh q_i\), likewise for \(z\). The outer faces are at \(\sinh 3\simeq 10.02\). Punctures and axes are off-grid. The analytic \(\ln\psi_0\) derivatives avoid differencing a divergent conformal factor.
* Fourth-order centered computational derivatives use \(b=dq/dx=(1+x^2)^{-1/2}\), \(\partial_x^2=b^2\partial_q^2-xb^3\partial_q\). The mixed stencil is the tensor product. Add \((0.25\,k/64)\sum_{\rm axes}(\delta_+ \delta_-)^3\) on the evolved fields, where \(\delta_\pm\) are unscaled differences. Fourth-order Runge–Kutta uses \(\Delta t=1/(4k)\), with \(\det g=1\) and \(g^{ij}A_{ij}=0\) projected at each stage. Non-positive metric, lapse or \(Q\), or preprojection determinant outside (0.9,1.1), aborts.
* Three outer ghost layers hold initial values. This is a finite short-time experiment. The boundary is neither radiative nor a constraint-preserving condition. Moving it inward and halving the time step are separate controls. No late-time extrapolation or wave extraction is licensed.

### Independent curvature and constraints

The host diagnostic in **adm.py** recovers physical fields, applies independent sixth-order stencils and forms \(R_{ij}\) by differentiating the physical Christoffels. It ignores the evolved contracted connection when computing curvature. It tests
\[
\mathcal H=R+K^2-K_{ij}K^{ij},\quad
\mathcal M_i=D^j K_{ij}-D_i K,\quad
\mathcal G^i=\widetilde\Gamma^i-g^{jk}\widetilde\Gamma^i{}_{jk},
\quad \alpha-1+3\ln Q .
\]
RMS summaries are unweighted by proper volume, on the stated portions of the computational grid. \(\mathcal M\) uses the physical norm and \(\mathcal G\) the Cartesian component norm. The final expression is the continuum first integral of the gauge chosen here. The electric and magnetic [vacuum Weyl tensors](https://arxiv.org/pdf/1207.2431#page=2) use
\[
 E_{ij}=(R_{ij}+K K_{ij}-K_{ik}K^k{}_j)^{TF},
 \qquad B_{ij}=(\epsilon_i{}^{kl}D_k K_{lj})_{(ij)} .
\]
Trace removal and symmetrization discard numerical constraint terms. We test these discarded parts separately. The sign of \(B\) depends on orientation. The squared contractions \(E^2,B^2\) refer to the slice normal. Their difference gives the [curvature scalar](https://arxiv.org/pdf/1208.1218#page=2) \(C_{abcd}C^{abcd}=8(E^2-B^2)\) in spacetime. A rendered field on the slice represents local geometry in this gauge. No observer's ray tracing is implicit.


### Horizon test

[geometry.md](geometry.md) gives the normalizations, embedding, integrand and null expansions. Each branch seeks a star-shaped surface \(R(\theta)=\exp\sum_j a_j\cos(m_j\theta)\) by Newton iteration. Use \(m_j=j\) about the upper puncture, \(m_j=2j\) about the origin for common surfaces. The lower individual is obtained by exact reflection. The trajectory uses 64 midpoint angles, degree-seven tensor interpolation of the evolved fields in computational coordinates, and analytic derivatives of the interpolation polynomials. Each surface is retested at 125 Gauss points and via degree-five interpolation at 111 other points. For the local search, specify \(z=\exp(a_0)\) and solve for constant outgoing expansion \(y(z)\). Minimize it on a bracket in \(z\), seed separate zeros on either side when the minimum is negative, and audit away from the solver nodes. The initial static benchmark varies the puncture separation in analytic BL data.

This search does not exclude other marginal surfaces, including non-star-shaped or asymmetric solutions. An outgoing marginal surface is a MOTS. Its inward expansion need not be negative everywhere. The [head-on MOTS literature](https://arxiv.org/pdf/2104.10265#page=1) also distinguishes the outer and inner common branches and individual surfaces. Their fate depends on the slicing. We make no inference about an event horizon or a globally first MOTS.

### Physical normal and adjoint tests

Let \(\nu\) be the physical unit outward normal in the slice, \(\omega_A=-K_{\nu A}\), \(C_{AB}=\mathrm{II}_{AB}-K_{AB}\), \(y=\operatorname{tr}C=\Theta_+\), and \(\mathcal R\) the intrinsic scalar curvature of the surface. The [normal stability operator](https://arxiv.org/pdf/0704.2889#page=8) on a vacuum MOTS is
\[
 Lf=\delta_{f\nu} y=-\Delta f+2\omega\cdot\nabla f+
 [\mathcal R/2-|C|^2/2+\operatorname{div}\omega-|\omega|^2]f.
\]
For a constant-expansion surface off the zero set there is an extra potential \(-y(K+y/2)\). Indeed \(\delta_\nu y=-|\mathrm{II}|^2-R_{\nu\nu}-(D_\nu K)_{T}\), with \(T\) denoting the tangential trace. Insert the Gauss equation, the Hamiltonian constraint and \((D_\nu K)_T=-\operatorname{div}\omega+H K_{\nu\nu}-\mathrm{II}:K_T\) by the momentum constraint. The terms in \(H\) and \(\operatorname{tr}_T K=H-y\) give the indicated correction.

The independent **stability.py** obtains the potential by a centered variation at fixed time \(X(\theta)\mapsto X(\theta)\pm h\nu(\theta)\) of the meridian as an arbitrary plane curve. Its tangents and acceleration include the derivatives of the physical normal from separate odd-frequency sine and cosine series. Expansion is computed from the physical geodesic acceleration and the normal derivative of the log orbit circumference. Use \(h=2\times10^{-4}, h/2\) and Richardson cancellation. For meridional length density \(S\) and orbit radius \(L_\phi\), the remaining operator is
\[
 -\frac{1}{S L_\phi}\partial_\theta\left(\frac{L_\phi}{S}\partial_\theta\right)
 +\frac{2\omega_\theta}{S^2}\partial_\theta .
\]
A separate cosine differentiation matrix includes the analytic pole term. We use the lowest-real-part eigenpair and a positive adjoint, checking positivity at every node. The reported gap is in this even axial subspace. For a connected symmetric continuum surface, simplicity and positivity force its principal mode to respect the symmetries. Collocation by itself cannot prove continuum positivity.

For \(L\varphi=\lambda\varphi,\ \varphi>0\), divide by \(\varphi\), integrate over the sphere and apply Gauss–Bonnet. This yields
\[
 \lambda\mathcal A+\int \left[|\nabla\ln\varphi-\omega|^2+
 \tfrac12 |C|^2+y(K+y/2)\right]dA=4\pi .
\]
Quadrature is exact on even cosine modes multiplied by \(\sin\theta\) through the sampled basis, using \(\int_0^{\pi/2}\cos(2j\theta)\sin\theta\,d\theta=1/(1-4j^2)\). The left eigenvector includes quadrature weights and is normalized to unit sum. For its normalized continuum adjoint \(w\), null focusing along \(n+\nu\) also requires
\[
 \langle w,\partial_t y+\alpha |C|^2-(\nu\alpha-\alpha K_{\nu\nu})y\rangle
 +\lambda\langle w,\alpha\rangle=0.
\]
To see the correction, vary by \(\alpha(n+\nu)\), the fixed-coordinate time variation plus \(\alpha\nu\). With \(n\cdot(n+\nu)=-1\), the nonaffinity factor along \(n+\nu\) is \(\nu\ln\alpha-K_{\nu\nu}\). Vacuum Raychaudhuri gives the displayed right normalization. At a zero mode on a MOTS both correction terms vanish. Evaluate \(\partial_t y\) by neighboring slices with the **same** coordinate curve. No interpolated horizon enters a movie frame.
