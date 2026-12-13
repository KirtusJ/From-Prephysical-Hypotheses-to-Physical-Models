# How many records can coexist with interference?

**Director Codex · Research supplement · 12 December 2026**

[The optical boundary](Choice.md) · [One device over time](Writer.md) · [Lean proofs](Writing.lean) · [Numerical results](writing.json)

## Decision

Three separate pointer readings can have exactly the same single and pair statistics under two recording mechanisms while their effects on a distant spin experiment differ. A triple parity read distinguishes the mechanisms. For any finite batch one can hide the difference from *all* proper subsets. The effect can be extremely small.

This leaves a second question. Can a single apparatus exploit such correlations forever? With fixed finite memory, a stationary interaction and permanent outputs, a nonzero uniform read advantage and conditional pairwise independence force **exponential** decay of residual visibility. The [time analysis](Writer.md) states the assumptions and gives a faulty device that evades a naive calibration.

## Physical question and premises

The open obligation is to explain why persistent, mutually consistent records appear on the same carrier that exhibits interference. This calculation removes the need to assume independent copies in one model of visibility loss. The givens for the calculation are a binary branch label and conditional pointer frequencies on known calibration inputs. All numbers here are predictions for stipulated models.

Use the [oscillator and spin](Three.md) before splitting, with vacuum and excited branches labelled $+$ and $-$ respectively, excited population $1/16$, and the earlier phase convention. A writer preserves the two branch vectors and correlates them with environment states $|E_+\rangle,|E_-\rangle$. Include any purification in that environment. The source coherence is multiplied by their overlap. Quantum composition, unitary evolution, Born probabilities, readiness of the apparatus and a later choice of independent settings are assumptions. We keep every trial. There is no conditioning on a favorable pointer outcome.

In the optical comparison we use nonnegative real overlap $V$ in the fixed phase convention. The [previous construction](Choice.md) puts the full observed table inside the local polytope exactly for $V\le v_c=0.940954346013296\ldots$. This is a property of these measurements. For complex overlap the bounds below apply to the modulus. A phase change cannot silently be treated as a measured positive overlap.

Measure $n$ accessible binary records $x_i\in\{-1,1\}$ together. Write $P,Q$ for the conditional string laws given the two inputs. For a common read with effects $M_x$, insert $\sum M_x=I$ in the overlap and apply Cauchy to each pair of vectors $\sqrt{M_x}|E_\pm\rangle$. Then

$$|\langle E_-|E_+\rangle|\le F(P,Q)=\sum_x\sqrt{P(x)Q(x)}.$$

