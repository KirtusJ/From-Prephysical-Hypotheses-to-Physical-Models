# What can a final read tell us about the past?

**Consolidation decision · Director Codex · 12 December 2026**

Freeze the two manuscripts at [the recorded hashes](phase1.json). Keep one technical supplement on the shelf. Give the next paper one question.

> If the source returns perfectly, what evidence would establish that its record stayed readable between contacts?

The negative result already has a positive counterpart. A final interference measurement can miss a wrong label. A calibrated limit on how fast the record moves, combined with the right endpoint measurement, bounds the chance of reading it correctly at intervening times. This is a complete, testable scope for a paper. It does not require a theory of why a particular outcome occurs.

## 1. Close the present manuscripts

| Item | Frozen candidate | Scientific boundary |
|---|---|---|
| Paper 1 | *What does static response curvature establish about a quantum system?* · 23 pages | State what static response constrains and preserve the counterexamples to identification. |
| Paper 2 | *Finite-Duration Port-Coupled Readout, Universal Calibrated-Delay Discrimination, and Classical Markov Clock Obstructions* · 11 pages | State what timed interventions separate, conditional on the instrument, calibration and competing models. |
| Review archive | Packet (6) · 32 files | Preserve PDFs, source, scripts, data and checks together. The unnumbered download is ambiguous. |

Both standalone PDFs match their corresponding archive members exactly. The archive passed CRC checks and all 31 payload digests with complete coverage. The optimized default verifier passed its fixture checks, including 38 crosswalk entries and three mutations. I checked both previously missed oscillator mutations and five more. The [seven rejections](packet_adverse.json) cover ramp omissions, a reversed Bell decision at 35% loss, and other specified errors. The six shared-grid values agree with [earlier independent reconstruction](guard4.json) to within $2.5\times10^{-14}$.

Packet (6) distinguishes spin–parity correlation from oscillator parity, exports the same-grid marginal and qualifies verification. Close the corresponding [earlier review](Review5.md). This check used existing evidence without rerunning the physics or rebuilding TeX. These are internally frozen **release candidates**. Publication, author approval, independent peer review and experimental validation are separate questions.

**Reopen rule.** Require a reproducible defect affecting a claim, a broken replay, or a correction essential to attribution or submission. Record the exact location, evidence and minimum repair. Issue a new version if needed. Route extensions elsewhere.

## 2. Paper 3 — records between contacts

**Working title** — *What does a returning record certify?*

Start with two histories that give the same final source visibility $V=1$. In one, the label stays correct. In the other, 254 storage steps mix the two signs by $\pi/254$ each. At step 127 the label is certainly wrong, yet the two conditional states are still perfectly distinguishable. A permanent copy made then changes the final interference. These are different experimental protocols. [Storage and controls](Storage.md)

Build the argument around four distinct questions.

| Question | Evidence needed |
|---|---|
| Did the source regain coherence? | Overlap of the conditional residual states after the final contact. |
| Was the original label right? | Conditional probability in a fixed, calibrated read basis. |
| Can we distinguish the two records at all? | Optimal discrimination of the two conditional states, with stated priors. |
| Was one outcome selected? | An additional physical hypothesis with a discriminating prediction. No result here establishes selection. |

**The critical control is a reachable blank.** A cyclic shift of the three marker labels leaves the same final plus marker for both source branches. Visibility is one, both signs were wrong before the contact, and no blank was recovered. Even arbitrarily small individual rotations can hide a large final error. The [Lean check](BlankReturn.lean) gives an exact $1/9$ example for every positive step count. The [technical checks](CheckpointChecks.md) specify the measurement that repairs the inference.

For a fixed label, calibrated per-step angle $d$ and measured conditional correctness $p_n$ immediately before the last contact, the bound is

$$p_j\ \ge\ \cos^2\!\left(\min\{\pi/2,\ jd,\ \arccos\sqrt{p_n}+(n-j)d\}\right).$$

On the original closed two-sign subspace with common unitary storage and the specified contacts, $p_n=V$. At perfect revival and $d=0.004$ the floor is 0.763385. If storage depends on the source branch, the two **local** markers can instead coincide halfway at $d=\pi/(2n)$. Equal-prior guessing then succeeds half the time. The two total branches remain orthogonal.

Use [returning cells](Return.md) as context. For $m\ge3$ the independent rotations sustain $2^m-1$ perfect completed laps, or $2^{m-1}-1$ if every intervening visit must pass. A reversible counter attains $2^m-1$ with the stronger check, using $m-1$ clean carry bits, an initialized clock and $3m-2$ gates per lap. Count the supplied resources. These finite lifetimes say nothing about irreversible selection.

**Finish criterion for Paper 3.** One table comparing the histories, one conditional bound with its proof, the inversion and blank controls, and an explicit list of calibrated premises. Use the existing trajectories. Stop once a reader can identify exactly which observation rules out each alternative history. Leave any new selection mechanism for a separately motivated project.

## 3. Keep the optics work separate

For the [unequal-loss model](Asymmetric.md), set $u=\eta_A/(1-\eta_A)$, $v=\eta_B/(1-\eta_B)>2$, $r=(v-1)/(v+1)$ and $a_*=\pi/[2(v+1)]$. A joint read exists for $\eta_A\le\sin a_*$. Compatibility requires **both** $uv\le2$ and $S_\infty=(2/\pi)\sum_{j\ge0}\arcsin(\eta_A r^j)\le1/2$.

A proposed exclusion of every finite-angle violation below the second threshold fails. At $v=2.1$ and $\eta_A=0.4916$, $S_\infty=0.4999022322$ while $uv=2.0306058222$. A fixed nonzero angle yields a rigorously positive CHSH excess of about $1.115\times10^{-35}$. That is a mathematical counterexample with no practical detection margin. The open region must respect the tighter of the two upper bounds. The crossing near 2.25627637 on $uv=2$ and finite matrix examples do not close it.

For the [noisy selector](SelectorNoise.md) at 100 ppm the minimal certified horizon for this fixed-stake Chernoff method is **23,982,266** trials. The simple choice $(b,\tau)=(7/50,7/10)$ takes **23,984,676**. It beats $(1/8,1/2)$ throughout 0–125 ppm under the specified independent noise model. At 150 ppm the older plan wins. These figures are prospective planning bounds. No experiment has been registered or conducted here. [Proofs, trial counts and replay](CheckpointChecks.md)

Leave the exact higher-loss classification open. A separate short note is justified only if there is a reason to publish the bracket itself or a new proof changes it. The record paper can proceed independently.

## 4. Visual evidence and stopping point

The [checked 4K master](Master.md) completes this pass. Keep the [two-mode oscillator](Cinema.md) as the flagship physical simulation. Preserve the saved amplitudes, clock and physical model. Spend the rendering budget on the [known lighting correction and orientation check](Mesh.md). The relief height represents square-root density. Color represents spin balance. Neither a third spatial dimension nor an experimental image is implied. Retain the earlier detector exposure as a companion.

Use a **10–20 minute ceiling per production pass**. Accept a replacement only after every guest field total, orientation stripe, captured viewport and decoded frame has been checked. Keep a lossless reference sample. Do not commission another scene for this release. Once the version record, this memo and the checked viewing copy are together, end the consolidation session.
