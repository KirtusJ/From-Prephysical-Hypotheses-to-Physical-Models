# Interference after access to a distributed record

**G6 candidate ontology — givens and stipulations, partial v0.1.**

A reader’s error rate constrains interference through the record that remains beyond coherent control. A dozen identical copies of one noisy bit can impose exactly the same ceiling as the first bit. The joint error law, the coherent operations available at recombination, and the presence of additional markers determine what can be inferred.

## Recovery under specified access

Prepare a balanced path with an independently chosen relative phase,
\[
|\Psi(\phi)\rangle=\big(|0\rangle|E_0\rangle+e^{i\phi}|1\rangle|E_1\rangle\big)/\sqrt2 .
\]
The normalized marker branches have an accessible part \(A\) and an inaccessible part \(L\). Put \(T=\operatorname{Tr}_L |E_0\rangle\langle E_1|\). Visibility here is the amplitude of the signed output mean at the scanned phase, over every launch. At an ideal balanced recombiner this is the usual fringe visibility. All controls preceding the final read are blind to the chosen phase.

| Allowed operation | Largest signed fringe amplitude after adjusting the analysis phase |
|---|---:|
| Recombine the path directly | \(\big|\operatorname{Tr}T\big|\) |
| Read a fixed POVM \(\{M_a\}\) on \(A\), apply a path phase depending on \(a\), retain every outcome | \(\sum_a\big|\operatorname{Tr}(M_aT)\big|\) |
| Apply coherent relative-arm control on \(A\), or use an arbitrary joint binary read on path and \(A\) | \(\|T\|_1=F(\rho_L^0,\rho_L^1)\) |

Here \(F(P,Q)=\|\sqrt P\sqrt Q\|_1\) is root fidelity and \(\rho_L^b=\operatorname{Tr}_A|E_b\rangle\langle E_b|\). A relative-arm unitary \(U\) produces amplitude \(|\operatorname{Tr}(UT)|\). The polar decomposition attains the trace norm, and Uhlmann’s theorem gives the displayed equality. The two reduced path-plus-marker states at phases 0 and \(\pi\) have trace distance \(\|T\|_1\), bounding every joint binary read. Classical feedforward attains the middle expression by aligning the conditional phases. An unconditioned trace-preserving operation on \(A\) alone leaves the direct path fringe invariant. For a mixed source the same trace-norm formulas use its actual off-diagonal block \(T/2\). Include any purification in \(L\) before using the pure-branch fidelity equality. [Watrous, *The Theory of Quantum Information*, §3.2 and Theorem 3.22](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=80)

Let \(P_b(a,\ell)\) be the joint law measured on sharp preparation \(b\), using the fixed accessible-record read and an independent local POVM on the lost part. Here “lost” means unavailable during recovery. A calibration run may measure it. Write \(B(P,Q)=\sum_x\sqrt{P(x)Q(x)}\). The direct fringe and fixed-read feedforward both obey the upper bound \(B(P_0,P_1)\) on the full joint outcomes. Each joint effect bounds the corresponding branch overlap by Cauchy–Schwarz, and summing applies the triangle inequality. Coherent access to \(A\) allows the upper bound \(B(P_0^L,P_1^L)\) from the **lost** read alone, by monotonicity of root fidelity under measurement. A classical read of tags later placed under coherent control does not furnish an immutable upper bound on that recovery. [Watrous, fidelity under a measurement, §3.2](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=166)

The following limits distinguish what the calibration identifies.

* With no marker accessible, the joint classical bound is sharp: choose branch amplitudes \(\sqrt{P_b(x)}\) aligned in the read basis. With rank-one basis states, a pure encoding, and no other degrees of freedom, free cell phases give exactly the interval from \(\max(0,2\max_x w_x-\sum_x w_x)\) to \(\sum_x w_x\), where \(w_x=\sqrt{P_0(x)P_1(x)}\). These are the shortest and longest possible sums of phasors of the specified lengths.
* An unmeasured orthogonal tag \(|b\rangle_H\) on the lost side preserves **every** stated sharp-preparation law while making \(T=0\). A tunable tag overlap scales the entire fringe. Thus no positive visibility follows from those laws alone when additional physical markers are allowed.
* With coherent access and unspecified accessible dimension, the lost-law bound is sharp even at fixed joint \(P_b(a,\ell)\). Use \(|E_b\rangle=\sum_{a,\ell}\sqrt{P_b(a,\ell)}\,|a,\ell\rangle_A|\ell\rangle_L\), where the calibrated read on \(A\) reports only \(a\). The lost density matrices are diagonal. A known rank-one accessible read can tighten the bound. For a binary \(L\) uniform on either branch, take \(a=0\) always on branch 0 and \(a=\ell\) on branch 1. If \(A\) and \(L\) are precisely two-dimensional and read in rank-one bases, all pure encodings compatible with these zeros give \(\|T\|_1=1/\sqrt2\), although \(B(P_0^L,P_1^L)=1\). The two contributions to \(T\) share the same ket and have orthogonal bras.

Sharp and coherent preparations must use the same marker interaction. A high-visibility fringe in a selected outcome can coexist with zero aggregate fringe. Report success rates and align outcome phases only under the declared feedforward. For a phase-independent acceptance flag, the signed fringe contribution per launch is acceptance probability times conditional amplitude. Normalizing to surviving counts can change the quantity under test.

## Sharp ceilings from binary readers

Apply this section to a joint classical read that constrains the chosen access menu. For reader \(i\), let \(p_i=\Pr(X_i=1\mid0)\), \(q_i=\Pr(X_i=1\mid1)\). Conditional independence given **each** preparation would give a joint affinity equal to the product of the marginal affinities. Separate calibrations alone impose different sharp constraints.