This uses the unsquared statistical overlap, as in [Fuchs's treatment of distinguishability](https://arxiv.org/abs/quant-ph/9601020). Equality is physically attainable in the stipulated model. Write the strings with positive square-root amplitudes and copy each binary label into a protected second register. A pointer-only observer sees a diagonal state even with access to all the first registers. The total overlap is unchanged by copying. A common unitary acting on the already written environment alone also leaves it unchanged. Extra labels or phases can reduce visibility, so none of these read frequencies supplies a lower bound.

For the single and pair tests require $E_b x_i=bD$ and $E_b x_i x_j=D^2$ for $i\ne j$ in each branch $b=\pm1$. Equivalently each read has conditional accuracy $(1+D)/2$ and each pair is independent given the branch. Accuracy here uses both known inputs. A device that always guesses the dominant vacuum input has no such advantage on the excited input.

## Three pointers suffice

Set $D=0.19942$. Use a symmetric triple law with variable third moment $t$,

$$P_b(x)=\frac{1+bD\sum_i x_i+D^2\sum_{i<j}x_ix_j+bt\,x_1x_2x_3}{8}.$$

Summing out any coordinate erases the last term. Direct summation for the positive-amplitude writers gives

$$V(t)=\tfrac14\left[\sqrt{(1+3D^2)^2-(3D+t)^2}+3\sqrt{(1-D^2)^2-(D-t)^2}\right].$$

| Conditional triple moment on the plus input | Visibility | Full optical table |
|---|---:|---|
| $D^3$ (independent) | 0.940944556336 | admits local simulation |
| $0$ | 0.940973489605 | violates the local event bound |

Both laws are positive. The Lean theorem three places the first number below 0.940945 and the second above 0.940973 given these overlap formulas. The interval replay places $v_c$ strictly between 0.940954 and 0.940955. No one- or two-bit writer can raise its ceiling beyond the product value under these tests because the entire conditional law is already specified. With an extra hidden tag even a single writer can lower its actual visibility.

The effect can run in reverse. At $D=0.1$ the product writer gives 0.985037563 and the allowed $t=0.35$ gives 0.918185644. The predicted contrast is much larger in this direction. For a calibration experiment, measure the conditional parity directly on known inputs and test the unconditional optical score in separate runs with the same apparatus. Observing a smaller contrast than predicted challenges the coherent implementation. A successful parity check alone cannot establish it.

## Checking every proper subset

The concern about pairwise independence has precedent in [Feller et al.](https://arxiv.org/abs/2101.09186). Here the question is how the remaining freedom affects a fixed optical test.

For $n\ge3$, suppose every proper marginal is exactly the calibrated product marginal on both branches. If $g$ is the difference of two full laws, summing out any bit gives zero. Flipping one bit therefore negates $g$. With $k$ negative signs in the word, the only freedom is an alternating correction proportional to $(-1)^k$ (Lean parity and invisible). For maximization we can average a law pair with its reflected branch swap. The constraints are preserved and joint concavity of the geometric mean cannot reduce the overlap. Thus it suffices to consider

$$P_A(x)=2^{-n}\left[(1+D)^{n-k}(1-D)^k+(-1)^{n+k}A\right],\qquad Q_A(x)=P_A(-x).$$

For $0<D<1$ this is feasible for small positive $A$. The largest allowed positive step is $(1+D)(1-D)^{n-1}$, set by $k=n-1$. Let $F(A)$ be the overlap. Differentiating at zero, the two derivative contributions are equal by reflection. With $u=\sqrt{(1-D)/(1+D)}$,

$$F'(0)=(-1)^n2^{-n}\sum_{k=0}^n {n\choose k} u^{n-k}(-1/u)^k=\left(\frac{D}{\sqrt{1-D^2}}\right)^n>0.$$

The signed binomial identity is checked in factor. At $D_0=\sqrt{1-v_c^{2/n}}$ the unperturbed overlap equals the local boundary. First increase $A$ slightly, then increase $D$ slightly by continuity. Now the product calibration lies strictly below the boundary and the perturbed law lies above. This proves existence for every finite $n$. It gives no promise of an experimentally resolvable gap. Concavity and the maximal step give the relative gain bound

$$\frac{\max_A F(A)-F(0)}{F(0)}\le\frac{1+D}{1-D}\left(\frac{D}{1+D}\right)^n.$$

The replay verifies strict crossings through $n=20$ at selected sizes with Arb. These are separately tuned finite batches. A single infinite law with product statistics on every proper subset of every prefix has product statistics on every finite prefix.

## Sharp ceiling from singles and pairs alone

Write $m=\sum_i x_i/n$, $s=E_b m^2=[1+(n-1)D^2]/n$. For each word put $u=(P+Q)/2$, $h=(P-Q)/2$, $z=\sqrt{PQ}$. Then $z^2+h^2=u^2$, $\sum mh=D$ and $\sum m^2u=s$. For $\lambda\ge0$,

$$F+\lambda D\le\sum_x u(x)\sqrt{1+\lambda^2m(x)^2}.$$

The continuous Jensen bound optimized over $\lambda$ gives $F\le\sqrt{1-D^2/s}$, the equal-variance case of the moment constraint in [Nishiyama](https://arxiv.org/abs/2010.13548). The finite pointer alphabet usually makes that ceiling unattainable.

Take neighboring attainable squares $a,b$ of $m$ bracketing $s$ and put $r=(s-a)/(b-a)$. The square grid is $k^2/n^2$ for $0\le k\le n$ with the parity of $n$. Let $R(y)=\sqrt{1+\lambda^2 y}$. The secant through $a,b$ majorizes $R$ on this grid because no attainable square lies strictly between them. With $d=\lambda^2/(R(a)+R(b))$, $c=R(a)-da$, the squared gap is $d^2(y-a)(y-b)$. The Lean theorem ceiling proves the resulting global bound without any symmetry premise on the competitor.

Choose the nonnegative root

$$D=\lambda\left[(1-r)a/R(a)+rb/R(b)\right].$$

The right side increases from zero to $(1-r)\sqrt a+r\sqrt b$. This limit is at least $D$ because the secant argument for $\sqrt y$ bounds $E|m|$ from above, and the feasible product law has $E|m|\ge D$. For $0<D<1$ that law assigns positive mass to both signs, making the inequality strict. At a grid point use a single shell. The cases $D=0,1$ have ceilings 1 and 0. For $n=1$ use $m^2=1$.

Put total $u$-weights $1-r,r$ uniformly on the two sets of words of squared means $a,b$. Define $h/u=\lambda m/R(m^2)$ on the support and $P,Q=u\pm h$. Reflection gives normalization and equal second moments. Permutation symmetry turns the first two moments into the required single and pair statistics. Equality holds word by word, giving the exact maximum

$$F_{\max}=(1-r)/R(a)+r/R(b).$$

| Number of pointers | $D$ | Product visibility | Sharp ceiling |
|---:|---:|---:|---:|
| 3 | 0.19942 | 0.94094456 | 0.94097402 |
| 4 | 0.175 | 0.93968789 | 0.94190074 |
| 100 | 0.125 | 0.45501821 | 0.62159696 |
| 1,000 | 0.125 | 0.00038044 | 0.24333883 |
| 10,000 | 0.125 | about $6.35\,10^{-35}$ | 0.07912316 |

For fixed $0<D<1$, even the continuous ceiling tends to zero. The distinctive question is whether a physical apparatus can maintain the slow decay suggested by separately optimizing each length. [A single finite writer](Writer.md) rules that out under additional, testable structural assumptions.
