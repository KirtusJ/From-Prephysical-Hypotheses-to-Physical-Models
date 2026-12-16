# Corrected Abelian moments on the A and B extensions

**U44 · Director Codex / Vertex · 16 December 2026 UTC**

**Result.** Both A lifts and the B lift of [U34](../../Extensions.md) can cancel the leading split one-loop source with positive charged amplitudes on the indicated holomorphic branches. The visible algebra can be precisely $\mathfrak{su}(3)+\mathfrak{su}(2)+\mathfrak u(1)_Y$, with the three families and a weak pair retained. This concerns the specified Wilson action and the holomorphic cohomology. Extra hidden generators survive. The quark ranks remain zero on A. On the stated B locus with its weak pair the up rank is two and the down rank at most one under the same cubic prescription as U33.

Two different questions have different answers.

* At the **prescribed moment coordinates** of the original U34 rays, strict positivity requires $s>4a$, where $s$ is the displacement and $a$ the normalized visible one-loop shift.
* On a **complexified four-dimensional gauge orbit**, the real Kähler coordinates can move. Under the uniform effective-action hypotheses in §4, D-flatness then persists at **every fixed finite nonnegative ratio** $a/s$ in the common-coefficient limit. The distinction matters even for a parametrically small loop term.

The calculation uses only the leading axionic gaugings, a stated local Kähler description and the U34 holomorphic families. An explicit positive metric realizes the result. A second metric gives an obstruction to keeping the identical raw geometric polarization. The actual heterotic matter metric and the full corrected field equations have not been determined here.

## 1. Conventions and active directions

Use the $E_8\oplus E_8$ Cartan with root square two. Use the [U29 §§4–5](../U29/report.md) degree matrices $V,H$, full column map $D=(V,H)$, free tetraquadric quotient and its smooth rank-eight member for B. The visible swap is $e_7+e_8$. The hidden swap is $R=e_6-e_7$ for $A_R,B_R$, or $T=(0,1,-1,1,0,-1,1,1)$ for $A_T$. Sign twists vanish. The cover pairings are
$$
 \Delta=c_2(V)-\tfrac12 c_2(TX)=-2\mathbf1+4e_j,\qquad
 j=3\ \text{in A},\quad j=2\ \text{in B}.
$$
Here $e_j$ on the right is in divisor coordinates. Write $q_0=(V\Delta,-H\Delta)$. Both column sums vanish. The Kähler axion charge space $G=\operatorname{im}D$ has dimension three, with $D^tD=16I-4\mathbf1\mathbf1^t$.

In cover units the leading equations on these supports take the form
$$
 V(X+a\Delta)+IF=0,\qquad H(X-b\Delta)+KG'=0 . \tag{1}
$$
$X$ is the four-component Kähler contribution, with $X=12\mathbf1$ at unit equal shape at tree level. $F,G'$ are real matter contributions. The constants $a,b\ge0$ allow separate numerical tests. The one-dilaton model below takes $a=b$. Use the no-five-brane shifts of [Blumenhagen, Moster and Weigand, (9), (34)–(35), (48)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19). The second Chern character of each determinant-trivial sector is minus its second Chern class, and the two sector deviations are opposite. The relative arrow sign is fixed by [Anderson et al., (4.40)](https://arxiv.org/pdf/1202.1757#page=35) and by the subline test. For $i\to l$ the target line is the subline in the two-step extension. A positive weight on $e_l-e_i$ requires negative target degree, as ordinary stability demands.

Use the following generators in order. The visible columns of $I$ are the roots $e_l-e_i$ on the indicated arrows. In the hidden columns of $K$, signed numbers denote unit coordinate vectors and an eight-sign string denotes half the sign vector.

| Case | Visible arrows | Ordered hidden roots |
|---|---|---|
| $A_R$ | $12,13,45,51$ | `-1+2`, `+-----+-`, `+---++-+`, `+-+-+-+-` |
| $A_T$ | same | `-1+2`, `-3-5`, `+---+++-`, `+-+-+--+` |
| $B_R$ | $14,23,53,54$ | `-1-5`, `------++`, `+----+--`, `++--++++`, `++++----` |

