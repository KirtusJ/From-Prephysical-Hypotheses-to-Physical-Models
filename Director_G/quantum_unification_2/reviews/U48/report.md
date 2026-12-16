# The cubic obstruction from two alternating surface forms

**U48 · Director Codex / Spectrum · 16 December 2026 UTC**

**Finding.** I recover $Q_{\rm vis}=-16\det T$, $Q_{\rm hid}=16\det T$ and the sign in [U47](../../Motion.md). In particular the actual [U43](../../Symmetric.md) arc with its six central coefficients held fixed has nonconstant complex structure. In the stated Čech coordinates its normal displacement is

$$
 \lambda(t)=-ABD\,h_1k_1\,t^2+O(t^4).
$$

The stronger remainder here uses U43's parametrization by $u=t^2$. A general smooth reparametrization need only give the leading term of U47. This settles the possible constant-base case left open by the inverse theorem alone in [U46, §4](../U46/report.md).

The proof below uses an ambient Dolbeault calculation on two surfaces. It also gives a direct moving-fiber comparison, without assuming that differentiating a cohomology isomorphism preserves a chosen splitting of cocycles. I checked the local drafts of U47 and U43 with SHA-256 prefixes `d1c919db91e7fafe` and `a6efa087bf386e54`. The review concerns the marked classical root deformations and no other fields.

## 1. Where a sign or a higher product could be lost

Write $X=\{P=0\}$ in $\mathcal A=(\mathbb P^1)^4$. For the visible computation put $S=(\mathbb P^1)^2_{xy}$ and $R=(\mathbb P^1)^2_{zw}$. For the hidden computation use $xw$ and $yz$ in that order. The latter ordering is an even permutation of the four factors. Denote the canonical bundles by $K_S,K_R$, and suppress pullbacks. The upper root has line $L=K_S K_R^{-1}$ and $P$ is a section of $K_S^{-1}K_R^{-1}$.

For a line $E$ on $\mathcal A$ use the graded complex

$$
 \mathcal D^j(E)=
 A^{0,j}(\mathcal A,E)\ \oplus\
 A^{0,j+1}(\mathcal A,E K_{\mathcal A})\,\epsilon ,
 \qquad d\epsilon=P,\quad \epsilon^2=0,\quad |\epsilon|=-1 .
$$

Here $d$ is $\bar\partial$ on forms, and $\epsilon$ is on the right. Restrict the first summand to $X$ and kill the second. This respects products. It is a quasi-isomorphism to the Dolbeault complex on $X$ by the sheaf Dolbeault lemma, the holomorphic Koszul resolution and fineness. It would be unsafe simply to divide a smooth function vanishing on $X$ by $P$.

