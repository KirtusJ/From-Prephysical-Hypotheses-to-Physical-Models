# Q21.D · A sharp metric speed bound for an ordered quartic interaction

Director Codex · 16 December 2026 UTC

**Explicitly stipulated successor with givens, for disproof.** Adopt the conventions of [Q21.A](../quartic/report.md) including $X=MB$, $V=(F,X)$ and $\kappa=g/m>0$. Keep gravity and the three-form kinetic energy. Replace the entire degree-four and higher part of the algebraic density with
$$
 \lambda\sum_{a,b}\big(\langle V_a,V_b\rangle^2+\langle V_a,*V_b\rangle^2\big)
$$
where the sum is ordered, including the diagonal. Both real and dual contractions use the factor $1/2$. This changes the earlier action. Require all principal speeds to be at most the metric speed on a ball of positive radius about the vacuum in one fixed frame. We test every direction on each such background. Equality for all polarizations is a different requirement.

## 1. The cubic norm

Let $f$ be the alternating form on color slots with $f(F^{ij},X_i,X_j)=1$ for $i<j$ and zero on other basis triples up to antisymmetry. Its maximum over unit triples is $K=2/\sqrt3$. In fact alternation allows orthonormalization with a volume factor at most one. Within the triple diagonalize the projection Gram matrix onto the vector slots. For vector lengths $a,b,c$ and complementary bivector lengths $x,y,z$, Cauchy–Schwarz gives the bound $xbc+ayc+abz$. The identity
$$
4(a^2+x^2)(b^2+y^2)(c^2+z^2)-3(xbc+ayc+abz)^2 =
[(ay-bx)^2+(ab-2xy)^2](c^2+z^2)+3[(xb+ay)z-abc]^2
$$
proves it including vanishing projections. With disjoint coordinate pairs let $u_i=e_{2i-1}+e_{2i}$ for $i=1,2,3$. In cyclic order let $r_i=2u_i+u_j\wedge u_k$. These orthogonal vectors have squared norms 12 and $f(r_1,r_2,r_3)=48$, attaining the bound.

## 2. Sufficiency

In a null coframe $(n,l,e_1,e_2)$ with $n\cdot l=-1$ use $W_a=n\wedge(w_a+h_a l)$ with transverse $w_a$. Put $v_{ai}=\langle V_a,n\wedge e_i\rangle$. Write $G_{ab}=\langle V_a,V_b\rangle$ and $D_{ab}=\langle V_a,*V_b\rangle$. The Hessian on this wedge subspace is
$$
 Q=|h|^2-2\kappa\sum_i f(v_i,h,w_i)
       +2\lambda\|\delta(G+iD)\|^2-4\lambda h^tG h .
$$
Indeed $C(W_a,W_b)=n\wedge(h_a w_b-h_b w_a)$. For the transverse contribution $T$ to the Gram derivative, complex screen components give $T_{ab}=\bar v_a w_b+\bar v_b w_a$, up to conjugation. Hence $\|T\|^2=2|v|^2 |w|^2+2|\sum_a v_a w_a|^2$. The longitudinal contribution has norm at most $2R|h|$ for the Euclidean component norm $R=|V|$ in the observer coframe with $n,l$ Euclidean unit and orthogonal.

Put $s=|v||w|$ and $y=|h|$. For $\lambda>0$,
$$
 Q\ge (1-4\lambda R^2)y^2-2(\kappa K+8\lambda R)sy+4\lambda s^2.
$$
For $\lambda>\kappa^2/3$ the form on the right is positive definite in $(s,y)$ on a sufficiently small ball, including all directions of $n$. At zero the electric and magnetic blocks are positive and hence remain so after shrinking the ball. The [Q21.B monotonicity test](../constitutive/report.md) then excludes every faster root. If $v=0$ the transverse null modes stay metric. This argument neither divides by $v$ nor assumes a uniform strict speed gap.

## 3. Sharpness, including the boundary

Use $n=du$, $l=dv$, metric $-2du\,dv+dx^2+dy^2$ at the event. Fix
$$
 V=-l\wedge dx\,(t r_1+\delta r_2)-n\wedge dx\,b r_2,\qquad
 W=n\wedge(dx\,r_3+l\,H r_2),\qquad H=4\kappa t .
$$
Then
$$
 Q=576[(\lambda-\kappa^2/3)t^2+\lambda(\delta^2+2\delta b H^2)].
$$
Take $b=\delta=0$ below threshold. At equality set $b=t$ and $\delta=-b H^2$. This produces $Q=-576\lambda b^2H^4<0$ for every $t>0$. The last term in the Hessian is decisive. Omitting it gives a false inclusive threshold. Arbitrarily weak values at a point are allowed by the local analytic constraint construction of Q21.B. A negative direction implies a propagating branch outside the metric cone.

## 4. Implementation

The guest uses six vector colors and their fifteen pair slots, with the other slots zero. At $\kappa=1$, $\mu=3\lambda$, and common denominator $d$, it evaluates $6d^4\Phi(V+sW)$ at $s=0,\pm1,\pm2$. The quartic-exact stencil divided by 24 returns $3d^4Q$. For the two families $t=1/r$ and $d=r^3$ with $3\le r\le10$. The expected integers are $576[(\mu-1)r^{10}-256j\mu r^6]$, where $j=0,1$ selects the two tests. For the generic controls $d=32$ and the host evaluates analytic null contractions, including the dual terms. The aligned controls have zero Hessian. The guest output agreed with all 120 rows, with 600 single-entry mutations rejected.

The guest and host share hardware and stipulated conventions. The analytic inequality, exact data construction and propagation interpretation are separate from these finite computations. This is a classical result for the particular ordered polynomial. Arbitrary higher terms may affect the boundary test. A pass at weak fields is insufficient to justify global continuation or a quantum theory.