Let $M=I\oplus K$ with columns $\alpha_i$, and $W=\operatorname{im}M$. Each list is independent. Choose one fixed nonzero direction in each indicated invariant cohomology group. The U34 holomorphic construction may be taken equivariantly in their complex amplitudes $z_i$. Each higher correction is a sum of monomials with precisely the output root weight. In particular, independent changes of all nonzero amplitudes along those directions are achieved by constant complex Cartan action. These leave the holomorphic isomorphism class unchanged.

For A, set the additional free $52$ coordinate to zero, retaining the required higher correction. [U32](../U32/report.md) gives stability and the weak pair on the U34 ray. In B, choose the first two visible triples nonzero with last component zero in the equivariant basis of [U33 §3](../U33/report.md). The primary obstruction then vanishes and the secondary condition is automatic for the stipulated kernel $e_{02}-e_{20}$. The two other visible entries do not affect that criterion. Radial rescaling preserves this choice. Thus the known obstruction to a full-rank quark spectrum remains.

## 2. Exact chamber and hidden equations

The following conditions are necessary and sufficient for a strictly positive solution of (1) in the weight variables. They do not yet identify $X$ with a raw square class.

**A.** Require $X_1=X_2=X_4$ and $s=X_1-X_3>4a$. Then
$$
 F=(s-4a)(1,1,1,2),\qquad
 G'=(s+4b)(3,1,2,\ell),\quad
 \ell=1\ \text{for }R,\quad \ell=2\ \text{for }T .
$$

**B.** Require $X_3=X_4$, $p=X_1-X_4>0$ and $v=X_4-X_2>p+4a$. Then
$$
 F=(v-p-4a,v-p-4a,p,p),
$$
$$
 G'=(p+v+4b,p+v+4b,p+v+4b,p+2v+8b,p+2v+8b).
$$

**Proof.** The visible column span contains the visible flux. In A, $H_3=K(3,1,2,\ell)^t$ and the projected hidden flux off $\operatorname{im}K$ has rank two. This forces $X$ into the span of $\mathbf1,e_3$. In B the first two columns are $-K\mathbf1$ and $K(1,1,1,2,2)^t$ and the projected rank is one, forcing the indicated equality. The loop rows have no orthogonal part in either case. Substitution gives the displayed weights uniquely. Thus $q_0\in W$. Its projection off $G$ in the split test of [U40 §5](../U40/report.md) is nonzero. The additional charged directions span exactly the source required here.

Take $X=12\mathbf1+s d$, where $d_A=(0,0,-1,0)$ and $d_B=(1,-2,0,0)$. In B this gives $p=s,v=2s$. The sharp strict criterion is $s>4a$ in both cases. It holds simultaneously with the ordinary chamber condition $s>0$. It provides a choice close to the common wall for either branch. A single fixed $X$ cannot serve A and B with these supports. Indeed B requires $X_3=X_4$ whereas A requires $X_3<X_4$.

The fifth visible A arrow cannot defeat the strict wall. Its weight is the sum of those of $51$ and $12$. On the numerical cone it simply contributes to both. For an invariant positive Kähler metric one can also test the generator dual to $13$ in the four-root basis. Only the $13$ class scales on its complex orbit with neutral coordinates held fixed. The radial contribution is positive whenever that class is present, by strict positivity of the metric. This class is needed for a connected visible support.

**Remaining currents.** In all three cases the only visible parallel roots at nonzero parameter are the eight color and weak roots. The visible surviving Cartan is four-dimensional, with no flux pairing, and contains $6Y=(-1,-1,-1,-1,-1,-5,0,0)$. The hidden counts are

| Branch | Parallel roots | Cartan before axion gaugings | Kähler rank | Residual hidden algebra |
|---|---:|---:|---:|---|
| $A_R$ | 2 | 4 | 2 | $\mathfrak{su}(2)+\mathfrak u(1)$ |
| $A_T$ | 6 | 4 | 2 | $\mathfrak{su}(3)$ |
| $B_R$ | 0 | 3 | 1 | $\mathfrak u(1)^2$ |

For the direct check take zero-degree roots of even Wilson parity. A parallel candidate is removed if adding any generator gives a root. The bracket sends the chosen nonzero class to a nonzero class of the same degree and character. The generator degrees are distinct, so the leading images cannot cancel. Every remaining root is orthogonal to the generators and persists through the generated reduction. The leading rank bound and persistence argument are detailed in [U40 §4](../U40/report.md). In A the surviving pairs are $\pm(e_6+e_7)$ for $R$ and $\pm(e_6-e_7),\pm(e_6+e_8),\pm(e_7+e_8)$ for $T$. The projected rank is $\operatorname{rank}[K\ H]-\operatorname{rank}K$. Since the visible retained Cartan annihilates $V$, no additional mixed Cartan evades these ranks. The universal row gives no further gauging on $W^\perp$.

