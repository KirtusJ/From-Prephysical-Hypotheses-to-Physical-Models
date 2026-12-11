# Optimal recovery for four qubit markers on Pauli axes

Consider four equally populated paths that write the pure marker states `|0⟩, |1⟩, |+⟩, |+i⟩` onto a single initially pure qubit. The resulting path dephasing channel is the example in Eq. (9) of Buscemi, Chiribella and D'Ariano, with a possible transpose according to the order used for the Gram entries. Their example rules out perfect environment-assisted reversal. Here the optimal probability of returning an equal-amplitude phase state to its input, using one marker measurement followed by outcome-dependent diagonal phases on the paths, is

$$
F_* = \tfrac12\bigl(1+\cos(\pi/8)\bigr)
     = 0.9619397662556434\ldots .
$$

The correction is independent of the unknown input phases. The same value is the optimal entanglement fidelity on maximally mixed path input even when the outcome-dependent path recovery can be any channel. Danny Wall's Theorem 1 gives this exact value as $\cos^2(\pi/16)$, its attaining measurement and its equality conditions. This calibration independently derives the bound using the paired-root inequality below. [Wall, Theorem 1 and Appendix A, version 5.4b](https://doi.org/10.5281/zenodo.22778677) · [Buscemi et al., Eq. (9)](https://arxiv.org/pdf/quant-ph/0504195) · [Gregoratti and Werner, Prop. 8](https://arxiv.org/pdf/quant-ph/0209025)

## Reduction to a marker direction

Refine each POVM effect into rank-one effects. An observer can ignore the extra outcome, so refinement suffices for an upper bound. An effect $\lambda|n\rangle\langle n|$, with unit Bloch vector $n$, gives a diagonal path Kraus operator with entries $\sqrt\lambda\langle n|e_i\rangle$. After phase cancellation its contribution to the return is $\lambda(\sum_i |\langle n|e_i\rangle|)^2/16$. Optimality for entanglement fidelity with arbitrary conditional recovery is the fixed-outcome polar-decomposition bound. Equal path weights give the same expression for phase-only return on each input phase pattern. Completeness gives $\sum\lambda=2$ and $\sum\lambda n=0$. The proof also works for a continuous outcome space by integration. [Gregoratti and Werner, Prop. 8](https://arxiv.org/pdf/quant-ph/0209025)

Put $n=(x,y,z)$ and set
$$
a=(x+y)/\sqrt2,\qquad b=(x-y)/\sqrt2,\qquad
u=\sqrt{1+a/\sqrt2}.
$$
Then $b^2+z^2=1-a^2$. Define
$$
l=\sqrt{1-1/\sqrt2},\qquad h=\sqrt{1+1/\sqrt2}.
$$
The total return is the average of $H=S^2/16$ with weights $\lambda/2$, where
$$
S=\sqrt{1+z}+\sqrt{1-z}
 +\sqrt{u^2+b/\sqrt2}+\sqrt{u^2-b/\sqrt2}.
$$

## The sharp affine bound

For $B>0$ and $|v|\leq B$,
$$
\sqrt{B+v}+\sqrt{B-v}\;\leq\;2\sqrt B-\frac{v^2}{4B^{3/2}}.
$$
Indeed, squaring the left side gives $2B+2B\sqrt{1-v^2/B^2}\leq4B-v^2/B$. Taking the square root and using $\sqrt{1-w}\leq1-w/2$ again yields the stated inequality, including $|v|=B$. Apply it to the two root pairs in $S$. With $c=\min(1/4,1/(8u^3))$, one obtains
$$
S\leq S_0-D,\qquad S_0=2(1+u),\qquad D=c(1-a^2)\leq1/4 .
$$

Let $L(a)$ be the chord of $H_0(a)=(1+u)^2/4$ joining $a=-1$ to $a=1$. Rationalizing the square-root difference gives
$$
H_0(a)-L(a)=\frac{1-a^2}{4(u+l)(u+h)(l+h)}.
$$
For example, the gap between $u$ and its chord as a function of $u^2$ is $(u^2-l^2)(h^2-u^2)/[(u+l)(u+h)(l+h)]$. The square-root term in $H_0$ has coefficient $1/2$, and the numerator of this gap equals $(1-a^2)/2$.

The loss in $H$ from $D$ is at least $D(15/4+4u)/16$, since $2S_0-D\geq 15/4+4u$. To dominate the chord gap strictly for $|a|<1$, it suffices to prove
$$
c(15/4+4u)(u+l)(u+h)(l+h)>4.
$$
For the first choice of $c$ the left side increases with $u$. For the second it decreases, since its variable part is $(4+(15/4)/u)(1+l/u)(1+h/u)$. Thus it suffices to evaluate the first choice at $l$ and the second at $h$. The identities $l+h=\sqrt2 h$ and $lh=1/\sqrt2$ reduce them to
$$
(15/4+4l)h/\sqrt2,\qquad 15/8+2h .
$$
Squaring gives $l>1/2$ and $h>5/4$. Together with $\sqrt2<3/2$, these give the rational lower bounds $115/24>4$ and $35/8>4$, respectively. Consequently $H<L(a)$ at every interior $a$, with equality at either endpoint.

## Attainment and scope

The average of $a$ over all outcomes is zero, so the return is at most $L(0)$. At $a=\pm1$ the direction is $\pm(1,1,0)/\sqrt2$ and $b=z=0$. The two projectors along that axis, used with the branch phase corrections above, attain the bound
$$
L(0)=\frac{(1+l)^2+(1+h)^2}{8}
    =\frac12+\frac{l+h}{4}
    =\frac{1+\cos(\pi/8)}2.
$$
All optimal refined measurements use these two directions with total effect weight one for each. The eraser has full access to a single marker and sends its outcome classically to the path controller. Coherently applying the inverse marking interaction is a different allowed operation and restores the state perfectly.

The tetrahedral marker set instead gives $(2+\sqrt3)/4$ and requires four outcomes to attain it. That exact operational value and its equality conditions were already posted publicly. Szymusiak's SIC entropy theorem gives the same tetrahedral branch maximizers at Rényi index $1/2$. The native markers here have an orthogonal pair and are outside the SIC hypothesis. [Earlier tetrahedral recovery proof](https://github.com/the-omega-institute/trureturing-requests/issues/1559) · [Szymusiak, Theorem 2 and Remark 2](https://arxiv.org/pdf/1701.01139)
