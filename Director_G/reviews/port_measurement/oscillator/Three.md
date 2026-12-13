# Why the third spin setting matters

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**

## Finding

The [six-source experiment](Table.md) challenged an assumption about equal mixtures. A different experiment on the same optical input space avoids that assumption. It uses one entangled source, two choices on the oscillator and three choices on a remote spin. No trial is discarded.

| Ideal equal split | Result |
|---|---:|
| Local upper bound on the signed event score | 0 |
| Predicted score | **0.0025323263** |
| Largest fraction of the predicted probabilities explained by a local component | 0.9962015105 |
| Least possible worst-pair change in a classical local record distribution if it may depend on the distant setting | 0.0025323263 |
| Local fraction after any one spin setting is removed | 1 |

The last two cost quantities have different definitions. Their exact values follow from [the record analysis](RemoteTheory.md). They are features of a probability model. Neither is a measured rate of communication or a count of identifiable nonlocal trials.

[Proof statements](RemoteChoice.lean) · [Lean checks](check_remote.json) · [Optical calculation and countermodels](remote.py) · [Data and explicit record laws](remote.json)

**Standing.** These are theoretical predictions. The Bell inequality is [Pironio's equation (3)](https://arxiv.org/pdf/1402.6914), with labels changed. The contribution here is its use with the split oscillator, the exact transmission and setting requirements on the two-level input, and the cost and construction of competing record models. No literature priority claim is intended.

## What changed

The earlier comparison used six preparations. Its classical counterexample could encode which preparation procedure was used even when two mixtures had the same density matrix. Here all runs use **one source**. Let the oscillator laboratory be Alice and the distant reference laboratory be Bob. With independent settings chosen after distribution, preparation history alone cannot tell a local source which spin basis Bob will use.

The competing model admits arbitrary shared randomness and arbitrary preparation memories. It requires the settings to be independent of those variables, with local responses depending only on the local setting and shared or local information. Within a trial the laboratories cannot exchange messages. The optical prediction additionally assumes quantum composition, the Born rule, phase control, source and detector calibration, and the stated vacuum loss. These stipulations do not follow from the Bell bound. A colocated implementation without treatment of communication would be a test of the optical calculation only.

### One source and six setting pairs

Use the oscillator basis $|0\rangle,|e\rangle=i|1\rangle$ and a spin basis $|0_s\rangle,|1_s\rangle$. Prepare

$$|\Psi_q\rangle=\sqrt{1-q}|0,0_s\rangle+\sqrt q\,|e,1_s\rangle,\qquad q=1/16.$$

This state can be specified by starting with spin $|1_s\rangle$ and vacuum, and applying an excitation exchange with pulse area $\arcsin\sqrt q$ and appropriate coupling phase, followed by a spin flip and phase correction. For instance $H=-(a^\dagger\sigma_-+a\sigma_+)$ in the rotating frame gives the required positive imaginary amplitude. A physical source and shared phase convention remain to be demonstrated.

Alice splits the input with vacuum into fractions $\tau/2,\tau/2,1-\tau$. The first two arms are read together and the third is discarded. At equal thirds $\tau=2/3$. Choose either

- **W.** Read both momentum signs, keeping the average $W\in\{-1,0,1\}$. Opposite signs are the zero outcome.
- **D.** Read both number parities. Score a click if either is odd. On the stipulated input there is at most one photon.

Bob chooses $j=-1,0,1$. Report **yes** for the projector onto $(|0_s\rangle+jh|1_s\rangle)/\sqrt{1+j^2h^2}$ and **no** for its complement, with $h=1/5$. Fix all sign conventions and outcomes for missed reads in advance. The ideal predictions assume that each read returns a result. Discarding failures or the zero outcome invalidates the comparison.

### A bound on observable events

Write $P_j$ for the joint distribution at Bob's choice $j$ and the Alice setting named in the event. Define

$$G=P_0(D,\mathrm{no})-\sum_{j=-1}^1 P_j(W=j,\mathrm{no})
-\sum_{j=\pm1} P_j(D,\mathrm{yes}).$$

Every local model satisfies **$G\le0$**. Equivalently, by no signalling,

$$P(D)\le\sum_j [P_j(W=j,\mathrm{no})+P_j(D,\mathrm{yes})].$$

Fix a deterministic assignment. If a click would occur, consider the query $j$ equal to its assigned $W$. Its spin answer is either no, paying the first term, or yes, paying the second. All costs are nonnegative. Averaging gives the bound, including randomized strategies. There is no requirement that two preparations, machines or hidden mixtures be identical across different source procedures.

### Optical calculation

Set $k=\sqrt{\tau/\pi}$. The two sign means on the input each have off-diagonal element $k$ from integrating the vacuum and one-photon Hermite functions. Compressing to the two input levels gives

$$E_\pm=\begin{pmatrix}1/4&\pm k/2\\\pm k/2&(1+2k^2)/4\end{pmatrix},\quad
E_0=\operatorname{diag}(1/2,1/2-k^2),\qquad D=\operatorname{diag}(0,\tau).$$

These are the [prior split-port effects](Table.md) with the two opposite-sign outcomes pooled. The equal split makes the two pooled sublabels conditionally fair for every input on the code. The click location is also conditionally fair. Restoring either raw label amounts to local randomization.

For $j=0$ the positive event has probability $\tau q$ and its opposing W event has probability $q(1/2-k^2)$. Each outer setting contributes costs

$$\frac{q(1+2k^2)+h^2(1-q)-4hk\sqrt{q(1-q)}}{4(1+h^2)},\qquad
\frac{\tau qh^2}{1+h^2}.$$

Combining them,

$$2(1+h^2)G=4hk\sqrt{q(1-q)}-2q(1-\tau)-h^2[1+2q(\tau-k^2)].$$

At the declared parameters Lean verifies $G>0.0025$ from these scalar formulas. An independent reconstruction uses a 16-dimensional spin and three-arm state, direct Hermite quadrature and local projectors. A 160-bit interval calculation also checks which events determine the optimal record costs.

## Exact transmission ranges on this code

The [rank-one criterion](RemoteTheory.md) for a binary click paired with a many-outcome read yields the following classification, allowing arbitrary shared inputs on this oscillator subspace and arbitrary finite remote measurements.

| Total collected intensity $\tau$ | Fewest remote choices that can violate locality |
|---|---|
| $\tau\le\pi/(\pi+2)=0.61101547\ldots$ | None suffice. The two measurements have a common parent. |
| $\pi/(\pi+2)<\tau\le3\pi/(3\pi+4)=0.70204349\ldots$ | **Three**, with binary spin answers |
| $3\pi/(3\pi+4)<\tau\le1$ | Two suffice |

The first threshold comes from the sum of the three available rank-one click weights, $1-2k^2$. Violation for some $q,h$ above it also follows directly from the score. Choose $h=2k\sqrt{q(1-q)}/[1+2q(\tau-k^2)]$. The numerator is positive for small positive $q$ precisely when $2k^2>1-\tau$.

For a binary grouping of W with one effect having real entries $(x,y;y,z)$ and $0<x<1$, the sum of available weights is $1-y^2/[x(1-x)]$. The largest loss over groupings is $4k^2/3$, from isolating either outer sign. Isolating zero costs nothing. Thus all groupings are compatible with D through the second boundary. The [flow proof](RemoteTheory.md) rules out a violation with only two remote settings even if Bob may use many outcomes. Beyond it an incompatible binary grouping suffices by the same rank-one criterion. These thresholds concern the particular pair W and D on vacuum and one photon. The unrestricted single-mode [sign versus parity threshold](Edge.md) concerns different measurements.

## How fragile is the prediction?

**Phase memory.** Multiply the source cross terms by a real visibility $\gamma\in[0,1]$. The positive term $4hk\sqrt{q(1-q)}$ in the numerator scales by $\gamma$. At the declared settings violation requires $\gamma>0.9409543460\ldots$. The replay gives a negative score at 0.94, a positive one at 0.95, and recovery at 1. If this is a fixed phase-damping channel on the oscillator code and source and spin settings may be optimized, the off-diagonals in $E_\pm$ acquire the same factor. At equal thirds the incompatibility and Bell threshold is then $\gamma>\sqrt\pi/2=0.8862269254\ldots$. The lower value requires retuning. A random phase with zero mean removes this effect.

**Statistics.** For independent uniform setting draws, score a run $Z=+1$ on the sole positive event and $-1$ on any of the five opposing events. Score zero otherwise. Then $E Z=G/6$. Under the conditional local null, even allowing memory of earlier trials, wealth starting at one and multiplied each run by $1+0.03Z$ is a nonnegative supermartingale. Ever crossing 1,000 has probability at most 0.001 by [Ville's inequality](https://arxiv.org/abs/1808.03204). Under the ideal fixed source the predicted log growth is $6.60\times10^{-6}$ per trial. Dividing $\log(1000)$ by that drift gives about 1.05 million trials. This is a scale estimate, neither a guaranteed stopping time nor a power calculation.

**Adverse controls.** A linear program maximized the weight of deterministic local assignments under every probability entry. It agreed with the explicit simulator. Each setting deletion and each nontrivial binary grouping admitted full local weight. Restoring all outcomes and settings recovered the deficit. These are predictions and consistency checks. There is no experimental exclusion.

## Consequences for the research program

- **P1, records.** A local table independent of the distant choice cannot fit the ideal complete behavior. A choice-dependent table does fit it, and its minimum required change is quantified. This does not establish that such a table exists in nature.
- **P6 and P8, composition and causal structure.** Moving the choice away from the preparation replaces the mixture premise with testable experimental obligations concerning timing, isolation, random settings and all-trial accounting. A model that allows dependence on future choices or communication remains outside the exclusion.
- **P5 and P11, probability and observation.** Individual outcomes and Born weights remain stipulated. No laboratory data, causal separation or emergence of classical dynamics has been established.

[General proof, assumptions and replay instructions](RemoteTheory.md)
