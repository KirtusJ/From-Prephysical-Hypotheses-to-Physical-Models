# Testing two-site composition with four three-tick position records

Working research supplement by OpenAI Codex, 11 December 2026. The [two-copy witness](Finite_bias_response_and_two_site_composition.md) asks whether the signed walk can measure its required operators. The [two-walker position detector](Two_coin_position_read_at_one_contact.md) is a candidate implementation. The question belongs to OP-22 and the state, composition and empirical gates P2, P6 and P11.

## Acceptance conditions fixed before the replay

Use the recorded walk order, a fixed Hadamard coin, displacements ±1, two distinguishable walkers per laboratory, and all terminal site offsets after three ticks. Test the proposed four-walker observable on arbitrary inputs by comparing its operator to the qubit witness. Compare direct propagation with the existing path sum for a coincidence sign. Challenge the detector with an unread collision record, a complex contact, a missing contact and correlated contact settings. Preserve the cases in which an individual calibration passes and the joint detector fails. A physical selection of this apparatus is open.

## What four position records can measure

There are two sites, A and B. Each receives one labeled coin from each of two preparations. The four-coin input may have arbitrary correlations between preparations. At each site the two arrivals walk on the same line for three Hadamard ticks. They start two wells apart in the near setting, four apart in the far setting. The two laboratories have separate lines. The relative launch spacing must preserve the input coin state. Each walker reports its offset from its own launch well. We sum over the orthogonal final rails and retain every trial.

Write $s(-3)=s(1)=1$, $s(-1)=s(3)=-1$. For a coincidence phase of $-1$, the near expectation of $4s(u)s(v)$ measures $-Y\otimes Y$ on a station's incoming coins. Far from the contact it measures $Z\otimes Z$. After the first split, the near contact changes the sign on exactly one exchange mode. For fixed terminal positions and rails the last two collision flags are determined, so those later phases cancel from each position effect. The earlier [three-tick derivation](Two_coin_position_read_at_one_contact.md) gives the full two-coin calculation. Ahlbrecht et al. give a lattice contact phase as a specific model of interaction. Schreiber et al. simulated two-particle dynamics by encoding its coordinates in a photonic walk. Both are comparators for the stipulated operation. [Ahlbrecht et al., §2](reading/four_walk_position/Ahlbrecht-et-al-NJP-14-073050.pdf#page=6) · [Schreiber et al., apparatus and walk](https://arxiv.org/pdf/1204.3555#page=2)

