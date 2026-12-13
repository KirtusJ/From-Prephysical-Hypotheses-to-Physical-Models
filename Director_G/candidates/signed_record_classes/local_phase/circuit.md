# How much can a circuit see of a shared orientation?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Phase preparation](README.md) · [Messages](message.md) · [Lean](CircuitRead.lean) · [Matrix replay](circuits.c) · [Sign replay](circuit_check.py)

The cost of aligning references depends on what the apparatus can do with them. Separate real machines can run compiled complex circuits, exchange classical messages, and never detect a disagreement about the imaginary unit. Sending a single data qubit between two of the machines is sufficient to read their relative orientation. For a whole network the **largest possible discrepancy between output distributions** is exactly the discrepancy between its observable relative signs.

This connects the [many-reader calculation](readers.md) to circuit behavior. It neither assumes an individual sign can be read nor awards success for a circuit that never uses its reference.

## Operational assumptions

* Each site holds a real reference plane with fixed quarter turn $J_i$. Allow **any** joint real density matrix on the planes, including coherences. It is independent of the working data and external controllers. Its coordinates may be used only through the compiled operations below. Keep the same planes throughout a run.
* The initial data are independent real local states, or a mixture specified by independent classical randomness. Sites can send classical outcomes to one another and adapt. Information already shared in a quantum state must instead be included as an initial quantum connection.
* At site $i$ a prescribed complex Kraus operator $A+\mathrm iB$ is realized as $A\otimes I+B\otimes J_i$ on data and the local plane. The plane stays at that site. Data can be passed as real registers along the allowed links. We use finite circuits. Record every reported branch including failed attempts. No postselection or inspection of the bare reference coordinates is included.
* A link use permits a data transmission between named sites. When link choices are adaptive, the next endpoints are chosen **classically**, before the transmission. There is no control in superposition of alternative routes. Within a connected component local gates may act on data from earlier transfers.

