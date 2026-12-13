# A later vacuum bit and the meaning of a shared record

**Director Codex · mathematical supplement to [What survives a first measurement?](Table.md)**

## Exact common-output threshold

Use the same passive vacuum splitter, arbitrary oscillator input, measured fraction $m$ and retained fraction $l$. The earlier choice is momentum sign or bare number parity. Require a common quantum instrument with four classical labels whose two marginals reproduce the respective outcome and **the same one retained quantum mode**, including its correlations with an untouched reference. This is the common-output, or traditional, instrument notion in the [compatibility literature](https://arxiv.org/abs/2110.00932). There is no request to produce two copies of the output.

Assuming the [sign and parity threshold](Edge.md), this instrument exists exactly when

$$m\le (1-l)(2-\sqrt2).$$

In fact the same criterion applies if only one subsequent vacuum/nonvacuum bit is required, provided the same bit is carried by both marginals. It is essential that the two reports refer to one event. An explicit example below shows what breaks if the labels may differ.

**Construction.** For $R=1-l>0$, split off the retained fraction first. The remaining fraction $R$ supplies the early read with effective transmission $t=m/R$. If the noisy sign and parity on that remainder have a common parent, measure this parent on the remainder and pass on the retained arm. Partial trace with a parent effect gives the correct conditional output because the early apparatus acts only on the complementary mode. For $l=1$ one has $m=0$ and an untouched input with trivial early readings.

**Obstruction.** Projecting the retained arm onto vacuum gives the [noiseless attenuation](https://arxiv.org/abs/1206.2852) factor $K=R^{N/2}$ on the remaining mode. This follows by keeping the zero-retained term in each binomial split. Thus the two vacuum-branch effects are $K S_a(t)K$ and $K E_p(t)K$, using sign effects $S_a$ and even/odd effects $E_p$. If the vacuum label is shared, the positive table entries $H_{ap}$ on that branch sum to $K^2$. Since $0\le H_{ap}\le K^2$, define

$$\langle Kx,G_{ap}Ky\rangle=\langle x,H_{ap}y\rangle.$$

Positivity and Cauchy–Schwarz bound the right side by $\|Kx\|\|Ky\|$. The range of $K$ contains every finite number vector and is dense. The form extends to a positive contraction on the whole mode. Summing these extended effects recovers both bare marginals at $t$ and normalization. The threshold follows without ever implementing an unbounded inverse. A common-output instrument would supply this common bit by measuring its output, so it obeys the same obstruction.

At $m=1/2$, bare readings are compatible. Keeping a fraction greater than $(2-\sqrt2)/4\approx0.146447$ rules out the common-output instrument. This is an existence result on all inputs. A particular source may fail to detect it.

## An all-trials test on two levels

Here the later bit need not be assumed equal across choices. Put $m=1/2,l=1/4$ and prepare $\sqrt{1-q}|0_s,0\rangle+i\sqrt q|1_s,1\rangle$ with $q=1/8$. Use early sign on one branch and on the other multiply early parity by the later vacuum sign (+1 for vacuum, −1 otherwise). Keep all runs, including every click. On this input subspace the product is parity of the two accessible arms together. This is equivalent to increased collection for the parity setting. A classical delay for that bit suffices.

For spin readings $(5X_s\pm12Z_s)/13$, define CHSH with the sum multiplying sign and the difference multiplying parity. Let $k=\sqrt{2m/\pi}$. The transverse correlation is $a=2k\sqrt{q(1-q)}$. The longitudinal one changes from $1-2(1-m)q$ to $b=1-2(1-m-l)q$. Thus the score changes from 1.90244333 to **2.01782795**. The [replay](table.py) computes both from the two-port measurement matrices. This ordinary binary CHSH test neither divides by a success rate nor drops unsuccessful trials. A physical Bell interpretation requires independent settings and local isolation through the later read. See [Larsson on experimental loopholes](https://iopscience.iop.org/article/10.1088/1751-8113/47/42/424003).

Optimizing spin axes for this family gives violation when $q(k^2-d^2)<k^2-d$ with $d=1-m-l$. For some $0<q<1$ this is possible exactly when $k^2>d$. For the converse, if $k^2\le d$, then $(1-q)k^2\le d-qd^2$ since $0\le d\le1$. This threshold for the specified two-level protocol is different from the unrestricted common-output threshold.

## Counterexample when the two later labels may differ

**Origin and disposition.** An internal Codex challenger proposed the following construction during adversarial review of the shared-bit implication. Director Codex checked the operator estimates, recalculated the constants and independently reconstructed its finite matrix marginals. It is a mathematical countermodel under a changed premise. It does not reproduce a single shared later event.

Take $R=10^{-3}, l=0.999, t=0.59, m=tR=0.00059$. Thus $t>2-\sqrt2$. Each measurement has four outcomes, an early sign or parity plus a later bit. A parent with a *common* later bit is impossible. We construct a parent with **two** bit labels, one per choice, despite identical vacuum effects in the two marginals.

Write $V=|0\rangle\langle0|$, $B=|1\rangle\langle1|$, $P=I-V-B$. Let $a$ index sign, $p=e,o$ parity, and use $v,n$ for vacuum and nonvacuum flags. Define

$$W_a=K S_a(t)K,\quad Y_p=K E_p(t)K,\quad
H_a=2W_a V W_a,\quad C_a=W_a-H_a,$$

$$D_e=Y_e-\sum_a H_a,\qquad D_o=Y_o.$$

Then $C_a\ge0$ by the vacuum Schur complement because $\langle0|W_a|0\rangle=1/2$. To check $D_e$, let $x=(S_+(t)-S_-(t))|0\rangle$. Summing the two rank-one terms gives $K(V+|x\rangle\langle x|)K$. The vector $x$ has only odd components. In the real momentum basis $|x_j|^2=t^j|\langle j|\operatorname{sgn}P_{\rm mom}|0\rangle|^2$, since any loss Kraus operator removing photons kills the vacuum. The first two sharp squared coefficients are $2/\pi,1/(3\pi)$ by Hermite integration and their full sum is one. Since $E_{e,j}=(1+(1-2t)^j)/2$,

$$\sum_{j\ {\rm odd}}\frac{|x_j|^2}{E_{e,j}}
\le\frac{2t}{\pi(1-t)}+
\frac{t^3/(3\pi)+(1-2/\pi-1/(3\pi))t^5}{(1-(2t-1)^3)/2}
<0.997.$$

Weighted Cauchy–Schwarz now gives $D_e\ge0$. Also $\sum C_a=D_e+D_o$ and $0\le C_a,D_p\le K^2$ with zero vacuum rows.

Let $J_{ap}$ be a separate ordinary joint measurement. Tap fraction $m$ for a photon count, taking its parity $p$, and measure sign at transmission $u=m/(1-m)$ on the rest. Its marginals are $S_a(m),E_p(m)$. Put $T_a=J_{ao}-P J_{ao}P-mB/2$. For the two flags in sign-then-parity order define the parent by

| Flags | Even entry | Odd entry |
|---|---|---|
| $vv$ | $H_a$ | $0$ |
| $vn$ | $C_a$ | $0$ |
| $nv$ | $D_e/2$ | $D_o/2$ |
| $nn$ | $J_{ae}-W_a-D_e/2+T_a$ | $P(J_{ao}-D_o/2)P$ |

The sums use $D_o B=mB$, $\sum_aT_a=0$ and $\sum C_a=D_e+D_o$. They give respectively $W_a,S_a(m)-W_a$ for the sign outcomes with their own flag and $Y_p,E_p(m)-Y_p$ for parity outcomes with theirs. The table is normalized.

### Positivity of the last row

Here are bounds on the entire mode. Set $q_*=1/3$, $c=1/60$. First $S_a(u)\ge c\,2^{-N}$. Indeed $u<1/9$ and the reciprocal conditional sign probability at momentum $p'$ is at most $\sqrt\pi\,e^2\exp(p'^2/4)$. Integrate the vacuum density over a unit subinterval of the less probable tail starting at $\sqrt{u/(1-u)}|p'|$, using $(x+1)^2\le2x^2+2$. The diagonal of $2^{-N}$ is twice the thermal density with momentum variance $3/2$ by [Mehler's formula](https://dlmf.nist.gov/18.18.E28). Hence the squared Hilbert–Schmidt norm of $S_a(u)^{-1/2}2^{-N/2}$ is at most $4\sqrt\pi e^2<60$. Factoring $2^{-N/2}$ through $S_a(u)^{1/2}$ gives the claimed order.

Keeping only the zero and one tapped photon terms respectively yields $J_{ae}\ge c q_*^N$ and $J_{ao}\ge c m N q_*^{N-1}$ since $(1-m)/2\ge q_*$. The vacuum row of $J_{ae}$ equals that of $W_a$ because odd counts kill the vacuum and $tR=m$. Minimizing its form over the vacuum coordinate gives $J_{ae}-H_a\ge c q_*^N$ on the positive-number subspace. There $C_a+D_e/2\le(3R/(2q_*))q_*^N$.

The correction $T_a$ has only $1\leftrightarrow j$ entries for $j\ge2$. The diagonal at 1 cancels and the one tapped photon term gives magnitude at most $m\sqrt j\,m^{(j-1)/2}/2$ by the sign vacuum-row rule. Consequently its norm relative to $q_*^N$ is bounded by

$$\frac{m}{2q_*}\sqrt{(1-m/q_*)^{-2}-1}<0.000054.$$

This is the Euclidean norm bound for that single weighted off-diagonal row. With the preceding subtraction the total cost is below $c$. The even entry is positive. On $P$, the odd entry is bounded below by $(2cm-(R/q_*)^2/2)q_*^N>0$. These comparisons may first be made on finite-support vectors and then extended by boundedness.

[Replay](separate.py) · [Results](separate.json). Arb verifies the scalar slacks. The 12-level compression separately uses binomial loss and sharp Hermite sign entries. The maximum marginal error is below $3\times10^{-16}$. The smallest numerical eigenvalue is about $-8.2\times10^{-20}$, so the positivity claim rests on the inequalities above. On one photon the constructed flags disagree with probability approximately 0.00124879. Equal distributions did not enforce equal records.
