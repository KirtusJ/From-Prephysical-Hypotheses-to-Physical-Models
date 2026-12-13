# Calibrating the reversible write in a laboratory

**G6 candidate ontology — givens and stipulations, partial v0.1.** At each address $i$, the proposed write toggles a record bit if $w=U+i\cdot V$ vanishes in the four-element field. Multiplication by each fixed field coefficient and addition are linear in binary coordinates. Writing $w=(w_0,w_1)$, the remaining condition is $(1\oplus w_0)(1\oplus w_1)$. A reversible circuit can compute the two bits into scratch, toggle the record with an open-control Toffoli, and uncompute the scratch. These operations realize a linear permutation of basis states even though the bit predicate is nonlinear. The noisy record law under sharp preparation tests its population action. Testing its coherent use requires at least one superposition preparation or an additional dynamical assumption.

## A truth table can miss the entire phase signal

Use the ordinary closed-control Toffoli $P$ for this calibration, exchanging open and closed controls with single-bit flips. Compare it with the signed permutation $P\,CZ_{12}$. Every sharp computational input yields the same output in either case. Both gates square to the identity, so two successive uses of the same device give a perfect echo for either operation. Prepare $|1,+,+\rangle$ instead and read $X$ on the second control. The target’s $|+\rangle$ state is invariant under a bit flip. The ordinary Toffoli leaves the second control in $|+\rangle$; the extra controlled sign leaves it in $|-\rangle$. Their predicted means are $+1$ and $-1$. This uses real preparations and an ordinary local measurement.

| Gate or channel, with the same sharp truth table | All-plus return probability | Selected control $X$ mean on $|1,+,+\rangle$ |
| --- | ---: | ---: |
| Ordinary Toffoli | 1 | +1 |
| Minus sign on active control sector | 1/4 | −1 |
| Phase $i$ on active control sector | 5/8 | 0 |
| Ideal population map with a hidden orthogonal copy of the entire input | 1/8 | 0 |