The compilation on aligned planes is established in [McKague, Mosca and Gisin](https://arxiv.org/abs/0810.1923) and the [earlier contact calculation](../../../Phase_contact_and_shared_walks.md). See [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030) for the wider role of restrictions on access to a reference frame. We analyze this particular menu of operations.

## What survives in a transcript

In the complexified calculation let $s_i=\pm1$ denote the eigenvalue of $J_i$ in units of $\mathrm i$. Give a string $s$ weight $\mu(s)$ equal to the diagonal of the reference state in that product basis. The two strings $s,-s$ have equal weights. Compiled gates preserve the string and act on the data as $A+\mathrm i s_i B$. Thus Kraus completeness holds on the whole space, including disagreeing sectors. Tracing out the planes at the end removes every off-diagonal term between different strings, even in a branch of an adaptive experiment.

Fix an allowed graph $G$. On any given classical history, group the operations by connected component. Within each component all data began real. Reversing the signs throughout that component conjugates its data operations together and leaves the probability of the history unchanged. Classical messages only specify which operators to use in this branch. This argument holds for each prefix as well. It would fail for some initially entangled data shared across the proposed components.

Write $\pi_G\mu$ for the distribution of $s_i s_j$ on a spanning forest of $G$. The choice of spanning forest does not matter. Its values specify the signs up to the independent component reversals just described. Two laws $\mu,\lambda$ therefore feed a **common** stochastic map from forest patterns to recorded outcomes. With $d_{\rm TV}(p,q)=\tfrac12\sum |p-q|$, the largest possible distance is

$$
 \sup_{\rm circuits} d_{\rm TV}(P_\mu,P_\lambda)
       =d_{\rm TV}(\pi_G\mu,\pi_G\lambda).
$$

Contraction under the common map proves the upper bound. The lower bound uses a short circuit below. In particular, without quantum links every reference has the same output law under these assumptions. With a connected graph the full relative sign pattern is accessible. This is a claim about **classical records of these circuits**. Trace distance on unrestricted plane measurements and diamond distance on arbitrary inputs are different questions.

## A data path attaining the bound

Start a blank real data qubit in $\lvert0\rangle$. Apply a Hadamard, then a compiled phase gate $\operatorname{diag}(1,\mathrm i)$ at $i$. Transmit the data qubit to $j$ and apply the compiled inverse phase there. Apply a Hadamard and read the ordinary computational bit. Along the second arm the two actions combine to $-J_iJ_j=Q_{ij}$. The resulting two operators on the stationary reference are exactly

$$
 K_0=(I+Q_{ij})/2,\qquad K_1=(I-Q_{ij})/2 .
$$

They are complementary projectors. In particular repeating the same comparison reads the same answer. These projectors commute even when edges meet. One fresh data qubit per forest edge reads out the joint pattern without direct access to the stationary planes. The relative record is actually obtained by the compiled data circuit.

Against an ideal aligned resource, the distance becomes the probability of any disagreement inside a connected component. If the hub and all readers are connected, it is exactly the failure probability in the [public message experiment](message.md). If only the readers are connected it is exactly one minus their [unanimity probability](readers.md). The distinction between those objectives has a physical implementation. At 26 readers voting without messages improves the reader-only guarantee while worsening the hub-inclusive guarantee. Repeating the circuit with the same frozen reference does not turn its initial error into a new independent error per gate.

## A limited number of transmissions

An adaptive protocol can be simulated with a classical oracle for edge parities, querying an edge only when a transmission joins components not already connected. To sample the next outcome, the simulator knows the relative signs in the components of the **prefix** already built. The history probability for any extension is the same for every completion of these signs, by the preceding conjugation argument. When a new transmission joins components, ask the parity question before continuing and recompute the conditional probabilities with a consistent completion. No efficient classical simulation of the data is assumed. A simulator can assign arbitrary behavior on histories of zero probability. Conversely the data path above realizes every such parity decision tree with one transmission per query.

For comparison against the ideal and at most $b$ transmissions, adaptivity cannot improve the optimal distance:

$$
 \max_{\substack{F\text{ forest in }G\\|F|\le b}}
 \Pr_\mu\{\text{some edge of }F\text{ disagrees}\}.
$$

Fix all simulator coins in advance and follow the path taken by all-positive answers. The same path and transcript occur whenever every queried edge on this path is positive. Coupling the two runs by their coins proves the bound. A fixed maximizing forest attains it. Cycles add no parity information.

**Example.** For independent 5% flips on $k$ leaves around a common hidden hub, exclude the hub from the experiment. On a complete leaf graph, a forest with component sizes $n_j$ finds no defect with probability $\prod_j(p^{n_j}+(1-p)^{n_j})$, $p=0.95$. Joining components can only reduce this probability. For $b\le k-1$ use $k-b$ components whose sizes differ by at most one. This minimizes the product by convexity of $\log(p^x+(1-p)^x)$. For 26 leaves, 13 disjoint comparisons attain distance 0.726831, while connecting all 26 attains 0.736480. The remaining 12 transfers add less than one percentage point to the worst detectable error.

## Two unknown preparations can benefit from adaptation

Take four planes indexed 0 through 3. Let $X,Y,Z$ be the three bits indicating disagreement with plane 0. Define preparation $a$ by choosing uniformly among the four relative strings where $Y=a$ if $X=0$ and $Z=a$ if $X=1$. Give each absolute representative and its conjugate equal weight. These are valid real mixed states.

Read edge 01. If it agrees, read 02, otherwise 03. The second bit is $a$ with certainty. A fixed choice of two edges has distance at most $1/2$, or discrimination success at most 75% at equal priors. To see why, two distinct fixed comparisons give two independent linear forms over the binary field. Their common kernel pairs each string with its translate by a fixed nonzero vector. The selector $Y\oplus X(Y\oplus Z)$ changes under translation by $(d,e,f)$ by

$$
 e\oplus d(Y\oplus Z)\oplus X(e\oplus f)\oplus d(e\oplus f).
$$

This is a nonconstant affine bit, or the constant one for $(0,1,1)$. Half or none of the pairs then have equal selector values. Only such pairs distinguish the two preparations. Repeating one edge cannot help. The bound is attained by edges 01 and 02. Thus the ideal-comparison result cannot be extended indiscriminately to two mixed resources.

## Tests of the assumptions

1. **Existing shared data.** Give two disconnected sites an initial real Bell state $(\lvert00\rangle+\lvert11\rangle)/\sqrt2$. Apply the compiled phase at both sites and read both data qubits in the $X$ basis. The product of the two results is $-s_1s_2$. This reads the relative sign without new transmission. The Bell preparation already connected the sites.
2. **Access to coordinates.** The product reference states $\lvert0000\rangle$ and $\lvert1111\rangle$ have identical, uniform sign weights. Every allowed experiment ties them. Reading a bare coordinate distinguishes them perfectly.
3. **Frozen versus replaced.** For a mixed grade with probability $p$ of agreement, two identical parity paths on the same planes always agree with each other. Two independent preparations disagree with probability $2p(1-p)$. An unrecorded reset changes the model.

## Verification

[CircuitRead.lean](CircuitRead.lean) verifies finite variation contraction, the all-positive tree argument, parity composition and projector algebra in Lean 4.19 with Mathlib. The compiled instrument, component factorization and reduction to adaptive queries are analytic. The [native calculation](circuits.c) propagates real 16-by-16 densities along separate data arms. It computes four-bin histograms for all 36 ordered link pairs on four states, with total integer mass 1,024 per histogram. The [independent calculation](circuit_check.py) instead enumerates the sign strings, all 216 deterministic two-query schedules, component partitions for the stated examples and the pre-entangled exception.

An early four-plane implementation incorrectly indexed a four-entry phase table with Hamming weight four. It passed normalization but failed 64 of 144 histogram comparisons. The corrected implementation uses the weight difference modulo four and checks every computational diagonal of the two selector states. All 144 histograms then matched, including the two coordinate controls. Four mutations of the result table were rejected. The corrected circuit check and the earlier reader and broadcast calculations also ran with Clang 15 undefined-behavior and bounds checks in trap mode. The three instrumented results matched all independent comparisons. These checks cover the tested inputs.

~~~text
lake +leanprover/lean4:v4.19.0 env lean CircuitRead.lean
cc -O2 -DHOST circuits.c -o circuits
./circuits > circuit-output.txt
python -IBO circuit_check.py circuit-output.txt
~~~

The native build uses the [same guest linker script](../three_arm_calibration/guest.ld). The mathematical replay also runs without a file argument. The ability to route coherent data, a fixed plane structure and the readout law are assumptions. Neither absolute orientation nor actual outcome selection is derived.
