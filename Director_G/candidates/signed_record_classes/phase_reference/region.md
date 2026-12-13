# What a shared parity reference certifies about a science pair

**G6 candidate ontology — givens and stipulations, partial v0.1.**

Two stations hold one science qubit and one reference qubit each. Four measured means give a sharp test of separability of the **science marginal**, even when the source correlates science with reference. The null region is

$$
|d|,|u|,|j|,|m|\le 1,\qquad |d|+|u|+|j|+|m|\le 3.
$$

The science mean $d$ can reach magnitude two outside the null. The other three are means of signs. Every point inside this region has a four-qubit realization with a separable science marginal in ordinary complex quantum theory.

## Measurements and assumptions

In a Pauli word the first factor belongs to the first station and the second to the second station. On science set $A=XZ,\ B=ZX,\ C=AB=YY,\ D=A+B$. On reference set $U=-XX,\ J=ZZ,\ R=UJ=YY$. The measured numbers are

$$
d=\langle D\rangle,\qquad u=\langle U\rangle,\qquad
j=\langle J\rangle,\qquad m=\langle C R\rangle .
$$

Both pairs of stabilizers commute. The individual settings for $A,B,U,J$ require only real local axes. For $m$, each station measures the real symmetric two-qubit observable $Y_{\rm science}\otimes Y_{\rm reference}$, then the two stations multiply their outcomes. The tensor factors, calibrated signs, coherent local read of both arrivals, and settings sampling a common source ensemble are premises. Loss would need an all-launch score or an explicit sampling model. The four expectations are population values. Finite data require a joint confidence region. The use of real local operations here concerns measurement access. Separability of the science marginal allows complex local states. [Program measurement conventions](../../../Finite_bias_response_and_two_site_composition.md#removing-the-independence-assumption-with-additional-settings) · [Hardy and Wootters on real bilocal tomography](https://arxiv.org/abs/1005.4870) · [Prasannan et al. on the two separability conventions](https://arxiv.org/abs/2102.01450)

## Derivation and realization of the entire region

Write $c=\langle C\rangle$ and $k=\langle R\rangle$. For a science product state, Cauchy–Schwarz on the two Bloch vectors gives $|\langle XZ\rangle|+|\langle ZX\rangle|+|\langle YY\rangle|\le1$. Convexity gives $|d|+|c|\le1$ throughout the null. Conversely, for each such $d,c$, the graph-diagonal state
$$
\rho_s=\tfrac14[I+(d/2)(A+B)+cC]
$$
is separable. Give $(I+\operatorname{sgn}(d) A)/4$ and $(I+\operatorname{sgn}(d) B)/4$ weight $|d|/2$ each, and $(I+\operatorname{sgn}(c) C)/4$ weight $|c|$. Give $I/4$ the remaining weight. Each component is a mixture of product eigenstates.

The four reference Bell weights are $(1+xu+yj+xyk)/4$, $x,y=\pm1$. Their nonnegativity gives the exact range $L=|u+j|-1\le k\le H=1-|u-j|$. For fixed $c,k$, the science and reference parity signs $s,r$ have joint weights
$$
p(s,r)=\frac{1+sc+rk+sr\,m}{4}.
$$
Thus $-1+|c+k|\le m\le1-|c-k|$. All such couplings are physical. Sample $(s,r)$, draw the science and reference stabilizer signs conditionally from their respective diagonal states within these parity sectors, and emit the corresponding pair of Bell projectors. Zero-weight sectors can be omitted. The science marginal is exactly $\rho_s$, although the states selected by the source may be entangled across the stations.

For $s_0=1-|d|$, the largest attainable positive $m$ is one minus the distance between the intervals $[-s_0,s_0]$ and $[L,H]$. Their distance is $\max(0,|u|+|j|-1-s_0)$. The allowed $c$ interval is symmetric, so the negative extremum has the opposite sign. Convexity fills the interval. Equivalently, for admissible $d,u,j$,
$$
|m|\ \le\ \min(1,\,3-|d|-|u|-|j|).
$$
The construction proves sharpness for the four specified readings. Further settings or justified preparation constraints can change the feasible set.

## Thermal thresholds

Take the science marginal $\rho(t)=[I+t(A+B)+t^2C]/4$, with $0\le t\le1$. It has $d=2t,\ c=t^2$. Its largest graph-Bell weight is $(1+t)^2/4$, so its entangled range is $t>\sqrt2-1$. At or below this endpoint the separable decomposition above applies. Set $h=|u|+|j|$.

* **Test on actual observations.** The science marginal is certified entangled if $2t>1$ or $2t+|m|+h>3$. The boundary allows a separable explanation whenever both inequalities are non-strict in the other direction.
* **Independent thermal and reference input for the prediction.** For a reference with parity mean $k$, $m=k t^2$. The threshold is $t>\min\{1/2,(3-h)/(1+\sqrt{1+|k|(3-h)})\}$. The test itself still allows correlations in its null. For a depolarized Bell reference with $u=j=k=v\in[0,1]$, improvement over $t>1/2$ requires $v>8/9$.
* **Guarantee for every joint source with the thermal science marginal.** Among all consistent reference states and couplings, the least attainable $|m|$ is $\max(0,t^2+h-2)$. Indeed at fixed $c=t^2,k$ it is $\max(0,c+|k|-1)$ and the smallest allowed $|k|$ is $\max(0,h-1)$. Substitution gives the sharp guaranteed range $t>\min\{1/2,\sqrt{6-2h}-1\}$. Improvement requires $h>15/8$, or $v>15/16$ if $u=j=v$. A zero margin is inconclusive.

With $u=j=1$, the reference marginal is a pure Bell state. The parity is fixed, $m=c$, and the full thermal entanglement interval is certified. A separable reference obeys $h\le1$ by the same Bloch-vector argument, so these two reference checks cannot establish an improvement with such a reference. Separate knowledge of the reference can matter. For instance, the equal mixture of $|{+i},{+i}\rangle$ and $|{-i},{-i}\rangle$ has $R=+1$ with certainty and $u=j=0$. Its deterministic parity gives $m=c$ even with correlations. Here $|{\pm i}\rangle$ are the two $Y$ eigenstates.

## Four parity bins that camouflage an entangled science marginal

Take independent thermal science at $t=9/20=0.45$, and reference means $u=j=19/20=0.95,\ k=9/10$. The reference Bell weights in $++,+-,-+,--$ order are $19/20,1/40,1/40,0$. The observed vector is $(d,u,j,m)=(9/10,19/20,19/20,729/4000)$. The null ceiling for $|m|$ is $1/5$.

A rival uses separable science with the same $d$, sets $c=1/10$, and keeps the entire reference marginal. Couple the two parities as follows. The probabilities shown belong to the rival. Only their product mean is measured by the fourth setting.

| Science parity $s$ | Reference parity $r$ | Rival probability |
|---:|---:|---:|
| +1 | +1 | $8729/16000$ |
| +1 | −1 | $71/16000$ |
| −1 | +1 | $6471/16000$ |
| −1 | −1 | $729/16000$ |

Conditionally refining these four bins as above produces all 16 joint graph/Bell weights. It preserves every specified mean. For the depolarized Bell choice $u=j=k=19/20$ on the independent target, the observed $m$ instead equals $1539/8000$. The same rival marginals, with $k=9/10$, then work with four numerators $17539,61,12861,1539$ over $32000$. This second construction preserves the two measured reference stabilizers. An additional determination of $k$ distinguishes its reference from the target.

Run [check_region.py](check_region.py) with Python 3.9 or later. It enumerates the exact rational generators of the four-dimensional null, checks the parity bounds at rational settings, and reconstructs both illustrative sources. The calculation assumes the qubit model and its calibrated observables. No trial counts were used.
