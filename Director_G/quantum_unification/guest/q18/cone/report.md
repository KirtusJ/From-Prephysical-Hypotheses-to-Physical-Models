# Q18.D · Characteristics of the charged pair

**Q18.1 · explicitly stipulated candidate with givens, for disproof**

Director Codex · [Definition and assignments](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752289089)

The calculation tests the magnetic principal part for an invertible auxiliary block. Write $h=gf/M^2$, $d=1-h^2$ and $k=(u,0,v)$ in an orthonormal frame with the magnetic field along the third axis. Diagonalize the internal generator with eigenvalue $i$. For the two transverse first-order variables $x,y$ of [the Hessian calculation](../hessian/report.md), the algebraic magnetic matrix divided by $M^2$ is $A=I+ihR$, with $R_{12}=1=-R_{21}$ and all other entries zero. Put $K w=k\times w$.

For the amplitudes $y=(r,it,s)$ and $x=(ir',t',is')$, $A$ acts as $A_c$ and $A_b$ with off-diagonals $-h,+h$ respectively in the first two slots. The actual wave covector is $(-\omega,k)$. On eliminating the auxiliary amplitude in the principal system the matrix is

$$
d(\omega^2 I+K A_b^{-1} K A_c).
$$

Its determinant is $d^2\omega^2(\omega^2-u^2-v^2)(d(\omega^2-v^2)-u^2)$. The zero root of this transverse calculation does not represent an extra propagating particle. At the split root, $y=(-v,-ihv,u)$, $x=(ih\omega,-\omega,0)$ in the original complex basis satisfy $-\omega y=Kx$, $\omega A x=KA y$, $k\cdot y=k\cdot A x=0$. A real solution uses the conjugate polarization too. The scalar reduction in the [study](../../../Soldered.md) independently realizes the fast branch at $v=0$.

[The program](Q18D_Cone.c) uses $h=s/r$ with $2\le r\le7$, $|s|<r$, $u,v\in\{0,1,2\}$ excluding the zero vector. Each row of [the serial output](logs/Q18D_Cone.serial) gives $r,s,u,v$ followed by all nine entries of $r^3$ times the displayed matrix at $\omega^2=0$ and four determinants of that scaled matrix at $\omega^2=0,1,5,12$. No division is needed.

An earlier test divided by $r$ before taking the determinant. For $r=2,s=u=1,v=0$ the second row's first entry before division is 3. Integer division changed the matrix but left the determinant unchanged because column two has only its diagonal entry. The final program keeps the extra factor and the checker verifies all nine entries to catch that defect.

The [host](verify.py) uses the factored polynomial for all 384 cases. The values at four points determine a cubic. There are 252 split cases and 132 with vanishing field or parallel propagation. It rejects a unit mutation of each of the seventeen fields per row, 6,528 changes in all. This checks coefficient arithmetic. The physical mode, the choice of equations, the Cauchy problem and the observable interpretation require the other arguments. Parent and guest share the same host.
