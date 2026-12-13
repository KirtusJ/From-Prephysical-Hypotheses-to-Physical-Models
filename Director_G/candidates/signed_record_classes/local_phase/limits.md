# Audit of the fixed-generator timing claims

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Definitions and finite-error proof](timing.md) · [Continuous rational certificates](ratio.md) · [Checks](limits_check.py)

Neon independently derived the exact obstruction, characterized which generators can approach the endpoint and proposed sharp leading constants for the time cost. I recover those three results below in the parity coordinates of the earlier calculation. The qualifications on averaging, calibration and finite angular grids matter.

## What can approach the endpoint?

Use the blank input and

$$
G=aX_AJ_T+bX_BJ_T+cJ_AX_T+eJ_BX_T,\qquad
\Omega=\sqrt{a^2+b^2+c^2+e^2}.
$$

**For one fixed generator**, a sequence of read-time laws can give $d\to1/2$ and $\ell\to0$ precisely when $c=e=0$, $ab\ne0$ and $b/a$ is irrational. This is about approach. [No distribution on finite times reaches the endpoint](timing.md#why-the-endpoint-is-missing).

For necessity choose a subsequence and one signed hidden word whose mean tends to one. Exchange $A,B$ as needed. For $H_A$ the even-block matrix from $(00,11)$ to $(10,01)$ is $C=aI+bX+cZ+eJ$ and for the negative word it is $-C$. The [two-frame formula](timing.md#two-rotations-share-a-time) forces the frames to agree, so $C$ is symmetric and $e=0$. The two angles concentrate at quadratures with each cosine and sine equal up to errors tending to zero. Their relative signs leave two possibilities. With equal signs the effective map on the initial two columns is identity up to the common factor. With opposite signs it is the reflection

$$
\pm(bX+cZ)/\sqrt{b^2+c^2}
$$

up to that factor. In the degenerate case $b=c=0$ only equal signs occur.

The two limiting decoded $B$ states from the first column are consequently $|0\rangle$ and the line through $c|0\rangle+b|1\rangle$. The second column yields the orthogonal line in each case before the odd-sector conjugation, hence the same decoded state afterward by the [decoder calculation](copies.md#why-a-missing-global-sign-leaves-a-repeated-clue). Zero proper clue requires a fully mixed decoded average. This forces orthogonal lines with equal weights, so $c=0$ and $b\ne0$. For $a=0$ the first hidden word vanishes. Rational ratios have a closed periodic orbit, whose compact convex hull cannot approach a missing endpoint. This proves necessity including zero rates.

For sufficiency take absolute rates, since signs merely change the corresponding hidden means. In the [commuting formula](timing.md#two-simple-frequencies) choose $2|a|t$ equal to $\pi/2$ and $3\pi/2$ modulo $2\pi$ respectively. At those two progressions the second phases are dense by [irrational rotation](https://pagine.dm.unipi.it/bonanno/Compiti/SistDin-note.pdf#page=12). Choose their cosines $u$ and $-v$ arbitrarily close to $1$ and $-1$. With weights $v/(u+v)$ and $u/(u+v)$ the local terms vanish exactly and $d=uv/(u+v)\to1/2$.

## Time cost at small error

Let $\epsilon=1/2-d>0$ with $\ell=0$. Across generators and read laws with nonnegative times, the sharp asymptotic lower bounds are

$$
\liminf_{\epsilon\to0}\Omega t_{\max}\sqrt\epsilon\ \ge\ \frac{\pi^2}{16},
\qquad
\liminf_{\epsilon\to0}\Omega\,\mathbb E[t]\sqrt\epsilon\ \ge\ \frac{\pi^2}{16\sqrt2}.
$$

These use the root mean square singular value on the full space. [The finite-error inequality](timing.md) uses the operator norm. A leading asymptotic constant alone cannot be inserted into a finite-error instrument specification.

**Independent derivation.** Take the word with signed mean $1-2\epsilon$. In the signed singular frame representation the phase vector is $v(t)=t(\lambda_1,\lambda_2)$ of length $\sqrt2\,\Omega t$. Write $v(t)=m(t)+\delta(t)$ with $m_i=\pi(1+4j_i)/4$ the nearest signed quadrature for that word. Then $\mathbb E\sum_i\sin^2\delta_i\le2\epsilon$. On the set where this sum is at most $\sqrt\epsilon$, the squared phase error $r^2=\|\delta\|^2$ is at most $(1+O(\sqrt\epsilon))\sum_i\sin^2\delta_i$. The omitted mass is $O(\sqrt\epsilon)$.

Separate this set by the parity of $j_1-j_2$. Each class has mass $1/2+O(\sqrt\epsilon)$. To see this, first round all angles and align the frames as in the [finite bound](timing.md#cost-of-approximate-alignment). The average state changes in trace distance by $O(\sqrt\epsilon)$, since the chord inequality controls the mean squared angle error and the frame discrepancy is at most $\sqrt{2\epsilon}$ on the columns. Within each class the rounded preparation is fixed and has a proper clue of $1/2$. A class with weight $p>1/2$ would leave distance at least $p-1/2$ on its witnessing part by the reverse triangle inequality. Removing the omitted mass changes weights by only $O(\sqrt\epsilon)$.

Sample independently from the two normalized classes. The determinant of their quadrature indices is $4$ modulo eight, whereas the two true phase vectors are collinear. Thus for every such pair

$$
\pi^2/4\le\sqrt2\,\Omega(t_+r_-+t_-r_+)+r_+r_- .
$$

Average and write bars for conditional means. Jensen gives $\bar r_+^2+\bar r_-^2\le(4+o(1))\epsilon$. For the maximum time use $\bar r_++\bar r_-\le(2\sqrt2+o(1))\sqrt\epsilon$. For the mean use $\max\bar r_\pm\le(2+o(1))\sqrt\epsilon$ and $\bar t_++\bar t_-\le(2+o(1))\mathbb E[t]$. The stated constants follow. The same argument works for vanishing local clues if $\epsilon$ is defined as half the **deficit of the chosen hidden word**, with masses $1/2+o(1)$. One must then keep that definition separate from $1/2-d$.

**Sharpness.** Use $G=P+rR$ with the [two commuting arrows](timing.md#two-simple-frequencies).

- For the horizon choose integers $m=10L,\ k=m(2L-1),\ j=k+L$, and $r=(8m+2)/(4(k+j))$. The determinant $(4k+1)(2m+1)-2m(4j-1)=1$. With equal weights at $(4k+1)\pi/4,(4j-1)\pi/4$, the slow angles differ from $2m\pi,(2m+1)\pi$ by $\pm\pi/[4(k+j)]$. Thus $\ell=0$ and $\epsilon=\sin^2(\pi/[8(k+j)])$. As $L$ grows, $j/k\to1,\ r\to0$, yielding $\pi^2/16$. At $L=100$ the stable half-angle calculation gives **0.61701223909**. Subtracting two values near $1/2$ loses precision here.
- For the mean choose $D=4k-1,\ r=2/D$ and times $\pi/4,D\pi/4$. Let $c_0=\cos(\pi/D)$. Weights $1/(1+c_0),c_0/(1+c_0)$ give $\ell=0$ and $\epsilon=\sin^2(\pi/(2D))/(1+c_0)$. The mean time is asymptotic to $D\pi/8$, giving $\pi^2/(16\sqrt2)$.

These two optimizing sequences change the generator. A [single irrational generator](timing.md#one-fixed-generator-for-all-accuracies) achieves the same order. The leading constants above are uniform lower limits, with separate families attaining them.

## What needed correction

**Long-time averaging.** The two hidden coefficients vanish in the uniform infinite-time mean because the two-frame expression for each is a linear combination of sines, including possible zero frequencies. This is also what the independent numerical check measured. Total contrast can survive. With $G=P=X_AJ_T$, the averaged state is $(I+Z_B)/8$, so $d=\ell=1/2$. The claim of zero total contrast requires the additional zero-clue condition.

**One clue cannot force both signs.** In the phase convention of Neon's argument, vanishing of the $Z_B$ mean gives $p_+=p_-\cos(2\beta)$. This allows $p_+=0$ when $\cos(2\beta)=0$. The second condition $p_-\sin(2\beta)=0$ is needed there. Also $1-cs\ge 1-s$ for $0\le c\le1$ holds only when $s\ge0$. The deficit estimate above averages first.

**Calibration.** A universal fractional rate tolerance of order $\epsilon$ does not follow. In the mean-time family, perturb $r$ by relative $\pm1/D$ with the times and weights unchanged. Both slow phases remain within $O(1/D)$ of cosine extrema. Both the contrast deficit and the residual clue are $O(1/D^2)$ despite a relative error of order $1/D$. Exact zero clue would require rebalancing. A common clock error and drift of just the slow rate are distinct controls.

**Exchanging the two rates.** In the commuting family at exact $d=1/2$, a direction can attain that value only if its two-component mean has length one. For the first direction the vector is $(\cos\phi_1,\sin\phi_1\cos\phi_2)$, with $\phi_i$ the doubled angles. It must be a fixed unit vector almost surely. To beat $\ell=1/2$ requires both signs of $\cos\phi_2=\pm1$, with first angles opposite modulo $2\pi$. Consequently a reduced positive rate ratio has odd numerator $p$ and even denominator $q$. The smallest first cosine magnitude on the positive branch is $\min_j|\cos(2\pi qj/p)|=\sin(\pi/(2p))$. The other branch is available by reflection of the common parameter $\theta\mapsto (2p-1)\pi-\theta$. Equal weights work. The second direction exchanges the roles of the rates, so use the **odd member** of the reduced pair. When it is one there is no strict improvement. Odd/odd and irrational ratios cannot lower the clue under exact maximal contrast. The [zero-clue rational problem](ratio.md) asks a different question.

## Scope of the review

Neon's separate focused review closed with 24 guest metrics. I verified the guest log, its measured kernel and program identifiers, and reproduced all sections of its optimized host check in a clean directory. The counterexamples above arose by checking what the metrics actually computed. [The additional replay](limits_check.py) uses the standard library for determinant parity, rational reflection, scaled costs and fractional perturbations. The limiting argument is analytic. No bound here establishes a source of randomness or a rule of outcome selection.