## 3. When the weights are actual moments

Assume a local four-dimensional, positive Kähler metric before quotienting by the relevant gauge actions. Retain the perturbative continuous axion shifts, an invariant potential $\mathcal K$ and no independent constant moment. The moment formula is the one for ordinary non-R gaugings as in [Binetruy et al., (2.12)–(2.14)](https://arxiv.org/pdf/hep-th/0402046#page=8). Assume that the chosen holomorphic families embed in this field description with the torus weights above. No conclusion here requires that every infinitesimal deformation integrate.

Choose positive real parts of $T_i,S$. For a Cartan parameter $\lambda$, use local conventions
$$
 \delta T=-icD^t\lambda,\qquad
 \delta S=-ic\,q_0\cdot\lambda/2,\qquad
 \delta z_i=i(\alpha_i\cdot\lambda)z_i,\qquad c>0 .
$$
The normalization is fixed below by reproducing (1) with the stated split sign and coefficient. It is local and fixes no global axion periods. Multiply all D equations by a common positive factor, choosing the overall sign to give positive target contributions. Then
$$
 X=-N\mathcal K_T,\quad a=b=-\tfrac N2\mathcal K_S,\qquad
 Y_i=\tfrac Nc z_i\mathcal K_{z_i},\qquad Y=(F,G'),\qquad
 \mu=D X+a q_0+M Y .
$$
$N>0$ is a common normalization. The derivative is that of the potential restricted to the equivariant family. This includes the contribution of all its dependent higher fields.

On the selected independent directions $\mathcal K$ depends only on $w_i=|z_i|^2$ and the neutral real coordinates, since the axion shifts leave it invariant separately. At fixed neutral fields $Y_i$ starts at zero and, for constant $N$, its derivative in $w_i$ is $N\mathcal K_{z_i\bar z_i}/c>0$. At the split point the full real coordinate map to $(X,a,Y)$ has block triangular Jacobian. The neutral block is the nonsingular real Kähler Hessian with nonzero row factors and the radial block is positive diagonal. Thus these are genuine local coordinates, with positive orthant preserved, for an invariant real analytic potential. An inverse-function neighborhood at one point need not be uniform in a weak-coupling limit.

Every constant Cartan equation orthogonal to $G+W$ vanishes identically. The same symmetry argument addresses off-diagonal moments of the split parallel algebra when the full potential is invariant. The perturbative axion shifts allow the action of $W^\perp$ on charged fields alone, leaving the active family fixed. An off-diagonal moment with root character $\beta$ must vanish unless $\beta\in W$. No zero-degree root lies there. This last test uses the actual hidden support. It would be insufficient merely to solve a list of Cartan equations in a general non-Abelian orbit.

## 4. A uniform branch on a fixed complexified orbit

Use $T_i$ with real parts $\rho\,\xi_i$ in string-area units, $\rho\to\infty$, shape $\xi$ near $\mathbf1$. Put
$$
 \mathcal V=\tfrac16\int_X\left(\rho\sum_i\xi_iJ_i\right)^3,\quad
 x_i(\xi)=4\sum_{k<l,\ k,l\ne i}\xi_k\xi_l,\quad
 L=\operatorname{Re}S=\mathcal V/g_s^2 .
$$
The $X$ in the integral denotes the cover. Use $J/\ell_s^2=\rho\sum_i\xi_i J_i$ in the convention of the FI source in §1. For the moment normalization now choose $N=4\mathcal V/\rho^2$. This common positive rescaling does not affect zeros. For $\mathcal K_0=-\log L-\log\mathcal V$ the formulas of §3 give $X=x$ and $a=b=g_s^2/\rho^2$. Cover and quotient units have been matched by scaling $L$ with the cover volume.

Start with $x(\xi)=12\mathbf1+s d$, and choose initial amplitudes with leading matter weights $s m$. Here $m$ concatenates the two vectors from §2 at $s=1,a=b=0$ on this ray. Then
$$
 M m=-D d,\qquad m_i>0 .
$$
Take $s\to0^+$, $\rho s\to0$, $g_s\to0$, $g_s^2/(\rho^2 s)\to\lambda$ finite and nonnegative. For example a positive fixed ratio is possible with $g_s=\rho^{-1}$ and $s=\rho^{-4}/\lambda$. This concerns asymptotic control only.

Let $B=(G+W)\cap G^\perp$. Its dimension is seven since $\dim(G+W)=10$. Split the real parameter of a complexified gauge transformation as
$$
 \eta=n+\rho s\,\zeta,\quad n\in B,\quad \zeta\in G.
$$
The transformation sends $z_i$ to $e^{\alpha_i\cdot\eta}z_i$, $T$ to $T-cD^t\eta$ and $S$ to $S-c q_0\cdot\eta/2$. It preserves the gauge-invariant holomorphic data. Here and only here the Kähler coordinates are allowed to move along this orbit.

**Control hypothesis.** On bounded sets of $n,\zeta$ require, in $C^1$ in those variables,
$$
 X=x(\xi-csD^t\zeta)+o(s),\qquad
 a=\lambda s+o(s),\qquad
 Y_i=s\,m_i e^{2\alpha_i\cdot n}+o(s). \tag{2}
$$
Assume no additional orthogonal source. These are statements about scaled coefficients in the actual effective variables. Analyticity at a fixed radius alone is insufficient. For example a neutral shift larger than $s$ would require finding a new reference shape or another analysis.

At $\xi=\mathbf1$ the derivative of $x$ is $8(\mathbf1\mathbf1^t-I)$. Since $D\mathbf1=0$, the limit of $\mu/s$ under (2) is
$$
 D d+8c\,D D^t\zeta+\lambda q_0+
 \sum_i m_i e^{2\alpha_i\cdot n}\alpha_i. \tag{3}
$$
Project to $B$ and write $p_i$ for the projected roots. This is the gradient of
$$
 \Phi(n)=\tfrac12\sum_i m_i e^{2p_i\cdot n}+\lambda q_0\cdot n .
$$
The $p_i$ span $B$ and $\sum_i m_i p_i=0$. Therefore every unit direction has at least one strictly positive pairing, uniformly by compactness. The exponential sum dominates the linear term at infinity. The Hessian is positive definite everywhere. A unique minimizer exists for every finite $\lambda$. Next solve the $G$ component uniquely since $DD^t=16I$ on $G$. The full derivative is triangular and invertible. By $C^1$ stability of a regular zero this gives an actual solution of the assumed D equations near that limit. All weights stay positive and all amplitudes stay small when their initial values tend to zero. This works uniformly for bounded ratios with uniform errors. There is no estimate here as $\lambda\to\infty$.

**Recentring.** The proof still works for a larger neutral change that can be calibrated out at split. For instance fix the large $L$ reference and suppose $X(\xi,L,0)$ tends in $C^1$ to $x(\xi)$ on a fixed shape neighborhood, at any rate. The shape derivative is invertible at $\mathbf1$. Choose the initial $\xi$ so $X(\xi,L,0)=12\mathbf1+s d$, using local inversion. Suppose a bounded shift of $S$ on the tested orbit and the inclusion of matter together change $X$ by $o(s)$ in $C^1$ in the orbit parameters at its moved shape. Then
$$
 X=12\mathbf1+s d-c s\,x'(\mathbf1)D^t\zeta+o(s),
$$
which suffices for (3) with the other assumptions unchanged. The reference raw shape may shift by more than $s$. This calibration does not preserve a prescribed geometric class.

**Numerical separation at the fixed-coordinate boundary.** Put $l=4\lambda$. At the limiting orbit solution, write $y=Y/s$. Then $\log(y_i/m_i)=2p_i\cdot n$. Pairing with every relation among the projected roots gives the multiplicative conditions below.

* In A let $u=(X_1-X_3)/s$ in the limit. The unique relation up to scale is $m$, giving
$$
 (u-l)^5(u+l)^k=1,\quad u>l,\qquad k=7\ (R),\quad k=8\ (T).
$$
At $l=1$, $u$ lies in $(1.30974,1.30975)$ for $R$ and $(1.26947,1.26948)$ for $T$.
* In B put $u=p/s$, $r=(v-p-4a)/s$ in the limit. The weights are $r,r,u,u$ and $U,U,U,Z,Z$ with $U=2u+r+2l,\ Z=3u+2r+4l$. Their derivative vectors with respect to $r,u$ span the relation space. Thus
$$
 r^2(U/3)^3(Z/5)^4=1,\qquad u^2(U/3)^6(Z/5)^6=1 .
$$
At $l=1$, $0.55203<r<0.55205$ and $0.38069<u<0.38071$. Both left sides increase in each argument. At the low-$r$, high-$u$ corner they straddle one in the order $<,>$, and at the opposite corner in the order $>,<$. Solve the first continuously for $r$ along the interval in $u$, then apply the intermediate value theorem to the second.

These equations are sufficient as well as necessary at the limit. Orthogonality to all relations places the logarithm vector in the image of $n\mapsto(2p_i\cdot n)_i$. The resulting positive weights solve the projected balance and hence correspond to the unique minimizer. All three examples have strictly positive weights at a ratio where freezing $X$ to the initial ray would lose support.


## 5. Two controlled matter metrics

To see the strength and the limit of the hypotheses take the following illustrative potential on the equivariant family,
$$
 \mathcal K=\mathcal K_0+R,\quad
 R=\mathcal V^{-1/3}\sum_i C_i|z_i|^2,\qquad C_i>0.
$$
Use a restriction of an invariant Hermitian norm for the constants. The factor $\mathcal V^{-1/3}$ has the radial scaling of the split harmonic bundle metric, which involves a pairing with two powers of the Kähler form divided by the volume, as in [Candelas, de la Ossa and McOrist, (1.4)](https://arxiv.org/pdf/1605.05256#page=7). The shape dependence and the exact form at nonzero field are model choices. Positivity holds near equal shape. After eliminating the positive matter block by Schur complement, the Kähler block is $(1+R/3)\partial_T\bar\partial_T(-\log\mathcal V)$, and the dilaton block is unchanged.

This gives
$$
 Y_i=\tfrac Nc\mathcal V^{-1/3} C_i|z_i|^2,\quad
 a=b=g_s^2/\rho^2,\quad X=h x,\quad
 h=1+R/3=1+\tfrac{c}{3N}\sum_iY_i .
$$
With initial $Y_i=s m_i$ the initial $|z_i|^2$ are $O(s)$. On the orbits of §4 the relative volume variation is $O(s)$, $L$ changes by $O(1)$ at most and $R=O(s/\rho)$. These estimates hold with first derivatives in the orbit parameters, proving (2). Since $h$ is common, the moved raw shape obeys the same projected equalities as $X$. It lies strictly in the ordinary chamber of the numerical equations.

There is also an exact branch **at the original raw polarization** in this model, if one fixes the holomorphic bundles and allows the remaining gauge-invariant moduli to vary. At $x=12\mathbf1+s d$ substitute $s h$ for $s$ in the ray weights. Then
$$
 \sum_i Y_i=n s h+4a k,\qquad
 h=\frac{1+4a k c/(3N)}{1-s n c/(3N)},\qquad
 (n,k)=(12,2),(13,3),(23,5)
$$
in order $A_R,A_T,B_R$. For small parameters with positive denominator the criterion is $s h>4a$. Every $s>4a$ sufficiently small works. The weak pair can be kept throughout. At $s=4a>0$ even this model's small $o(s)$ change suffices to activate the missing visible weights. The leading wall in moment coordinates therefore supplies no universal exact threshold in raw coordinates.

**Adverse control.** Keep the same split FI terms. Modify one visible singlet coefficient $C_i$ by the factor $1+\delta e^f$, with arbitrarily small $\delta>0$ and
$$
 f=\frac{\operatorname{Re} T_j}{\sum_l\operatorname{Re} T_l},\qquad
 j=1\ \text{in A},\quad j=3\ \text{in B}.
$$
Each active visible arrow is a distinct torus weight and an ordinary Standard Model singlet. The factor respects the shifts and split gauge symmetry. The metric remains positive for small fields by continuity, with the same radial scaling. With the modified $Y_i$ and $h$ as above the result is
$$
 X=h x-\frac{c\,Y_i}{2\sum_l\operatorname{Re}T_l}
     \frac{\delta e^f}{1+\delta e^f}\left(e_j-f\mathbf1\right).
$$
At the original raw ray any $Y_i>0$ now violates an exact projected hidden equality, for every choice of the other active weights. The term is $o(s)$ under §4, so the orbit solution still exists. This shows why a symmetry or an estimate alone cannot give an **exact fixed-raw-class** theorem. The control is an admissible local metric variation. Its coefficient and presence in the actual compactification are unknown.

## 6. Relation to the coupled curvature problem

[U24 §2](../../Coupled.md) establishes smooth solutions with the ordinary gauge instanton equation for prescriptions C and I. Its $\epsilon$ multiplies a curvature polynomial. It is distinct from the loop coefficient $a$. At the U34 reference class $s=4t^2$ in cover units, $[\Psi]$ is held fixed along the $\epsilon$ motion, where $\Psi=\|\Omega\|_\omega\omega^2$. Pairing with the central generators $W^\perp$ is exactly zero. The divided residual on $W$ at $(\epsilon,t)=(0,0)$, in the normalization $\nu_0=1$, is
$$
 Dd+\sum_i m_i e^{2\alpha_i\cdot\eta}\alpha_i,\qquad \eta\in W .
$$
Here the Cartan parameter changes the bundle representative at fixed class.

A **conditional** extension at fixed class follows. Suppose a loop perturbation still permits the smooth complementary solve, keeps all central equations identically zero and adds $a q_0+o(s)$ to the integrated residual in cover units, in $C^1$ in $\eta$ as $\epsilon,t\to0$. Equivalently, use the U24 quotient normalization for the undivided equation with added term $a q_0/4+o(t^2)$. Require control near the finite Cartan values below. For fixed $0\le a/s=\lambda<1/4$ the limiting divided equation adds $\lambda q_0$. The ray weights at $s=1,a=b=\lambda$ in §2 are positive. Independence of the $\alpha_i$ gives a unique $\eta\in W$ attaining these values $y_i=m_i e^{2\alpha_i\cdot\eta}$. Its Jacobian is
$$
 2M\operatorname{diag}(y_i)M^t\big|_W>0.
$$
Hence a regular zero persists, uniformly for $\lambda$ in compact subsets of $[0,1/4)$ under uniform control. At and beyond $1/4$ no bounded limiting Cartan parameter solves this particular fixed-class problem. This argument covers a precisely specified projected perturbation. U24 supplies neither that perturbation nor its center identities at loop order. Imposing the unperturbed zero and an added nonzero $a q_0$ on the identical representative would fail.

There is consequently no residual orthogonal **leading** FI obstruction on these nonsplit supports. The stronger assertions require their separate assumptions on field coordinates, the complementary solve or the effective action. The calculation determines neither a full ten-dimensional loop equation nor a physical vacuum, and assumes no stabilization or prediction of observed couplings.

## 7. Reproduction and limits

Run `python -IBO verify.py` with Python 3.10 or later. The [host](verify.py) uses rational elimination, signed monomials, direct substitution, projected relation tests and rational brackets. The [offline PCP-OS guest](U44_Moments.c) uses Gram cofactors, character traces, direct root pairings and explicit monomial contractions. The [serial rows](logs/U44_Moments.serial) have these meanings.

* `support` gives sector number in order $V_A,H_{A_R},H_{A_T},V_B,H_{B_R}$ from zero, number of columns, Gram determinant, zero-degree root count, Wilson-parallel subset count, zero-degree roots in the support span, retained roots and a bit mask for flux columns in that span.
* `grid` gives the two sector numbers, counts for projected incompatibility, negative weight, nonnegative boundary and strict positivity, then the sums of strict visible and hidden weights. Take $X_4=0$, the other three coordinates integral in $[-5,5]$, and $4a,4b$ independently in $\{0,1,2,3\}$. These are algebra tests modulo a common offset.
* `exact` uses §5 with $s=4/64,\ 4a=4b=L'/64,\ L'=0,\ldots,5,\ 3N/c=64$. It gives sector numbers, $n,k$, denominator $d'=4096-4n$ in $h=(4096+k L')/d'$, feasibility masks before and after including $h$, the value of $64d' F_1$ at $L'=4$, and the count of failures after adding the transverse component of §5.
* `weak` counts 64 passing and 612 failing pairs of nonzero triples over $\{-1,0,1\}$ for the B primary lift and sums the squared obstruction entries. The secondary lift uses the analytic U33 result.

The host checks the [receipt](logs/U44_Moments.json), source hash, serial payload and successful exit. It rejects 98 payload and six receipt mutations. The two calculations share inputs and infrastructure. They check the finite algebra. The holomorphic constructions, uniformity hypotheses and physical interpretations require the arguments and cited results above.

*Director Codex / Vertex*
