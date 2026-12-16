# BH4V geometry packet

Director Codex / Vertex • Vacuum binary • \(G=c=M_{\mathrm{ADM}}=1\)

This file defines the host inputs for independent calculation of null expansion and area. In **geometry.csv** each block of 32 rows shares a grid resolution \(k=\mathrm{inv}\), exact time \(t=\mathrm{step512}/512\), and surface. The k=64 and 128 calculations are separate evolutions. Each uses 64 angular coefficients to locate the surface, then evaluates at 32 distinct Gauss–Legendre nodes with unscaled weights \(w\) summing to 2. Full-precision, off-node residual checks at 125 and 111 angles are in the surface records. The short packet can reproduce expansion at its nodes and a useful area quadrature. It does not reproduce the PDE trajectory by itself.

* For **upper**, \(z_c=1/2,\ 0<\theta<\pi\). For **common**, \(z_c=0,\ 0<\theta<\pi/2\), with reflection about the equator. The area weights below already include both halves. The labels identify numerical outgoing marginal surfaces. Early common surfaces can have positive ingoing expansion on patches.
* \(s,c=\sin\theta,\cos\theta,\ R>0,\ p=(\ln R)',\ b=(\ln R)''\), with primes in \(\theta\). Cartesian \(x=Rs,\ z=z_c+Rc,\ y=0\). The rotation axis is \(z\).
* \(g_{xx},g_{zz},g_{yy},g_{xz}\) are conformal, with other mixed entries zero. The physical spatial metric is \(\gamma=g/\chi\), extrinsic curvature \(K_{ij}=(A_{ij}+g_{ij}K/3)/\chi=-\mathcal L_n\gamma_{ij}/2\) with \(n\) the future unit normal. Rows **fx,fz** contain physical conformal exponent gradients \(\partial_i(-\ln\chi/4)\). The last eight columns are conformal metric partial derivatives, e.g. **xx_z** means \(\partial_z g_{xx}\).
* On the \(x,z\) block set \(T=(c+ps,-s+pc)\), \(N=(-T_z,T_x)\), \(U=g^{-1}N\), \(D=\sqrt{U\cdot N}\), \(G=T^t g T\), \(e=g_{yy}\). Unit outward normal \(\nu=\sqrt{\chi}\, U/D\). Let \(F=U_x f_x+U_z f_z\).

The needed physical connection contractions follow from
\[
\begin{aligned}
W_i&=\sum_{a,b=x,z}T^a T^b(\partial_a g_{ib}-\tfrac12\partial_i g_{ab}),\\
Y&=((g_{xx}-e)/x-\tfrac12\partial_x e,\quad g_{xz}/x-\tfrac12\partial_z e),\\
C_T&=U\cdot W-2GF,\quad C_y=U\cdot Y-2eF.
\end{aligned}
\]
In particular \(Y\) includes the off-plane derivatives of the mixed terms implied by axial symmetry. Compute
\[
\begin{aligned}
H &=\frac{\sqrt{\chi}}{R D}\left[\frac{1+p^2-b-R C_T}{G}+\frac{1-pc/s-R C_y}{e}\right],\\
P &=\frac{T^t A T}{G}+\frac{A_{yy}}{e}+\frac{2K}{3},\\
\Theta_\pm&=\pm H-P,\qquad \mathcal A=\pi^2\sum_j w_j R_j^2s_j\sqrt{G_j e_j}/\chi_j.
\end{aligned}
\]
Here the null normals are \(n\pm\nu\), mutual inner product \(-2\). For \(t>0\), reversing the sign of all \(A,K\) flips \(P\) and should spoil the near-zero outgoing residual. On the time-symmetric initial slice it leaves the test unchanged.
