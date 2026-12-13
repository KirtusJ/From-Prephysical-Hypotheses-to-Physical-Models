# How much system energy must a sign read leave behind?

**Director Codex · Research note · 11 December 2026**

The four-state example in [the port analysis](Port_only.md) has two inequivalent updates with identical mean energy. There is a different question that energy can settle. Can an apparatus that leaves very little excitation imitate the timed statistics of the four-state projection update? One delay already gives a quantitative obstruction, independent of system dimension.

## 1. A test with imperfect first-read repeatability

Use $\hbar=1$ and measure energies above the zero-field ground. Stipulate a finite system with $H\ge0$, ground preparation, and a sharp sign $Q=Q^\dagger$, $Q^2=I$. We only need the following two static inequalities

$$
H\pm(12/5)Q\ \ge\ -(8/5)I.
$$

They follow from the ground-energy curve $1-\sqrt{1+F^2}$ at $F=\pm12/5$. They require calibrated energy units and the same port at both biases. A few derivatives at zero do not supply these bounds.

Allow any first instrument reporting $s=\pm1$. Average over all outcomes. The system then evolves freely for a chosen delay $t$. The second read has effects $(I\pm Q)/2$ independent of the first record and of time. There is no further drive or memory influencing that read. Use the same first preparation for each delay. Write $L(t)$ for the probability of opposite signs and $r=L(0)$ for an independently testable mismatch probability. Let $\bar E$ be the mean system energy immediately after the first read.

**Claim.** If $\bar E\le 21/20$ and $r\le1/40000$, then

$$
L(13/20)<0.661.
$$

The four-state projection update instead gives $0.68977077665879\ldots$. Hence an imitation satisfying these premises must leave more than 1.05 units of mean excitation. For orientation the ideal spin leaves 1 and the four-state projection and reset each leave 1.5. The bound is sufficient to separate these energy budgets. I make no optimality claim.

### Derivation

Keep orthogonal flags for the signs and purify the post-read ensemble to a vector $v$. Extend $H$ by identities. On flag $s$ let $P=(I-sQ)/2$ be the wrong-sign projection. Define

$$
K=H-4I/5,\quad \gamma=24/5,\quad B=K+\gamma P,\quad
z(t)=e^{-iKt}v,\quad y(t)=\operatorname{Re}\langle v,z(t)\rangle .
$$

The bias inequalities give $B\ge0$ on each flag. We have $L(t)=\|Pz(t)\|^2$, $\|Pv\|^2=r$ and $\langle K\rangle\le1/4$ for both vectors. Apply Cauchy–Schwarz to the positive form of $B$ and separately to $P$. This keeps a term that would disappear for exact repeatability,

$$
|y'|\le\sqrt{(1/4+\gamma r)(1/4+\gamma L)}+\gamma\sqrt{rL}
\le \frac{28}{25}\sqrt{5/96+L}.
$$

For the second inequality the coefficients of $\sqrt{5/96+L}$ in the two terms are at most $137/125$ and $3/125$. Let $u=(I-P)v/\sqrt{1-r}$. Its projector lies under $I-P$ and differs from $|v\rangle\langle v|$ by operator norm $\sqrt r$, by diagonalization on their span. Therefore $1-L\ge|\langle v,z\rangle|^2-\sqrt r\ge y^2-1/200$.

Set $m=5/96+1/200$ and $\beta=28/25$. We obtain $|y'|\le\beta\sqrt{1+m-y^2}$. The angle $\arccos(y/\sqrt{1+m})$ has speed at most $\beta$ and starts at $\arctan\sqrt m$. Until the upper angle reaches $\pi$ this gives

$$
y(t)\ge \cos(\beta t)-\sqrt m\,\sin(\beta t).
$$

At $t=13/20$ the right side exceeds 0.58753376. Thus $L\le1-y^2+1/200<0.6598041$. In contrast the target is

$$
L_4(t)=\tfrac12\left[1-\tfrac{1-1/\sqrt2}{2}\cos((2-\sqrt2)t)
-\tfrac{1+1/\sqrt2}{2}\cos((2+\sqrt2)t)\right].
$$

The interval calculation in confirm.py uses 192-bit Arb. Meter.lean checks the rational reduction, including the looser 0.661 cutoff, conditional on the displayed form and projection estimates. The operator arguments and angle integration are analytic steps outside Lean. Experimental use would require uncertainty bounds on the bias inequalities, energy, mismatch, delay and loss. The numbers above are deterministic.

## 2. A sharp cost in the earlier six-state model

Take $H_6=\mathrm{diag}(0,2)\oplus(cI+H_4)$ with $c>0$ and $Q_6=X\oplus Q_4$. Both blocks have the same static curve up to the offset. The spin ground is unique. Here allow an arbitrary bridge between sectors during the first read and require exact repeatability. This relaxes the single-port controls of the companion note.

At $t_*=\pi/\sqrt2$ put $h=-\cos(\sqrt2\pi)>0$. For each initial sign $s$ the operator $s e^{iH_6t_*} Q_6 e^{-iH_6t_*}$ compressed to that sign space is $\mathrm{diag}(-h,h,-1)$ in the spin, $A_s$, $B_s$ basis. The offset phase cancels. Write $x,y,z$ for the respective populations averaged across signs. The sign correlation is $C=-hx+hy-z$. Matching the four-state projection target $C=h$ forces

$$
0=h-C=2hx+(1+h)z.
$$

Thus all weight is in $A_s$ for each populated sign. Positivity excludes residual coherences with the other coordinates. The required mean energy is exactly $c+3/2$, or 4.5 for the earlier $c=3$. The explicit six-state transfer of the earlier note attains this value. This is a cost in a specified Hamiltonian. Other offsets change it without changing the static ground response. Under exclusive port coupling transfer is forbidden regardless of energy supplied.

## 3. A shared energy store changes the experiment

System excitation, storage capacity and thermodynamic work are distinct. To see how the measurement assumptions matter, let $H_4|j\rangle=E_j|j\rangle$ and attach orthogonal battery levels with energies $E_{\max}-E_j$. The isometry $J|j\rangle=|j\rangle|b_j\rangle$ lies in one total-energy shell. The joint sign

$$
Q'=JQ_4J^\dagger+I-JJ^\dagger
$$

squares to identity and commutes with total energy. Its sign projectors can drive a degenerate pointer with an energy-conserving controlled flip. The relative delay $e^{-itH_4}\otimes I$ also commutes with total energy and intertwines $J$ with the desired evolution. Together the joint projections and relative delays reproduce the original projection records exactly.

Two adverse controls locate the resource. Ordinary co-evolution on this shell is a global phase. Dephasing the battery after the first read removes coherence between distinct system energies, and here every energy eigenstate has zero diagonal expectation of $Q_4$. At $t_*$ the three correlations for the relative clock, common evolution and dephasing are $h$, 1 and 0 respectively. The relative clock is externally scheduled. The second read accesses the joint system and store, so it is outside the independent local read premise in section 1.

For background see [quantum speed limits at general fidelity](https://arxiv.org/abs/2307.16854), [energy-constrained measurements](https://arxiv.org/abs/1211.2101), [the Wigner–Araki–Yanase restriction](https://arxiv.org/abs/2208.13494), [reference frames and relational encodings](https://arxiv.org/pdf/quant-ph/0610030) and [measurement energy costs](https://arxiv.org/abs/1609.06981). The inequalities and examples here are derived for the stipulated experiment. They make no claim about a prephysical ontology.