The third row has a measured physical counterpart. Kim et al. implemented an $i$Toffoli on three superconducting qubits. Their active controls were $00$; relabelling both makes them $11$ in the table above. The ideal implemented gate differs from an ordinary Toffoli by a $\pi/2$ phase on the active control sector. The reported process fidelity **98.26(2)%** comes from cycle benchmarking against that $i$Toffoli. The exact $5/8$ in the table compares the two ideal gates and does not estimate the hardware fidelity. The experiment illustrates why the target’s phase convention is a physical part of the specification. [Kim et al., Fig. 1(c) and gate characterization](https://doi.org/10.1038/s41567-022-01590-3) · [Author manuscript](https://arxiv.org/abs/2108.10288)

## A whole-gate check with real settings

Let $P$ be the intended permutation of $d=2^n$ states. Assume a common trace-preserving quantum channel, trusted preparation and readout, and a fixed initial environment independent of the input. If every sharp input produces $P(x)$ with certainty, its Stinespring isometry has the form $|x\rangle\mapsto|P(x)\rangle|e_x\rangle$. Every permutation fixes $|s\rangle=|+\rangle^{\otimes n}$. Hence the probability of returning all plus after preparing all plus is precisely the Choi process fidelity with $P$,

$$
p_s=F_\chi=\frac{1}{d^2}\left\|\sum_x e_x\right\|^2 .
$$

Unit return forces all $e_x$ equal, so it certifies the action on arbitrary superpositions under those assumptions. Basis states plus a uniform superposition are an established gate-characterization set. Here both preparation and measurement of the extra probe are products, since the target is a permutation. [Reich, Gualdi and Koch](https://arxiv.org/abs/1305.3222) · [Fiurášek and Sedlák](https://doi.org/10.1103/PhysRevA.89.012323) · [Mayer and Knill](https://doi.org/10.1103/PhysRevA.98.052326)

For imperfect sharp transitions let $t_{j|i}=\Pr(P(j)\mid i)$ and $F_Z=d^{-1}\sum_i t_{i|i}$. Write the isometry as $|i\rangle\mapsto\sum_j |P(j)\rangle v_{j|i}$. In the all-plus projection the environment vector is $d^{-1}\sum_{i,j}v_{j|i}$, while the correct-output terms alone have norm $\sqrt{F_\chi}$. The triangle inequality and Cauchy–Schwarz give a conservative calibration from the measured table,

$$
F_\chi\ge\left[\sqrt{p_s}-\frac1d\sum_{i,j\ne i}\sqrt{t_{j|i}}\right]_+^2
\ge\left[\sqrt{p_s}-\sqrt{(d-1)(1-F_Z)}\right]_+^2 ,
\qquad [a]_+=\max(0,a).
$$

A comparison with a common reference input resolves individual errors. For each $x\ne0$ prepare $(|0\rangle\pm|x\rangle)/\sqrt2$, and measure $O_x=|P(0)\rangle\langle P(x)|+\mathrm{h.c.}$ A real circuit of bit flips, controlled bit flips and one Hadamard resolves the two signed superpositions at the output. Give outcomes outside their span score zero; retain every trial. If $W_x=(\langle O_x\rangle_+-\langle O_x\rangle_-)/2$, expansion gives the real inner product of $v_{0|0},v_{x|x}$ plus the real inner product of the two crossed vectors $v_{x|0},v_{0|x}$. The latter has magnitude at most $\sqrt{t_{0|x}t_{x|0}}$. Projection of $\sum_i v_{i|i}$ on $v_{0|0}/\sqrt q$ therefore gives, when $q=t_{0|0}>0$,

$$
F_\chi\ge\frac{[q+\sum_{x\ne0}(W_x-\sqrt{t_{0|x}t_{x|0}})]_+^2}{d^2 q}.
$$

For example, an ordinary Toffoli followed with probability $1/16$ by a flip of one output bit always returns all plus on the uniform probe. Its Choi fidelity is $15/16$ because the flipped permutation has zero Choi overlap with the ideal. The first bound using the complete sharp table gives $9/16$; the seven reference comparisons attain $15/16$. At finite counts, these nonlinear inequalities require joint uncertainty bounds on the measured probabilities. For an operation with failures, unconditional application requires a failure flag and trial denominators for every input. Rescaling each truth-table row to its accepted events can discard the information needed for the bound.

## What the photonic gate measured

Mičuda et al. realized a three-logical-qubit controlled-controlled-$Z$ on two photons, equivalent to a Toffoli by Hadamards on the target. A successful event was an output coincidence. The ideal device succeeds with probability $1/9$. Their 24 real product probes put one qubit at a time in the Hadamard basis and the other two in the computational basis. They measured each input/output projection for 100 s. The normalized relative success weights ranged from 0.902 to 1.079, where unity denotes the mean. They weighted the output fidelities by those successes. [Mičuda et al., main text and supplement](https://arxiv.org/pdf/1306.1141) · [Published Letter](https://doi.org/10.1103/PhysRevLett.111.160407)

The three measured mean fidelities, $0.928(1),0.947(1),0.955(1)$, give the reported lower bound $0.830(2)$ on normalized process fidelity after subtracting two from their sum. An additional basis, with some entangled output projections, gave $0.921(1)$. Combined with $0.955(1)$ this tightened the reported interval to $0.876(2)\le F_\chi\le0.921(1)$. The paper identifies its quoted statistical errors as three counting standard deviations. It also measured a state fidelity of $0.951$ for the output of **CCZ** on $|+++\rangle$, whose ideal output is entangled. The all-plus return above tests **Toffoli** and has a different ideal output. These data calibrate one probabilistic optical primitive on the accepted coincidences. They supply no joint fidelity or all-launch efficiency for the entire affine-field write, seed processing and recombination. [Reported calibration and input definitions](https://arxiv.org/abs/1306.1141)

The [distributed-record analysis](../distributed_records/access.md) characterizes the impact of an inaccessible marker after records exist. The checks here examine another physical dependency, the signs and residual environment of the gate that produces them. Running `python check_hardware.py` in this directory reproduces the stated model values and the arithmetic of the published bounds. The source reports basis averages and plotted truth tables; the checker uses those printed averages for the experimental comparison.