If only equal-prior average errors \(e_i\in[0,1/2]\) are known, then
\[
 B_{\rm joint}\le\min_i 2\sqrt{e_i(1-e_i)} .
\]
Indeed \(\operatorname{TV}(P_0,P_1)\ge1-2e_i\) and Cauchy–Schwarz gives \(B^2+\operatorname{TV}^2\le1\). For equality, send the best reader a symmetric noisy bit of error \(e_*=\min_i e_i\). Generate each additional bit by flipping that bit with probability \((e_i-e_*)/(1-2e_*)\), independent of the branch conditional on the best bit. The joint likelihood ratio then depends only on the best bit. If \(e_*=1/2\), a branch-independent fair bit suffices. This construction also realizes exactly specified symmetric conditional errors. It accommodates upper bounds on those errors by attaining them.

When both directional rates \(p_i,q_i\) are specified, take the **upper boundary** of the convex hull of \((0,0),(1,1)\) and all \((p_i,q_i),(1-p_i,1-q_i)\). Traverse it from \((0,0)\) to \((1,1)\), including any vertical and horizontal end segments. If its consecutive increments are \((r_k,s_k)\), then
\[
\max_{\substack{\text{joint binary-reader laws}\\\text{with these marginals}}}
B(P_0,P_1)=\sum_k\sqrt{r_ks_k}.
\]
This is the binary-input Blackwell join. For a proof, define \(H(z)=\sum_x[Q(x)-zP(x)]_+\) for \(z\ge0\). Every joint experiment permits each reader’s decision and its complement, so \(H(z)\) is at least the maximum of \(y-zx\) on the hull. The experiment with probabilities \(r_k,s_k\) under the two preparations attains that lower envelope, since its segments have descending likelihood ratios. Now
\[
 B(P,Q)=\frac14\int_0^\infty \big[1-H(z)\big]\,z^{-3/2}\,dz,
\]
by integrating \(\min(Q(x),zP(x))\) in each cell, including cells with zero probability. To attain the ceiling with actual binary readers, realize each \((p_i,q_i)\) as a randomized decision on the segment label. At false-positive probability \(p_i\), interpolate between the tests taking the steepest and the shallowest segments first. Generate the outputs with those decision probabilities conditional on the common segment. This is a stochastic processing of the segment experiment, so its affinity is at least the displayed value, and the upper bound gives equality. [Bertschinger and Rauh, Proposition 16](https://arxiv.org/pdf/1401.3146#page=8)

For example, let \((p_1,q_1)=(0,4/5)\) and \((p_2,q_2)=(1/5,1)\). Each individual affinity is \(1/\sqrt5\). The hull increments are \((0,4/5),(1/5,1/5),(4/5,0)\), so the sharp joint ceiling is \(1/5\). The two terms with zero overlap represent opposing conclusive records. Partially overlapping directional errors and shared symmetric errors can therefore give very different ceilings even with individually accurate readers.

## An all-launch two-marker reversal test

Let \(|s_b\rangle=(3|b\rangle+|1-b\rangle)/\sqrt{10}\). Compare an independent record \(|E_b\rangle=|s_b\rangle^{\otimes2}\) with a coherently shared noisy record \(|E_b\rangle=(3|bb\rangle+|1-b,1-b\rangle)/\sqrt{10}\). Every individual reader reports the wrong branch in \(1/10\) of sharp preparations. On either sharp preparation the independent readers disagree with probability \(9/50\), and the shared readers always agree.

On fresh balanced preparations, flip the markers in a chosen mask **on arm 1 only** before recombining the path. With real phases aligned, the signed fringes are

| Relative-arm mask | Independent record | Shared noisy record | Either with an orthogonal lost branch tag |
|---|---:|---:|---:|
| Neither marker | \(9/25\) | \(3/5\) | \(0\) |
| First marker | \(3/5\) | \(0\) | \(0\) |
| Second marker | \(3/5\) | \(0\) | \(0\) |
| Both markers | \(1\) | \(1\) | \(0\) |

Each cell is \(\langle E_0|X_{\rm mask}|E_1\rangle\). The single-marker flip makes the shared record orthogonal to its original two-bit support. If only that marker were accessible and the aim were to maximize its fringe, leaving it alone achieves \(3/5\). The table tests the specified gates.

Randomize the mask and the input phase. For \(\phi=0,\pi\), score the binary output by its sign times \(\cos\phi\). Its expectation gives the real signed fringe, and phases \(\pi/2,3\pi/2\) give the other quadrature with the calibrated sign. Keep every launch, including defined scores for missing detections, and propagate calibration and counting uncertainty. The ideal matched-port rate in a real-fringe panel is \((1+V)/2\). Orthogonal lost tags and incoherent source mixtures make identical zero predictions on all these masks. A further measurement or return of the proposed tag is needed to tell those two explanations apart.

Chen et al. measured correlations of a system photon with fragments of a five-photon environment in a six-photon simulator. Walborn et al. measured conditional fringe and antifringe patterns by sorting coincidence detections. These are empirical examples of fragment readout and conditional erasure. The four all-launch mask predictions above are for the specified preparations and still require an experimental test. [Chen et al., Fig. 3](https://arxiv.org/pdf/1808.07388#page=3) · [Walborn et al., Figs. 4–5](https://arxiv.org/pdf/quant-ph/0106078#page=5)

Run [check_access.py](check_access.py) with Python 3.9 or later. It verifies the reversal signatures, the finite-dimension obstruction, and the ROC construction using exact rational support functions.