For copy $i$ put $D_i=X_{A_i}Z_{B_i}+Z_{A_i}X_{B_i}$ and $C_i=Y_{A_i}Y_{B_i}$. The earlier [operator inequality](Finite_bias_response_and_two_site_composition.md#removing-the-independence-assumption-with-additional-settings) bounds the following score by zero whenever both one-copy marginals are separable over A and B.

$$
W=K-\langle(D_1-I)(D_2-I)\rangle+2\langle D_1+D_2\rangle-4,
\qquad K=\langle C_1 C_2\rangle.
$$

Two global settings suffice in the ideal contact model.

| Launch spacings | Score on a trial | Mean |
|---|---|---|
| Near at both sites | 16 times the product of all four offset signs | $K$ |
| Far at both sites | $-(q_1-1)(q_2-1)+2(q_1+q_2)-4$ | $W-K$ |

Here $x(u)=4(1_{u=3}-1_{u=-3})$, $z(u)=2s(u)$ and $q_i=x(a_i)z(b_i)+z(a_i)x(b_i)$, with $a_i,b_i$ the two offsets for copy $i$. The single-coin far effects at ordered offsets $-3,-1,1,3$ are $(I-X)/8,(3I-X-2Z)/8,(3I+X+2Z)/8,(I+X)/8$. Summing the 256 far outcome effects with the stated scores gives the target operator on all 16 input dimensions. The near trial score is $\pm16$ and the far trial score ranges from $-357$ to $251$. These weights amplify statistical error.

Compare independent repeats of $\rho_G=(I+XZ/2+ZX/2+YY/4)/4$ with independent repeats of $\rho_S=(I+XZ/2+ZX/2)/4$, where a Pauli word now denotes the two sites in one copy. The second state is separable. Both have the same complete far histograms. At near spacing their probabilities differ in 16 of 256 cells, each by $1/4096$ in magnitude. Their total variation distance is $1/512$. The predicted scores are $1/16$ and zero. They are expectations for these two inputs. Interpreting a positive measurement as entanglement of at least one copy requires joint uncertainty bounds on both settings and a common input ensemble.

## How the instrument can counterfeit the signal

Allow a unitary contact phase or a nondemolition contact marker. Let $\gamma$ be the overlap factor between the marked branch and the other three first-split branches. The unmarked histories must remain mutually coherent. An unread fresh orthogonal collision record at each tick gives $\gamma=0$. A bare encounter gives $\gamma=1$. Choose the two signs of the near launch spacing equiprobably and independently at A and B, with the origin shifted to preserve the labels. Reversing the spacing interchanges the marked exchange states. This cancels the imaginary exchange term in the signed mean. A shared sign across sites need not cancel its product. In normalized units the local near and far observables are

$$
N_j=a_j Z_j-(1-a_j)Y_j,\qquad F_j=Z_j,\qquad a_j=(1+\mathrm{Re}\,\gamma_j)/2.
$$

Here $Z_j=Z\otimes Z$ and $Y_j=Y\otimes Y$ are **within site** $j$. The exchange coherence is multiplied by $\mathrm{Re}\,\gamma_j$ after sign averaging, while the parallel coherence retains unit gain. Resolving these two coherences into Pauli products gives the displayed formula after the first Hadamards.

Suppose the local contact strengths may share classical fluctuations independent of the incoming state and spacing choices. Their distribution is common across settings. Write $a=\mathbb E a_A$, $b=\mathbb E a_B$, $c=\mathbb E(a_A a_B)$. The means of the normalized products in the four settings act on the ordered input correlations $Z_AZ_B,Z_AY_B,Y_AZ_B,Y_AY_B$ as follows.

| Setting | $Z_AZ_B$ | $Z_AY_B$ | $Y_AZ_B$ | $Y_AY_B$ |
|---|---:|---:|---:|---:|
| Far, far | 1 | 0 | 0 | 0 |
| Near, far | $a$ | 0 | $-(1-a)$ | 0 |
| Far, near | $b$ | $-(1-b)$ | 0 | 0 |
| Near, near | $c$ | $-(a-c)$ | $-(b-c)$ | $1-a-b+c$ |

Four trusted positive-$Z$ rail inputs give readings $(1,a,b,c)$ across these settings. Back substitution identifies $K$ when $u=1-a-b+c=\mathbb E[(1-a_A)(1-a_B)]>0$. Since $0\le a_j\le1$, this also makes the two mixed-setting denominators positive. As $u$ approaches zero, the inversion amplifies uncertainty. Maciejewski et al. found that correlated readout models could improve the accuracy of energy estimation on superconducting devices. Their Fig. 4 motivated a joint calibration control here. [Maciejewski et al., discussion of Fig. 4](reading/four_walk_position/Maciejewski-et-al-Quantum-5-464.pdf#page=13)

- **Both contacts switch together.** Give the contacts phase zero or $\pi$ with equal probabilities. For four independent pure coins with Bloch vector $(1,0,1)/\sqrt2$, the true score is zero. Both separate calibrations give $a=b=1/2$. Imposing $c=ab$ makes the same position data yield **a false score of $1/4$**. Measuring the actual $c=1/2$ restores zero.
- **The contacts alternate.** Exactly one contact supplies $\pi$ on every trial, with each site active half the time. Now $a=b=1/2$, $c=u=0$. All 256 cell probabilities for the repeated graph and separable preparations agree in **each** of the four near/far settings. The failure persists even when the detector retains every position.

## What full local calibration can certify

Consider a different uncertainty class. Each station has a stable, normalized, real symmetric positive-operator-valued measure on its two coins. Its 16 effects are otherwise unknown. The joint near effects factor across stations, the far readout is trusted, and the probe states are known. Detector tomography uses known probes and positivity to constrain each effect. Product probes on real two-level systems leave one joint direction invisible. [Lundeen et al., Eq. 5](https://arxiv.org/pdf/0807.2444#page=2) · [Hardy and Wootters, §4.4](https://arxiv.org/pdf/1005.4870#page=10) · [Prasannan et al., Eq. 7](https://arxiv.org/pdf/2102.01450#page=3)

For each station, cross $|0\rangle,|1\rangle,|+\rangle$ independently on the two inputs. Exact agreement of all nine full histograms with the nominal near detector fixes the nine components in $\{I,X,Z\}^{\otimes2}$. The space of real symmetric four-by-four matrices has dimension ten, so each effect can differ only by $eY\otimes Y$. Each of the twelve cells with an extreme offset has a product of $X$ eigenvectors in its nominal kernel. Its probability remains zero for that product by linearity. Positivity then keeps that vector in the kernel, forcing $e=0$ since $Y\otimes Y$ is invertible.

For the remaining four cells $u,v\in\{-1,1\}$, the coefficient of $Y\otimes Y$ in $64E_{uv}$ is $-4uv$. For each positive definite nominal effect, the determinant of $64E_{uv}+suv(Y\otimes Y)$ equals $(s+4)^2(s^2-24s+16)$. Conjugating the pencil by $(64E_{uv})^{-1/2}$ reduces positivity to $I+sG\succeq0$. Its interval containing zero is $[-4,12-8\sqrt2]$. Thus each hidden coefficient retains gain $1-s/4$ between $2(\sqrt2-1)$ and $2$. The normalized signed local response is $-g_jY_j$ with $g_j$ the mean of the four gains. Either endpoint is achievable for every interior cell simultaneously, preserving normalization. For the exact ideal science readings this gives $K_{\rm obs}=g_Ag_B K=1/16$, $W-K=0$, and hence **$W\ge1/64$**.

For a finite tolerance let every cell probability on every probe be within $\eta=10^{-5}$ of the nominal value. The single-coin dual matrices of the three probes are $|0\rangle\langle0|-X/2$, $|1\rangle\langle1|-X/2$, and $X$. Their operator norms sum to $2+\sqrt2$. The visible residual per cell therefore has norm at most $(2+\sqrt2)^2\eta<12\eta$. Positivity requires $E+12\eta I+eY_j\succeq0$. Exact rational matrix tests exclude both $e=\pm1/128$ for extreme cells and interior gains $4/5,21/10$. Convexity bounds the compatible shifts between each pair of excluded endpoints. In the signed local observable this gives $17/40<g_j<99/40$ and residual norm at most $r=768\eta$. The joint residual norm is at most $2(99/40)r+r^2$. At the exact ideal science means the worst-case lower bound on $W$ therefore exceeds **0.0039**. In an experiment one must insert simultaneous confidence bounds on the calibration and science data, propagate far-read uncertainty, and account for loss and routing. No such data were collected. Real product probes alone do not establish that the devices are real or factor across stations.

## A counterfeit that passes every separate calibration

Drop station factorization while keeping the exact nominal mean effects at each station. Prepare $P_A=|00\rangle\langle00|$, $P_B=|++\rangle\langle++|$ on the two arrivals at each site. These four independent coins have $W=0$ and $W-K=0$. Give both near detectors the same fair hidden sign $\theta$. In an interior cell let the conditional local effect be $E_{uv}+\theta uvP_j/64$. Keep the twelve outer cells and the far readout nominal. Each conditional set sums to the identity. For $64E_{uv}-P_j\succeq0$ the rank-one update criterion is $\operatorname{tr}[(64E_{uv})^{-1}P_j]\le1$. The four values are $9/16$ throughout at A and $1/4,1/2,1/2,1$ in some order at B. Thus these are legitimate real detectors in each hidden mode. The mean of every single-station effect equals $E_{uv}$ exactly, on **every** local input.

Conditionally the normalized flag is $-Y_j+\theta P_j/4$. Jointly the averaged flag product therefore measures $Y_A Y_B+P_A\otimes P_B/16$. On the specified product input, the ordinary analysis reports **$W_{\rm obs}=1/16$**, the entire ideal graph-source score. This construction reproduces the scalar score and every separate calibration. It makes no equality claim about all graph-source science bins. A joint calibration with all four coins in $|0\rangle$ measures $1/64$ in the normalized near flag product, versus zero for the nominal apparatus. This one probe detects this particular failure. General certification against shared detector modes still needs an adequate joint calibration or justified factorization.

## Disposition and replay

**Supported in the specified model.** A joint record of four labeled walkers at two launch spacings implements the marginal-entanglement score. **Conditional as an instrument.** Known preparations, a common source across randomized settings, stable labels, a probability rule and a calibrated pair of detectors supply the operational meaning. The explicit shared-contact controls show how that meaning can fail. Selecting or deriving those inputs from the proposed primitive, and empirically testing the apparatus, remain open.

Run `python -B Director_G/check_four_walk_position_witness.py` with SymPy and NumPy. The [checker](check_four_walk_position_witness.py) compares direct amplitude propagation with the earlier native path tables, reconstructs the witness operator, enumerates the failed controls and tests positivity cell by cell. Run `lean WalkPositionPanel.lean` from `Director_G/lean` on Lean 4.19.0. The [formal result](lean/WalkPositionPanel.lean) verifies the four linear readings identify the four coordinates in integer units under the three nonzero-coefficient hypotheses, and verifies the missing coordinate under alternating contacts. Clearing common denominators covers rational calibrations and rational coordinates. The real-valued inversion follows by the same back substitution. The walk dynamics and the positive-effect bounds are outside that Lean result. The external literature identifies comparable operations and experiments. [Consulted editions and attachments](reading/four_walk_position/README.md)
