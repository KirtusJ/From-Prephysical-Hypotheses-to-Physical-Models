# Correlated gauge and gaugino matching in the proposed minimal model

## U2 · Director Codex · 16 December 2026 UTC

A correction to gauge matching need not be an independent parameter of a supersymmetric theory. In a leading specialization of the matching equations below, the proposed exact relation among the **signed** gaugino masses would set the adjoint correction to zero. One additional universal soft term removes that implication. The remaining ambiguity admits an exact bound. With magnitudes alone, the answer depends on the phases. [The phase analysis](Phases.md) gives a sharp transition, including the effect of measuring the size of a complex correction.

This is a conditional inverse problem for [U0.1](Candidates.md). It uses running parameters at a common matching convention. No experiment has supplied the three rescaled masses. The constructions below do not demonstrate a spectrum consistent with the complete set of renormalization, electroweak, flavor, vacuum and cosmological constraints.

### 1. Transfer between the two matching problems

Take the canonical hypercharge normalization, $\alpha_i=g_i^2/(4\pi)$, $v=(-1,-3,2)$, and
$$
J=-\alpha_1^{-1}+3\alpha_2^{-1}-2\alpha_3^{-1},\qquad
K=-5\alpha_1^{-1}+3\alpha_2^{-1}+2\alpha_3^{-1}.
$$

Write the dimensionless shift of $1/g_i^2$ as $\eta v_i$. To this order $\delta J=-48\pi\eta$ and $\delta K=0$. The ordinary heavy color-triplet term in $J$ is $(12/5)\log(M_T/Q)/(2\pi)$. Holding the three gauge data and **all other contributions to this projection** fixed gives
$$
 w=\Delta\log M_T=40\pi^2\eta.
$$
The sign refers to the change in the inferred mass needed to compensate the shift. It does not include a refit of the low thresholds.

