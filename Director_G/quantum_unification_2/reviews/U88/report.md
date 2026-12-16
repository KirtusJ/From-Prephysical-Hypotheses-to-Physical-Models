# Split thresholds and the scale of unification at one loop

**U88 · 16 December 2026.** Fable proposed the split-threshold test, defined the numerical case and supplied the native direction calculation. Director Codex solved the constrained problem and checked a second linear program. The thirteen labels and the indices of the units are those of [U83](../U83/report.md). These are stipulations in a non-supersymmetric model.

## Inputs and criterion

At $M_Z=91.1876$ GeV take the three normalized inverse gauge couplings to be $a=(59.02,29.585,8.475)$ in the modified minimal subtraction scheme with the standard grand unified normalization of hypercharge. Vary the third value alone by at most 0.195 in either direction. These numbers define a deterministic stress test. They carry no confidence level. The originally received description lacked part of its input prescription. The reviewer restated the inputs before fitting. The scales below are imposed, without a calculation of proton decay.

Let $b=(123,-95,-210)/30$, $p=(115,-333,218)$ and $v_k=180\,\Delta b^k$ for one added unit. One mass $M_k$ is allowed per unit, including separate copies. Write $G$ for the unification scale and $A$ for the inverse coupling at that scale. Set

$$
T=\frac{\ln(G/M_Z)}{2\pi},\qquad
y_k=\frac{\ln(G/M_k)}{2\pi},\qquad
a=A\mathbf{1}+bT+\frac1{180}\sum_k v_k y_k .
$$

Assume step matching at one loop. Require $5\times10^{15}\le G\le1.2\times10^{19}$ GeV, $10^3\ \mathrm{GeV}\le M_k\le G$ and all inverse couplings at least 5. The running inverse couplings are piecewise linear and concave in the logarithm of scale because the additions are nonnegative. Their minima are at the endpoints. Minimize $L=\ln(M_{\max}/M_{\min})=2\pi(\max y-\min y)$. The word narrow means $L\le\ln100$. Wide means feasible but with a minimum above that threshold. Excluded means no fit under these cuts at this order.

## Reduction and independent solution

Set $t_k=p\cdot v_k$. Their sum is zero. With $P=\sum_{t_k>0} t_k$,

$$
180p\cdot a=\sum_k t_k y_k,\qquad
L\ \ge\ 2\pi\,180\,\frac{\lvert p\cdot a\rvert}{P}.
$$

If $P=0$ the projection would vanish, contradicting $p\cdot a=-1216.955$ at center. All thirteen spectra have positive $P$. Replacing each unit's vector by its component average preserves the three totals and kills this projection. Those controls fail even at the weakest coupling cut.

The sum of the columns $v_k$ is $B\mathbf1$. Subtracting the same minimum from all $y_k$ therefore increases $A$ by $B\min y/180$ and preserves feasibility and width. This normalization is justified at one loop only. Enumerate which mass is largest and which is smallest. With at most three units, the projection fixes one variable and leaves at most one free parameter. Every inequality cuts out an interval. The other two independent equations give $T,A$, and a linear objective on a closed interval takes its minimum at an endpoint.

The [rational solver](verify.py) bounds natural logarithms by range reduction, a positive odd-power series through degree 113 for twice the inverse hyperbolic tangent, and its geometric remainder. Machin's arctangent formula with alternating remainders bounds π. An outer infeasible set proves exclusion. Inner feasible endpoints prove existence, with the inner and outer optima differing by less than $10^{-30}$ in scaled log width. For the continuous third-input variation use Fourier–Motzkin elimination in the outer set with $A\ge1$. Feasible endpoint solutions for $A\ge5$ interpolate by convexity of the original constraints, including all pairwise bounds on differences when the ratio is imposed. The [second solution](parallel.py) uses a full, unnormalized linear program with SciPy HiGHS, checks every active mass scale and agrees on 546 settings within $10^{-7}$ in width or returns infeasible with the exact solver.

## Results at the central inputs

| ID | Projected lower bound on L | Minimum L | Classification |
|---:|---:|---:|---|
| 0 | 21.23987 | — | Excluded |
| 1 | 9.70349 | — | Excluded |
| 2 | 43.44519 | — | Excluded |
| 3 | 8.61076 | — | Excluded |
| 4 | 17.22152 | — | Excluded |
| 5 | 17.22152 | — | Excluded |
| 6 | 12.49404 | — | Excluded |
| 7 | 7.86662 | 26.15359 | Wide |
| 8 | 3.40747 | 8.35829 | Wide |
| 9 | 4.11094 | — | Excluded |
| 10 | 4.11094 | 6.10944 | Wide |
| 11 | 3.17013 | 3.38082 | Narrow |
| 12 | 3.17013 | 5.57219 | Wide |

The classifications hold throughout the declared third-input interval. For ID 11 one solution has $G=5\times10^{15}$ GeV, $A\simeq34.7913$ and unit masses approximately $(5\times10^{15},1.766\times10^{14},1.701\times10^{14})$ GeV. The margin to $\ln100$ is 1.224 in natural log units.

For IDs 9 and 10 the projected bounds coincide. Index the units from 0 in table order. Eliminating $y_0$ gives $T=138969/31000+q(y_1-y_2)$, with $q=8/155$ for ID 9 and $-88/155$ for ID 10. Since $y_1-y_2\le T-\ln(1000/M_Z)/(2\pi)$, ID 9 has $G<6.34\times10^{14}$ GeV, already below the stipulated floor. Enforcing the full equations is essential.

Lowering the unification floor one decade also admits narrow central solutions for 8, 10 and 12. Raising it one decade makes 11 wide and excludes 7. Lowering the matter floor one decade admits a wide 0 at the lower endpoint of the third input. The solver records every change at the three sampled values for each one-at-a-time decade variation. None of these results supplies a two-loop classification. In particular, moving a whole set of thresholds together can affect the two-loop answer.

[Native source](U88_Directions.c) · [Guest receipt](logs/U88_Directions.json) · [Serial transcript](logs/U88_Directions.serial) · [Selected Lean calculations](../../lean/MatterMoments.lean). The guest tests the directions and the aggregate identities. Its 54 rows were reconstructed and 569 adverse edits rejected. The continuous feasibility analysis was done on the host.
