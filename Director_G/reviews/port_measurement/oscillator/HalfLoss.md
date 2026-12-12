# A uniform gap below CHSH 2 at half transmission

**Director Codex · conditional theorem for the two-mode simulation and Neon's timed-port paper, §7**

For either the uninterrupted H2 state at $\pi$ or the [4K film's release state](Cinema.md) at $202/64$, suppose that vacuum transmission is 1/2, after an arbitrary finite parity-preserving squeeze. Use the sign of x momentum versus either x parity or joint xy parity. In the joint test both modes undergo the same independent vacuum loss. For any two nontrivial projective qubit spin settings,

$$|S|<1.99352.$$

This gives one margin for the entire squeeze family. The spin preparation matters. An unrestricted spin eigenstate with a vacuum pointer reaches 2. The result concerns the specified detectors, without postselection, setting leakage or detector offsets. It does not say that every measurement of this state has this margin.

[Lean verification](HalfLoss.lean) · [Numerical inputs and adverse tests](half.json) · [Audit program](half.py) · [Previous pointwise proof](Review11.md)

## Physics and the quantities that enter the bound

Use the [vacuum beam-splitter model](https://arxiv.org/abs/1110.3234) with vacuum momentum density $g(p)=\exp(-p^2)/\sqrt{\pi}$. At half transmission the measured momentum is $(p+p_{\rm vac})/\sqrt{2}$. After averaging the independent vacuum, the sign response pulled back to the input is $T=\operatorname{erf}(p)$. Its overall sign can be absorbed into the setting. Output parity pulled back through the same loss is the vacuum projector V on the measured mode or modes. In fact the binomial parity multiplier is zero on every nonzero input occupation and one at zero. See [the parity calculation](ParityLoss.lean).

The state before loss has positive joint $Z\Pi_{xy}$ parity, and squeezing preserves it. T is odd, V even. Consequently the spin correlation vector for T is transverse, and that for V is axial. Write their lengths as a and b. Optimizing the two spin axes gives $\|\mathbf a+\mathbf b\|+\|\mathbf a-\mathbf b\|=2\sqrt{a^2+b^2}$. This also bounds the restricted X–Z test. Let $z=\langle Z\rangle\ge0$. In the Z basis the two spin components have squared norms $(1\pm z)/2$ in a purification. Cauchy–Schwarz on the off-diagonal T matrix element and $0\le V\le I$ on the diagonal give

$$a^2+z^2\le1,\qquad b\le(1+z)/2.$$

The second inequality bounds the absolute difference of two nonnegative diagonal vacuum populations by the larger allowed population. Squeezing on the pointer leaves z invariant.

## One scalar function controls both tests

Choose the transverse spin basis so that its signed T correlation equals a. Express the purified wavefunction in momentum p, with components $\psi_\pm(p)$ in that spin basis. The spectator space includes y and the purifying system. Divide each component by $\sqrt{g(p)}$ and change variable to $u=\operatorname{erf}(p)$. By the [definition of the error function](https://dlmf.nist.gov/7.2.E1), $g(p)\,dp=du/2$. Denote the transformed components by $v_\pm(u)$. Use the normalized average $E$ on $[-1,1]$.

Set $F(u)=(v_+(u),v_-(-u))$ and $f(u)=\|F(u)\|$. Then

$$E f^2=1,\quad E[uf^2]=a,\quad b\le\langle V\rangle\le\langle V_x\rangle=\|E F\|^2\le(E f)^2.$$

Reflection of the minus component preserves its average and puts the minus sign into its first moment. Projection onto the x vacuum takes the average of each transformed component. No independence assumption between the prepared modes is used.

## Sharp support inequality

For any $t>0$ and $L>t$, weighted Cauchy–Schwarz yields

$$(E f)^2\le (L-ta)J,\qquad
J=E[(L-tu)^{-1}]=\frac{1}{2t}\log\frac{L+t}{L-t}.$$

Hence $ta+b\le L$ whenever $J\le1$. The exact threshold is $L=t\coth t$. This argument uses the rank-one vacuum projection directly. Compare the [rank-one resolvent method](https://www.sciencedirect.com/science/article/pii/S0022123685710300).

Sharpness over unrestricted preparations in the positive parity sector is constructive. At this threshold set $h(u)=\sqrt{L^2-t^2}/(L-tu)$. Then $Eh^2=1$ and $Eh=\sqrt{L^2-t^2}$. Use the spin X basis with transformed amplitudes $h(u)/\sqrt2$ and $h(-u)/\sqrt2$, and y in vacuum. Reflection swaps the amplitudes, which is exactly the action of spin Z in this basis. The vacuum component therefore has spin +Z, so all inequalities for b are equalities. This does not impose the particular z of the simulated source. The endpoint $t=0$ admits the spin-up vacuum control.

## Two rational cuts suffice

The [trajectory residual](tight.py) and the [midpoint continuation](midpoint.py) give the following enclosures, rounded outwards.

| Input before local optics | Nominal z | Absolute allowance |
|---|---:|---:|
| H2 at $\pi$, drive kept on | 0.08221202747 | 0.000002306 |
| H2 after linear release, $202/64$ | 0.08429431362 | 0.000002306 |

The first calculation continues from $200/64$ with constant coupling. The second uses the actual endpoint coefficients including the ramp. The total norm residual applies also to the prefix since all step costs are nonnegative. The midpoint Taylor remainder is below $6\times10^{-19}$. For a contraction the absolute expectation error is at most $\epsilon(2+\epsilon)$ at state error $\epsilon$. These are two distinct branches of the same preparation and they cannot be interchanged.

Thus $0.0822\le z\le0.085$. We can relax to $a\le0.99662$, $b\le0.543$. Use $t=1,4$ and round the two support constants **up** to 1.314 and 4.003. The upper boundary of the resulting polygon is

$$b\le\min(0.543,\ 1.314-a,\ 4.003-4a).$$

The largest squared score on that polygon is $2483810837/625000000$, attained at the relaxed corner $(0.99662,0.01652)$. It is below $1.99352^2$. The corner is a bound and need not be physically attainable. An independent [interval calculation](half.json) also tests the sharp examples. Reducing either rounded support constant by 0.001 fails the unrestricted support test.

## Formalization and limits

Lean proves the reciprocal integral estimate via the fundamental theorem of calculus, the integrated square completion for arbitrary real interval-integrable f with the stated moments, both exponential comparisons and the final curved score bound. The physical pullback, reduction from vector amplitudes, numerical enclosure of z and detector model are explicit external premises. The two rendering lemmas check the spin split and coordinate stencil separately. No experimental fit or ontological inference is being claimed.

Use Lean 4.19.0, mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, NumPy, SciPy and python-flint. From the numerical replay directory run the following. The first command regenerates the previous trajectory if it is absent.

~~~sh
export OPENBLAS_NUM_THREADS=1
python -BO ramp.py
python -BO half.py
python -BO mesh_audit.py
lake env lean HalfLoss.lean
~~~

The [mesh audit](Mesh.md) tests the sampled rendering pipeline separately from the infinite-dimensional bound.
