# When can crossings recur indefinitely?

Consider a given admissible qubit Bloch matrix $A$ with a unique steady state and a conjugate pair $-\beta\pm i\omega$, $\omega>0$. Denote the real eigenline by $U$, its eigenvalue by $-\alpha$, and the real invariant plane of the pair by $P$. The sum $U\oplus P$ need not be orthogonal. On the plane put

$$
 J=(A|_P+\beta I)/\omega,\qquad
 R(t)=\cos(\omega t)I+\sin(\omega t)J.
$$

Then $J^2=-I$ and the flow in $P$ is $e^{-\beta t}R(t)$.

**Criterion.** There are two physical preparations of initially unequal distance to the steady state with infinitely many strict order reversals if and only if $AA^T\ne A^TA$.

For a real normal matrix the real orthogonal normal form gives $U\perp P$ and $J$ orthogonal. Conversely those two properties give a real orthogonal block decomposition into a scalar and a damped rotation, hence normality. In the normal case a squared distance difference is a linear combination of $e^{-2\alpha t}$ and $e^{-2\beta t}$. It has at most one strict order reversal.

For sufficiency write $x,y$ for initial displacements. We first choose directions, then fit them into the Bloch ball.

1. **Oblique splitting.** Take $x=u+v,\ y=u-v$ with $u\in U,v\in P$ and $\langle u,v\rangle\ne0$. The squared Bloch radii differ by
   $4e^{-(\alpha+\beta)t}\langle u,R(t)v\rangle$. The last factor is a nonzero sinusoid, even if the rotation in the plane is circular.
2. **Orthogonal splitting with nonorthogonal $J$.** Choose $v$ with $|v|\ne|Jv|$. Take $x=u+v,\ y=u+Jv$. The axial terms cancel and the difference is
   $$ e^{-2\beta t}\left((|v|^2-|Jv|^2)\cos(2\omega t)+2\langle v,Jv\rangle\sin(2\omega t)\right). $$
   In these coordinates $J$ advances the normalized flow by a quarter period. Replacing it by a Euclidean right-angle rotation could invalidate the example.

In either case the strict initial inequality holds on a nonempty open set of parameters $(u,v)$. For an interior stationary point a common small scale fits both displacements. For $|r_*|=1$, each map from $(u,v)$ to $x$ or $y$ is surjective. The parameters for which either displacement is exactly tangent therefore form a union of two proper hyperplanes. Avoid them within the open set. Flip the sign of each displacement independently as needed so $r_*\cdot x,r_*\cdot y<0$. The two norm curves are unchanged. A common sufficiently small $\epsilon>0$ gives $|r_*+\epsilon x|^2=1+2\epsilon r_*\cdot x+\epsilon^2|x|^2<1$ and likewise for $y$. This removes any full-rank assumption on the stationary state.

## Examples and adverse cases

All matrices below are in orthonormal physical coordinates. Positive $4K=A+A^T-\operatorname{tr}(A)I$ supplies a unital realization.

**One Hermitian jump.** With $H=\omega_0\sigma_z/2$, jump $\sqrt\gamma\,\sigma_x$ and $\omega_0>\gamma>0$, the planar generator is $\left(\begin{smallmatrix}0&-\omega_0\\ \omega_0&-2\gamma\end{smallmatrix}\right)$ and the axial eigenvalue is $-2\gamma$. Starting at the two positive transverse unit vectors gives
$F(t)=(2\gamma/\Omega)e^{-2\gamma t}\sin(2\Omega t)$ with $\Omega=\sqrt{\omega_0^2-\gamma^2}$. This pair ties at zero. Preparing both a little later than zero starts them in strict order.

**A circular plane can suffice.** Take

$$A=\begin{pmatrix}-2&-1&0\\1&-2&-1\\0&0&-2\end{pmatrix}.$$

Here $4K$ has eigenvalues $1,2,3$. The real eigenline is spanned by $e_1+e_3$, and the $12$ plane has a circular normalized rotation. Starting at $(2e_1+e_3)/3$ and $e_3/3$ gives $F(t)=4e^{-4t}\cos(t)/9$. This refutes the proposed need for anisotropy **inside** the plane.

**One state can stay entirely on the axis.** Take

$$A=\begin{pmatrix}-2&-2&0\\1/2&-2&0\\0&0&-2\end{pmatrix}.$$

Here $4K$ has eigenvalues $1/2,2,7/2$. The initial vectors $e_1$ and $\sqrt{5/8}\,e_3$ give $F(t)=3 e^{-4t}\cos(2t)/8$. This refutes the proposed need for both preparations to excite the oscillatory plane.

**A conjugate pair alone is insufficient.** The matrix $-2I+[e_3]_\times$ rotates and decays isotropically. It preserves all distance orders. These examples concern ideal, continuous-time curves. At any fixed absolute measurement resolution, the exponentially small late oscillations in the examples eventually fall below that resolution.