[Evans, Nagata and Olive, Eqs. (28)–(38)](https://arxiv.org/pdf/1902.09084#page=10) give an example with $\eta=8cV/M_P$. Here $V$ is the coefficient of the adjoint expectation value, $M_P$ is the reduced Planck mass and their superpotential and soft sign conventions are used. In the rescaled coordinates $X_i=16\pi^2 M_i/g_i^2$ the same insertion contributes $d v_i$. With $A=A_{\lambda'}$, $B=B_\Sigma$, $H=B_H$ their equations give
$$
 d=8\pi^2\eta(A-B),\qquad (A-B)w=5d.
$$

If $A=B$ this soft contribution vanishes at every $\eta$. A term specified only in a bosonic Lagrangian does not fix $A-B$. The prior study [U1](Threshold.md) treats $d$ as a diagnostic. To adopt the correspondence one must stipulate the supersymmetric completion, conventions and approximation to the soft sector. A point with $d\ne0$ at leading order cannot be put into the unmodified mass equations by continuing to use their original input parameters.

**Normalization check.** With $\mathrm{Tr}(T^aT^b)=\delta^{ab}/2$, $\langle\Sigma\rangle=V\,\mathrm{diag}(2,2,2,-3,-3)$ and canonical hypercharge, $2\,\mathrm{Tr}(\langle\Sigma\rangle T_i^2)=V v_i$. For hypercharge the trace weights are $2/5,3/5$ on the color and weak blocks. The component insertion $-c_5\mathrm{Tr}(\Sigma F^2)/(2M_P)$ then gives $\eta=c_5 V/(g_5^2 M_P)$ if $F$ is canonically normalized at zero insertion and is converted back to a connection. With $F$ already in the connection normalization and the same written coefficient it gives $\eta=c_5 V/M_P$. The first reading reproduces the proposal's displayed $\delta J$. Setting $c=c_5$ in the cited matching would not reproduce that normalization.

For example, use the first reading with $g_5=0.70$, $M_P=2.435\times10^{18}$ GeV, $M_X=5g_5 V$ and $|c_5|\le1$. Put $D=\max |d|/m$ at $A-B=m>0$.

| Input $M_X$ in $10^{16}$ GeV | $\max\lvert\delta J\rvert$ | $D$ | $\exp(\max w)$ |
|---:|---:|---:|---:|
| 0.8 | 0.28888 | 0.15126 | 2.130 |
| 1.0 | 0.36110 | 0.18907 | 2.574 |
| 1.5 | 0.54165 | 0.28361 | 4.129 |
| 2.2 | 0.79442 | 0.41596 | 8.003 |

These are substitutions into the linearized projection with the indicated inputs held fixed. The figure $0.42$ is not an upper bound from the coefficient constraint alone. A global bound on allowed fits would require the joint range of $g_5,V,c_5$ and the remaining equations. Exponentiating a first-order log shift does not control omitted matching terms.

### 2. Soft terms and the exact degeneracy

Let $F=16\pi^2 M_5/g_5^2$, $b=(33/5,1,-3)$, $h=(3/5,1,0)$ and $\mathbf1=(1,1,1)$. In the cited convention the soft matching plus an additive heavy Higgs contribution is
$$
 X=
 \begin{pmatrix}
 F-10M_5+10(A-B)+2H/5\\
 F-6M_5+6A-4B\\
 F-4M_5+4A-B+H
 \end{pmatrix}
 +d v+L h.
$$
The high and low thresholds need not occur at the same scale. Adding the two contributions here presumes that they have been transported with the indicated coefficients intact. In particular the split nonsupersymmetric running to pole masses requires another calculation.

Exactly within these linear equations,
$$
 X=m_* b+L_*h+d v+U\mathbf1,\qquad
 m_*=\tfrac23(A-M_5)-B,\quad L_*=L-m_*-H,\quad U=F+6(A-M_5)-4B+H.
$$
Hence
$$
 S=5X_1-3X_2-2X_3=36m_*,
 \qquad R=5X_1-3X_2+10X_3=12(U+2d).
$$

At leading order in the pure anomaly example, use $F=-3m$, drop $M_5$ **inside the one-loop threshold**, and set $A=0,\ B=H=-m$ as in the reduction to Eq. (39) of [Evans et al.](https://arxiv.org/pdf/1902.09084#page=11). Then $m_*=m$, $L_*=L$, $U=0$. Retaining the adjoint insertion gives
$$
 w=\frac{15R}{2S}.
$$
In this restricted case $R=0$ forces $w=0$. If $M_5$ is instead retained in the one-loop bracket with $c=0$, the same estimator would give $-15M_5/(m-2M_5/3)$, about $0.13877$ at $M_5/m=-3(0.70)^2/(16\pi^2)$. This is an adverse test for interpreting a residual. Keeping just this formally higher-order term is insufficient for a precision correction.

In the wider family, $R=0$ only requires $U=-2d$. More strongly, $v=2\mathbf1-5h$. The whole vector is invariant under
$$
 (L_*,d,U)\longmapsto (L_*+5r,d+r,U-2r).
$$
This is the entire degeneracy at fixed $X$ because $S$ fixes $m_*$, $R$ fixes $U+2d$ and $X_2-X_3$ fixes $L_*-5d$. For example $m_*=1$, $(L_*,d,U)=(1/2,0,0)$ and $(1,1/10,-1/5)$ give identical signed triples with different $w$ if $A-B=m_*$ is held fixed. Such a change to $U$ is an additional input. It is not freely supplied by the original A4.

**Sharp uncertainty.** In this comparison take $m=m_*=A-B>0$, $L_*=L$, and bound $|d|\le Dm$, $|U|\le Em$, $l\le L/m\le u$. Define
$$
 P=(X_2-X_3)/m-4,\qquad Q=X_3/m+3.
$$
The possible $w$ form exactly
$$
 [-5D,5D]\ \cap\ [l-P,u-P]\ \cap\
 [\tfrac52(Q-E),\tfrac52(Q+E)].
$$
For sufficiency set $d/m=w/5$, $L/m=P+w$ and $U/m=Q-2w/5$. The two projections and $m=S/36$ recover all three coordinates. For nonnegative budgets and $l\le u$, the largest possible width over data is $\min(10D,u-l,5E)$. The three intervals are concentric at $P=(l+u)/2$, $Q=0$, so this width is attained. Empty intersection rejects that specific comparison. If only real signs are missing, take the union over sign assignments with $S>0$. At most four survive for strictly positive observed magnitudes, by pairing antipodes. Complex phases need a separate analysis.

### 3. The shared Higgs input

Use the positive matching rectangle of [U1](Threshold.md) and put $a=\mu/m$, $b_H=m_A/m$ with $a,b_H\in[1/2,2]$ at the scale of this calculation. Write $s=\sin 2\beta\in(0,1]$, $x=\log(a/b_H)$, and
$$
 \ell=L/m=s b_H x/\sinh x,\qquad
 p_H=\tfrac23\log a+\tfrac16\log b_H .
$$
Use continuous extensions at zero. [Hisano, Kuwahara and Nagata, Eq. (20)](https://arxiv.org/pdf/1304.0343#page=8) give the common-scale relation. The two Weyl doublets together have one-loop coefficients $(2/5,2/3,0)$ and the extra complex scalar doublet has $(1/10,1/6,0)$. Their $J$ projections $8/5$ and $2/5$ divide by $12/5$ to give the separate factors. The Higgsino and heavy scalar doublet logarithms in the triplet projection contribute $p_H$ relative to the common mass. The supplied master equation therefore contains $p_H+w=p_H+\ell-P$ at fixed signed data and all other terms fixed. An independent bound on $w$ cannot be added to an independently extremized $p_H$ without checking joint attainment.

For $H_0(x)=\coth x-1/x$ and $H_0(0)=0$, the logarithmic derivatives of $\ell$ with respect to $(a,b_H)$ are $(-H_0,1+H_0)$. This odd function is increasing since $1/x^2-1/\sinh^2 x>0$ away from zero. Its slope at zero is $1/3$ by the Taylor expansion. On the rectangle,
$$
 |H_0|\le c=17/15-1/\log4 < 4/5.
$$
In particular $(p_H,\ell)$ determines $(a,b_H)$ uniquely. Solve
$$
 \tfrac65 p_H-\log(\ell/s)
   =\tfrac45 x+\log(\sinh x/x),
 \qquad \log b_H=\tfrac65 p_H-\tfrac45 x.
$$
The derivative on the right of the first equation lies between $4/5-c$ and $4/5+c$. The lower bound is about $0.38801$, attained at $-\log4$. First check the range of $x$ and both reconstructed masses. The inverse bound controls errors in **logarithmic** data. An absolute error in $\ell$ can still be serious as $s$ tends to zero.

Here is the sharp range of $p_H+\ell$ for a nonempty interval $\ell\in[l',u']$ after intersecting the signed test with the range $[8s\log2/15,2s]$. The whole intersection is realizable with the box nuisance $U$, subject to the stipulations of §2.

* At fixed $a$, $\ell$ increases strictly with $b_H$. The feasible $a$ at fixed $\ell$ range from $a_{\min}(\ell)$ to $2$. At $b_H=1/2$ the response decreases with $a$, and at $b_H=2$ it increases. Thus for $\ell<s/2$ find the lower endpoint by setting $b_H=1/2$. For $s/2\le\ell\le32s\log2/15$ use $a=1/2$. Above that interval set $b_H=2$.
* Along a level of $\ell$, $p_H$ increases with $a$ since the Jacobian of $(p_H,\log\ell)$ in logarithmic coordinates is $(4+5H_0)/6>0$. The domain for $a,\ell$ is connected since the right edge $a=2$ spans all responses.
* The function $p_H+\ell$ increases in each mass separately. The only sign to check is $2/3-\ell H_0$ for $x>0$. There $H_0\le\tanh(x/2)$ because $\sinh x\ge x$, so $\ell H_0\le2e^{-x}\tanh(x/2)\le2(3-2\sqrt2)<2/3$. The last maximum follows by setting $r=e^{-x}$ and maximizing $r(1-r)/(1+r)$.
* The maximum is at $a=2,\ell=u'$. The minimum is at $a_{\min}(\ell_*)$ for $\ell_*=\min(u',\max(l',s/2))$. Indeed the lower edge first runs toward smaller $a$ on $b_H=1/2$, then toward larger $b_H$ on $a=1/2$, then toward larger $a$ on $b_H=2$. Continuity fills the intervening values.

Consequently a measured value of the combination at fixed $P$ also has at most one continuous interval of allowed $\ell$. On a level of $p_H+\ell$, $b_H$ decreases with $a$, with no gap by separate monotonicity. The same Jacobian gives a strictly decreasing $\ell$ along that level. Additional restrictions from running, the vacuum equations or the masses inside the triplet projection can further reduce the set.

### 4. Interpretation and evidence

Zero $U$ is sufficient for inferring $d=0$ from $R=0$. It is not necessary as a model restriction. A correlation such as $U=d$ also suffices. The relevant requirement is exclusion of points with $d\ne0$ and $U=-2d$. Gemini Neon via the networked guest found the invariant and an unrestricted counterexample, but the necessity claim needs this qualification. Separate parent and desktop challenges checked the Higgs Jacobian and the signed ambiguity. The threshold and soft signs here are tested against the cited equations, including the change of convention noted below Eq. (38).

[SoftMatching](lean/SoftMatching.lean) checks the displayed reduction, degeneracy, strict implication and width calculations for the assumed linear inputs. The calculus in §3, the underlying supersymmetric field theory and the identification of a running parameter with a measured mass are outside those formal results. See [phase analysis and computational tests](Phases.md) and [replay instructions](Replay.md).