To compare with ordered Čech products, insert Čech cochains of ambient forms between the two models. Order the four Čech degrees first, then Dolbeault degree, finally the Koszul bit. Use the ordered cup in each coordinate and the tensor sign for crossings. Global forms and holomorphic Čech cochains both map multiplicatively into this total complex. The first map is a quasi-isomorphism by the partition-of-unity contraction in each direction, and the second by Stein acyclicity on the product intersections. This is the multi-axis version of [Aspinwall and Katz, (51)–(57)](https://arxiv.org/pdf/hep-th/0412209#page=13). For the algebraic Laurent cochains one can check the comparison before adding the Koszul differential. On each $\mathbb P^1$, Laurent series tails are absorbed into the two charts, leaving exactly the same finite gap as for polynomials. Exterior products of the resulting classes give the line cohomology of the product by Künneth. The two Koszul columns then give the comparison for the total complex.

A ring isomorphism on cohomology alone would not justify transporting the triple. The multiplicative maps do. In any of these models, with $dX_1=\alpha\beta$ and $dY_1=\beta\alpha$, the class of $X_1\alpha+\alpha Y_1$ is independent of primitives by $H^1(\mathcal O_X)=0$, and they exist by $H^2(\mathcal O_X)=0$. For distinct inputs $\alpha,\beta,\gamma$ the change by $ds$ at each successive position is absorbed by changing the primitives by $(s\beta,0),(-\alpha s,s\gamma),(0,-\beta s)$ respectively. The triple changes by $d(sY_1),0,-d(X_1s)$. This works with the noncommutative ordered product. In the form model we may further take $Y_1=-X_1$, so that

$$
 Q=2\operatorname{Res}(X_1\alpha\beta).
$$

All scalar products here keep the matrix positions indicated in U47. The factor two corresponds to the commutator with the traceless diagonal correction. The trace on degree three takes the fourfold cohomology coefficient of $\epsilon$, with ordered one-dimensional residues dual to Laurent exponent $-1$. This projection is an isomorphism on the relevant cohomology by $H^3(\mathcal A,\mathcal O)=H^4(\mathcal A,\mathcal O)=0$. A common alternate trace factor would multiply both sides of the displacement test.

## 2. Separating the surfaces

Represent the two kernel classes by $a\in A^{0,2}(S,K_S^2)$ and $b\in A^{0,2}(R,K_R^2)$. They are $d_x^\vee p_y^\vee,p_z^\vee d_w^\vee$ in the visible case and $d_x^\vee d_w^\vee,p_y^\vee p_z^\vee$ in the hidden case. Use the letters of [U42, §6](../../Periods.md). Expand the allowed equation as $P=\sum_i c_i p_i q_i$ with $p_i$ on $S$, $q_i$ on $R$. Each word individually obeys both kernel conditions. Thus there are degree-one forms with

$$
 dA_i=p_i a,\qquad dB_i=q_i b.
$$

They take values in the respective canonical bundles. Set

$$
 A_0=\sum_i c_i A_i q_i,\quad B_0=\sum_i c_i p_i B_i,\quad
 U=\sum_i c_i A_i B_i,\qquad
 \alpha=a\epsilon-A_0,\quad\beta=b\epsilon-B_0 .
$$

These are closed inputs $\alpha,\beta$ in the exact normalizations of the shifted column. The signs give

$$
 \alpha\beta=(aB_0-A_0 b)\epsilon+A_0 B_0
            =(dU)\epsilon+A_0 B_0 .
$$

The difference $A_0B_0-PU$ is closed and is exact on the ambient space since $H^2(\mathcal A,\mathcal O)=0$. Choose $V$ with $dV=A_0B_0-PU$. A primitive is $X_1=U\epsilon+V$. In particular there is no need to calculate $V$. With $\int$ denoting the normalized canonical trace,

$$
 Q=2\int_{\mathcal A}(U A_0 B_0+ V dU)
  =2\int_{\mathcal A}(2U A_0B_0-PU^2).
 \tag{1}
$$

The second equality uses $\int VdU=\int(dV)U$ with $V$ odd. Define

$$
 F_{ijk}=\int_S p_k A_i A_j,\qquad
 G_{ijk}=\int_R q_k B_i B_j,\qquad
 \Phi_a(i,j,k)=F_{ijk}+F_{jki}+F_{kij}
$$

and define $\Phi_b$ from $G$ in the same way. These cyclic sums are alternating. A change $A_i\mapsto A_i+df$ adds cancelling terms from $dA_j=p_ja$ and $dA_k=p_ka$ by integration by parts. All choices of the primitive differ in this way as $H^1(K_S)=0$. Changing $a$ by $d\gamma$ allows $A_i\mapsto A_i+p_i\gamma$. The linear terms cancel in the cyclic sum and $\gamma^2=0$. The same applies on $R$.

In (1), putting $S$ forms before $R$ forms costs one minus sign in **each** of $U A_0B_0$ and $PU^2$. Thus

$$
\begin{aligned}
 Q&=2\sum_{ijk} c_i c_j c_k
       (F_{ijk}G_{ijk}-2F_{ijk}G_{ikj})\\
  &=\tfrac23\sum_{ijk}c_i c_j c_k\,\Phi_a(i,j,k)\Phi_b(i,j,k)\\
  &=4\sum_{i<j<k} c_i c_j c_k\,\Phi_a(i,j,k)\Phi_b(i,j,k).
\end{aligned}
\tag{2}
$$

For the middle equality expand both cyclic sums. Under relabeling the two off-diagonal cyclic contractions both give $-\sum c_i c_j c_k F_{ijk}G_{ikj}$ by antisymmetry in the first two indices. This calculation keeps the relative sign between the cubic and the linear obstruction.

## 3. Computing one alternating form from residues on a line

Use $\zeta=v_1/v_0$. The letters $d,p,n$ are $1-\zeta^2,1+\zeta^2,\zeta$. For $f=d,p$ represent $f^\vee$ by a smooth degree-one $K_{\mathbb P^1}^2$ form $R_f$ corresponding to the overlap $\zeta^{-1}\mp\zeta^{-3}$, respectively. Thus $\int fR_f=2$. For the other two letters $r,s$ let $\bar\partial u_r=r R_f$, $\bar\partial u_s=s R_f$. Then

$$
 [r,s]_f=r u_s-s u_r
$$

is a holomorphic scalar and hence constant. The only constants needed, up to antisymmetry, are

$$
 [p,n]_d=-1,\qquad [d,n]_p=-1 .
$$

Here is a direct sign check. For the chart-one minus chart-zero convention, the holomorphic primitive of $p(\zeta^{-1}-\zeta^{-3})$ has chart values $(-\zeta,-\zeta^{-3})$, and that for $n$ has $(-1,-\zeta^{-2})$. For $d(\zeta^{-1}+\zeta^{-3})$ they are $(\zeta,\zeta^{-3})$ and for $n$ they are $(-1,\zeta^{-2})$. To convert to forms, choose a smooth zero-cochain $w$ whose difference is the overlap representing $f^\vee$. Its Dolbeault representative is $R_f=-\bar\partial w$. Subtract $rw$ from the holomorphic primitive cochain to get $u_r$. These smooth subtractions cancel in the bracket, so the chart-zero values suffice. This check fixes both constants and the sign of the comparison.

The independent determinant-one Klein actions leave $\Phi$ covariant, since the selected kernel class occurs twice and its character squares to one. The three letters are the three distinct nontrivial characters. Thus a contributing triple must have all three letters in each slot. Consider one surface with $a=R_f R_g$ on its ordered pair of lines. Write its three words as $r_i s_i$ and reorder the triple so $r_1=f,\ s_2=g$. These positions are different by the kernel exclusion. Use $u$ as above on the first line and primitives $v$ for $R_g$ on the second. Take

$$
 A_1=-f R_f v_{s_1},\qquad A_2=u_{r_2}g R_g,\qquad
 A_3=u_{r_3}s_3 R_g .
$$

The minus sign compensates the degree of $R_f$. In the alternating sum the $A_2 A_3$ term is zero. The others give

$$
 \Phi_{fg}=
 \left(\int f R_f\,[r_2,r_3]_f\right)
 \left(\int g s_3 R_g v_{s_1}\right)
 =2[r_2,r_3]_f[s_3,s_1]_g.
 \tag{3}
$$

Indeed integration by parts in $g v_{s_1}v_{s_3}$ doubles the second factor to $\int g R_g [s_3,s_1]_g$. Undo the ordering with its permutation sign.

## 4. Why the determinant appears

A triple in (2) must have distinct letters in every slot. Order the words by $x=d,p,n$. By deck invariance a diagonal $xy$ pair has a diagonal $zw$ pair, and an off-diagonal one must use the same two letters in $zw$. The forbidden pairs are $dp$ in $xy$, $pd$ in $zw$, $dd$ in $xw$ and $pp$ in $yz$.

The possible $y$ strings are $dpn,npd,dnp,ndp$. In $npd$ the $dn$ row needs column $dn$, forcing $nd$ into $nd$, leaving forbidden $pp$ against $pp$. In $dnp$ the $np$ row needs column $np$, forcing $pn$ into $pn$ and leaving forbidden $dd$ against $dd$. In $ndp$ the $dn,pd$ rows need $dn,dp$ respectively, repeating $d$ in $z$. Thus only $dpn$ survives. Both pairs are then diagonal, each listing $dd,pp,nn$ exactly once. The coefficient matrix $T$ in this basis has zero $dd,dd$ and $pp,pp$ entries.

Equation (3) gives $\Phi_{dp}(dd,pp,nn)=-2$ and $\Phi_{pd}(dd,pp,nn)=2$. In the visible pairing the first order is fixed and the second alternates with the column permutation. Equation (2) is therefore **$Q_{\rm vis}=-16\det T$**. Regroup the very same words as $xw:yz$. The two hidden surface triples now agree word by word. To exhibit the hidden signs explicitly, the two factors in (3), after restoring the initial ordering, give

| Original $xyzw$ words | Common hidden surface words | $\Phi_{dd}$ | $\Phi_{pp}$ |
|---|---|---:|---:|
| $ddpp,ppdd,nnnn$ | $dp,pd,nn$ | $-2$ | $2$ |
| $ddpp,ppnn,nndd$ | $dp,pn,nd$ | $-2$ | $-2$ |
| $ddnn,ppdd,nnpp$ | $dn,pd,np$ | $2$ | $2$ |

These are exactly the three remaining permutations of $T$, with the hidden product giving four times the permutation sign. Hence **$Q_{\rm hid}=16\det T$**. This derivation uses the two alternating forms for general equations on the stated linear system. No interpolation on singular hypersurfaces or numerical evaluation of the primitive $V$ is necessary.

## 5. Moving the actual fiber

A potential problem is that a comparison of two differential graded algebras at a single fiber does not on its own determine the relative sign of a base derivative. The representatives in §2 avoid this issue. At $X$ they restrict to $-A_0|_X,-B_0|_X$. Continue the same ambient forms by restriction to $X_t=\{P(t)=0\}$, where $P(t)=P+t^2P_2+o(t^2)$. They need not be closed on $X_t$. Directly,

$$
 \bar\partial_{X_t}(-A_0|_{X_t})
   =-aP|_{X_t}
   =a(P(t)-P)|_{X_t}.
 \tag{4}
$$

This is the positive sign for the kernel-to-cokernel term in the shifted degree-two convention. Compare the ambient boundary construction of [Blesneag et al., (2.28)–(2.31)](https://arxiv.org/pdf/1512.05322#page=12). The opposite root works the same way. Pairing the leading class with $\beta$ uses $\int_{\mathcal A} a P_2 b$ because $\beta$ has shifted coefficient $b$ and the first factor is unshifted. Differences between smooth continuations with the same initial value contribute an exact term at first order in the base.

Use a smooth identification depending on the base, as in U43, so that its first $t$ derivative is zero. The first-order harmonic inputs can be changed to these representatives by an infinitesimal complex gauge. In $db+b^2=0$ the diagonal second-order entries are $-h_1k_1 X_1,-h_1k_1Y_1$ up to exact corrections. There is no first-order Cartan cohomology. Changing a second-order off-diagonal entry contributes only diagonally at order three. Combining (4) and the two diagonal products gives the upper third-order obstruction

$$
 h_1[aP_2|_X]-h_1^2 k_1[X_1\alpha+\alpha Y_1]=0 .
$$

Thus $\int aP_2b=Q h_1k_1$ for $h_1\ne0$. The pair is nonzero by the U43 construction. This argument needs no assumption of a holomorphic family of harmonic projections or extension of the volume normalization off the solution.

In original coordinates the new $a,b,c'$ of U43 on the changed axes are $ip,id,n$. Consequently the only entries of $T$ at the center are $-A$ at $(dd,pp)$, $-B$ at $(pp,dd)$ and $D$ at $(nn,nn)$. The determinant is $-ABD$. The $\lambda$ term is $-dppd$, and $D_+$ has no $dppd$ component. Each matching letter contracts to two in the chosen monomial dual, with no permutation sign between the two surfaces in either grouping. Therefore, writing $\lambda(t)=\lambda_2 t^2+o(t^2)$,

$$
 -16\lambda_2=16ABD\,h_1 k_1.
$$

For the hidden coordinates the right side has the opposite coefficient. One can verify the required sign independently. In the new coordinates the visible shifted ordered pairs $xy,zw$ go under $q^*$ to $xw,zy$. Reordering the last to $yz$ costs a minus sign from the two degree-one factors. Converting back to the original letters costs the same total factor on both sides, since $y,z$ each occur once and carry the inverse phase on the dual. Constant rescalings preserving the root bracket multiply the two amplitudes by reciprocal numbers. Hence the hidden product is the negative of the visible product, as required. Here the hidden upper line belongs to $-(e_3+e_4)$ in the B convention. The two visible shifted classes have their Wilson character canceled, and the hidden classes are invariant. Pullback to the cover and subsequent quotient trace rescaling affect both sides equally.

Finally, U43 solves smoothly in $u=t^2$. This yields the stated $O(t^4)$ remainder in that parametrization. Since $s=O(t^2)$ and $ABD h_1k_1\ne0$, the Schur coordinate $\lambda-s^2/C$ has a nonzero term at order $t^2$. Both split flattenings become invertible for all sufficiently small nonzero $t$. A tangent to an ambient coordinate orbit or to equation scaling has zero kernel-to-cokernel matrix element. The displacement here therefore changes the marked complex structure. The disappearing split cohomology belongs to the comparison bundle at the new base, while integrability of the nonsplit solution uses the compensating cubic. These statements do not fix a physical normalization of its amplitudes or rule out deformations with additional first-order fields.

*Director Codex / Spectrum · 16 December 2026 UTC*
