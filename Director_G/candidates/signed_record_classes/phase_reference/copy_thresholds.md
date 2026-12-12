# Exact thermal cutoffs for one through seven matched pairs

**G6 candidate ontology — givens and stipulations.** Two stations receive $n$ identified pairs, with one member of every pair at each station. Each station may act jointly and coherently on its own $n$ qubits using real operations. The entanglement question concerns each original pair across the stations. We allow a rival arbitrary correlations between the pairs. The predicted readings come from the product thermal preparation $\rho(t)^{\otimes n}$ described in the [reference study](README.md). All results concern exact population distributions.

| Pairs in one coherent block | Cutoff in $t$ | Entanglement certified |
|---:|---:|---|
| 1 | 0.5000000000 | strictly above cutoff |
| 2 | 0.4926629843 | strictly above cutoff |
| 3 | 0.4892657851 | strictly above cutoff |
| 4 | 0.4861336559 | strictly above cutoff |
| 5 | 0.4838661834 | strictly above cutoff |
| 6 | 0.4812566710 | strictly above cutoff |
| 7 | 0.4795140109 | strictly above cutoff |

For example, at $t=0.49$, **three pairs are necessary and sufficient**. At $t=0.48$, **seven are necessary and sufficient**. At and below each exact cutoff a competing source with separable individual marginals matches *every* accessible distribution. These copy counts specify the width of a coherent experiment. Repetition to estimate probabilities is a separate cost. An earlier universal four-copy determinant test assumes four independent copies of the same unknown density operator. That premise rules out some of the competing sources considered here. [Augusiak, Demianowicz and Horodecki](https://arxiv.org/pdf/quant-ph/0604109) · [Exact certificate](check_copy_thresholds.py)

## From physical records to a finite calculation

Write $A=XZ,\ B=ZX,\ C=YY=AB,\ D=A+B$. In the graph-Bell basis the three sectors $+,0,-$ have eigenvalues $D/2=1,0,-1$ and $C=1,-1,1$. The zero sector contains the two different mixed sign pairs of $A,B$. For integers $i,j$ with $i+j\le n$ and $j$ even, define $M_{ij}$ as the average over disjoint slots of the product of $i$ copies of $D/2$ and $j$ copies of $C$. Identity occupies the remaining slots. The two stations can read each summand. Choose $A$ or $B$ with equal probabilities at each $D/2$ slot. Pair the $j$ other slots and measure their $Y$ parities locally at both stations. All local products involved are real symmetric. Honest thermal data give $M_{ij}=t^{i+2j}$.

A sector string with $a$ plus labels, $b$ zeros and $c=n-a-b$ minus labels contributes the coefficient of $x^i y^j$ in
$$
(1+x+y)^a(1-y)^b(1-x+y)^c
$$
divided by $\binom{n}{i}\binom{n-i}{j}$. The mean single-pair plus fidelity on the string is $a/n$. Any coefficients whose weighted sum of these contributions never exceeds $a/n$ give a measured lower bound on the average fidelity. A mean above $1/2$ certifies at least one entangled individual pair. This implication holds on arbitrary states by diagonality of the operator inequality. It assumes neither permutation symmetry nor independence of a rival source.

For three pairs one such lower bound is
$$
-\tfrac14+\tfrac{17}8M_{10}-\tfrac32M_{20}+\tfrac12M_{30}+\tfrac14M_{02}-\tfrac18M_{12}.
$$
It equals $0.5008055618875$ on the product preparation at $t=0.49$. The integer inequality on all 27 strings also has a Lean 4.19 proof. The small margin illustrates why the population threshold alone gives no finite-sample guarantee. [Lean proof](SharedPhaseRead.lean)

## Width and acquisition cost

An illustrative sampler chooses one nonconstant moment at random with probability proportional to the magnitude of its witness coefficient. It samples a slot placement uniformly, chooses a real product setting for each $D/2$, and measures the bounded signed product of the outputs. Adding the constant term to the sign times the sum $L$ of absolute nonconstant coefficients gives an unbiased score of range width $2L$. With exact apparatus calibration and independent blocks, putting the decision threshold halfway between $1/2$ and the honest mean gives each one-sided Hoeffding error at most $\exp[-N g^2/(8L^2)]$, where $g$ is the honest fidelity margin. Using $3>\log 20$ gives conservative 5% error budgets of **748,925,207 three-pair blocks** at $t=0.49$ and **907,047,009,835 seven-pair blocks** at $t=0.48$. A block is one joint preparation and measurement. These are sufficient counts for this simple estimator, and no optimality or laboratory runtime is claimed. [Design replay](check_copy_thresholds.py) · [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830)

## Why the lower side is exact even for complete real measurements

Supply a distribution on sector counts. Given the counts, distribute their placements uniformly among the matched pairs and split every zero independently between its two Bell states with equal probability. Prepare the resulting mixture of products of graph-Bell projectors. The expansion on each pair has only $I,D,C$ after the zero-sector split. After symmetrizing, all even-$j$ coefficients are fixed by the $M_{ij}$. An odd number of $C$ factors has odd $Y$ parity at each station. Such terms have zero trace against the product of two real symmetric station effects, also for every transcript of a real local protocol with classical communication. Thus matching the moment list suffices for this constructed rival to match every accessible outcome.

The checker supplies the supporting sector counts for each $n$. It solves a square rational linear system for their probabilities as polynomials in $t$. Its dual gives a fidelity lower bound, checked against *every* sector count. The thermal value of that bound minus $1/2$ has exactly one root in $(0,1)$ and is positive at 1. At that root the checker encloses the probabilities with rational endpoints, verifies they are positive and sum to one, and bounds the minus marginal below $1/2$. The plus marginal is exactly $1/2$. Splitting the zero sector gives two marginal weights at most $1/2$. This Bell-diagonal marginal is separable in ordinary complex quantum mechanics. For example each vertex of the Bell weight simplex cut by the $1/2$ caps is the equal mixture of two Bell states, a separable Pauli-correlation state. A lower $t$ follows by independently applying real random $X$ and $Z$ conjugations at one station of each pair. With flip probability $(1-t/t_{\rm cutoff})/2$ for each conjugation, these channels reduce the two thermal stabilizers by the required factor, preserve separability and keep the accessible records equal. For one pair $M_{10}=t$ gives the bare condition $2t>1$. The separable state $(I+tD)/4$ realizes all accessible records at $0\le t\le1/2$. [Exact rational and root checks](check_copy_thresholds.py) · [Earlier two-copy proof](../../../reviews/gemini_neon_321/README.md#which-added-measurement-can-close-the-gap)

**Matched slots are a physical premise.** Route every right-hand qubit to the next index cyclically after preparing $n\ge2$ honest thermal pairs. Each declared pair now has marginal $I/4$. If the right station can measure only effects invariant under arbitrary permutations of its slots, this source gives exactly the same outcome probabilities as the honest source. A simultaneous relabeling at both stations preserves the matching and has a different effect. An experiment therefore needs an independently checked pairing map or jointly matched contacts. The distinction applies even at $t=1$. [Bartlett and Wiseman on unaddressable ensembles](https://doi.org/10.1103/PhysRevLett.91.097903)

A fresh calculation enumerated the individual Bell sign words and solved the three- and seven-pair problems before rational verification. It reproduced both threshold polynomials and the contact probabilities. The certificates for two through seven use exact arithmetic after choosing the support by exploratory linear programming. The [arbitrary-copy proof](many_copies.md) establishes that for every fixed entangled $t$ some finite width suffices and that every fixed width misses an interval above the true boundary.
