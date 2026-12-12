# G6 candidate ontology — givens and stipulations · counting both output ports

**Partial signed-record candidate v0.1, 11 December 2026.** An ordinary coherent optical field reproduces the three-symbol experiment's ideal **85.36% fraction of power** at the designated output. A bright pulse can also trigger a threshold detector with probability near one. The proposed test records the other port and whether the pulse at the designated port triggered two counters. It has not been performed here. [Stipulations](../README.md) · [Original port test](../record_read/README.md#a-more-direct-eraser-test)

## One record per herald

An upstream herald opens a fixed gate. A fresh, independent, fair choice applies cyclic shift +1 or +2 on the first of two balanced interferometer arms. The coherent comparison prepares marker states $|0\rangle$ and $(|1\rangle+|2\rangle)/\sqrt2$ on the respective arms. After recombination split the designated plus port into counters A and B, with vacuum at the spare splitter input. Monitor the complementary minus port with D. Preserve the shift and the three bits A, B, D for **every** herald.

| Recorded gate | Score $f$ | Plus coincidence $c$ |
| --- | ---: | ---: |
| All counters quiet | 0 | 0 |
| Any plus click, D quiet | +1 | 1 if A and B both click |
| D clicks, with any plus record | −3 | 1 if A and B both click |

Write $F=\mathbb E f$ and $C=\Pr(A\cap B)$, counting triples in $C$. The physical alternatives specified below obey

$$F\le 2\sqrt C-C.$$

For a coherent **single excitation**, both shifts give plus probability $q=(1+1/\sqrt2)/2$. With common end-to-end efficiency $\eta$ and no spurious clicks, each herald gives a single plus click, a minus click, or a miss. Thus $C=0$ and $F=\eta(4q-3)=\eta(\sqrt2-1)$. Every positive common efficiency separates the population predictions. Small efficiency means a smaller absolute margin and greater sensitivity to calibration and sampling. The earlier 87.87% yield threshold applied to a different statistic using just the designated port.

## The physical null and its proof

**Indivisible marks.** On a single assignment, at most one shift matches the definite marks. A mismatched shift has plus probability $1/2$, and a matched shift has plus probability at most one. Their mean is at most $3/4$. Permit arbitrary batches. Assume the loss can be represented by a retained subset fixed before the shift, with one preselected representative per nonempty batch whose $3/4$ law survives the herald and selection. Common thinning independent of settings and potential outputs suffices. When the representative goes minus, D must register. When it goes plus, the score is at most one. The mean hard-component score is at most $4(3/4)-3=0$. Empty batches contribute zero. No independence among the hard particles or their final splitter outcomes is required.

**Ordinary classical light.** Allow statistical mixtures of coherent optical fields, meaning a nonnegative Glauber–Sudarshan distribution. Given the field and gate conditions, the balanced plus counters independently click with the same probability $s$. Then $C_b=\mathbb E s^2$ and the probability of any background plus click is $2\mathbb E s-C_b\le 2\sqrt{C_b}-C_b$. This permits arbitrarily fluctuating brightness and upstream heralding that preserves these conditional responses. [Sperling, Vogel and Agarwal, Eqs. (5)–(13)](https://arxiv.org/pdf/1202.5106#page=2)

**Simultaneous components.** Suppose hard and background bits combine by inclusive OR. Adding a minus click can only lower the score or leave it unchanged. Adding a plus click can increase it by at most one. Every background coincidence survives in the recorded data. Therefore $F\le0+\Pr(\mathrm{any\ background\ plus})$ and $C_b\le C$. Monotonicity on $[0,1]$ gives the stated bound even for correlated components with the stipulated marginal laws. A fixed coherent pulse with minus dark attains the envelope when each plus counter has click probability $\sqrt C$. Coherent cancellation between purported components, detector vetoes and backgrounds that alter the hard routing law require a different model.

**Unequal responses.** Suppose the conditional probabilities $a,b$ obey $a\le Rb,\ b\le Ra$ for every admitted field. Put $\kappa=4R/(1+R)^2$. Then $\kappa(a+b)^2\le4ab$. Conditional independence, averaging and the same OR argument give $F\le\min(1,2\sqrt{C/\kappa}-C)$. The same ratio bound on the two detected Poisson means suffices by concavity of $1-e^{-x}$. Calibration must cover coherent superpositions, polarization, spectrum, gate timing and brightness in the admitted modes. Alternatively, if $|a-b|\le\delta$ and the conditional coincidence is at least $ab-\gamma$, then $F\le\sqrt{4C+\delta^2+4\gamma}-C$. The [Lean certificate](PortCountBound.lean) checks the finite patterns and the weighted finite-mixture proof of the absolute-error inequality. The same bounded-expectation argument extends to integrals. The ratio version has a separate exact rational replay.

## Attempts to counterfeit the result

* **A hidden mode passes ordinary balance checks.** Let A accept $(|0\rangle+|1\rangle)/\sqrt2$ and B accept $(|0\rangle-|1\rangle)/\sqrt2$ in a two-dimensional nuisance space. Each basis probe splits evenly. An equal mixture of coherent pulses in the two superpositions instead lights just one plus counter per pulse. Use the actual target power ratio with plus mean $\ln2$ and minus mean $(3-2\sqrt2)\ln2$. A and B each click on one quarter of all heralds and $C=0$. Yet $F=3.5\,2^{-(3-2\sqrt2)}-3=0.10756$. A verified mode filter or calibration on every admitted superposition matters.
* **Differential loss suffices.** For a hard singleton with plus probability $3/4$, efficiencies $\eta_+,\eta_D$ give $F=3(\eta_+-\eta_D)/4$ and $C=0$. At $(1,0.99)$ the false score is 0.0075. Trace the relative transfer under representative preparations in both arms and shifts. Even a herald produced before the shift can select a hidden response seed that favors plus.
* **Isolated gate tomography misses a phase.** $X^k$ and $e^{i\theta_k}X^k$ induce the same channel on an isolated three-state system. When only one arm is shifted, its contrast becomes $\cos\theta_k/\sqrt2$. Choosing $\theta_1=0,\theta_2=\pi$ cancels the mean contrast. With common efficiency and mean cosine $v$ across the two settings, the single-excitation score is $\eta(\sqrt2 v-1)$. A phase reference through each of the actual paths is needed.
* **A finer signed assignment reproduces the target exactly.** Represent the first arm by one positive elementary term of strength $\sqrt2$, and the second by two positive unit terms in labels 1 and 2. The square rule gives the two ports weights $4\pm2\sqrt2$ after either shift. Sample one port in proportion to its weight and apply common loss. The resulting records equal the comparison, including zero plus doubles. The single-outcome sampling rule is an added postulate. Even a successful test would leave this finer assignment open.

## Measured components and a source discrepancy

Qianke Wang, Jun Liu, Dawei Lyu and Jian Wang implemented both cyclic shifts on a three-dimensional single-photon spatial mode. Their process fidelities were 98.4(2)% for $X$ and 98.1(6)% for $X^2$. The source anticorrelation and gate reconstructions were separate measurements. They establish working component operations. Neither number fixes the arm-relative phase or gives the joint three-counter histogram. The unmodified article accompanies this record under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Article reading copy](Wang_et_al_2024.pdf) · [Published Fig. 3](https://doi.org/10.1038/s41377-023-01336-7) · [Supplementary Fig. S3](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41377-023-01336-7/MediaObjects/41377_2023_1336_MOESM1_ESM.pdf#page=4)

Grangier, Roger and Aspect measured beam-splitter anticorrelation and made a separate interferometer scan. In Aspect and Grangier's retrospective, the second cascade row gives nine double clicks in approximately 152,564,000 herald gates, estimated from the printed trigger rate and time. Independent clicks would give 50.73 coincidences from the rounded rates, against the printed 50.8. Exactly one counter clicked on approximately **0.1161% of all gates**, or **99.9949% among gates with any click**. The second attenuated-diode control gives 153 double clicks against 142.73 from its rates. These runs lack the randomized shifts and minus record needed to compute $F$. [Original report](https://courses.physics.illinois.edu/phys513/sp2019/reading/week1/GrangierSinglePhoton1986.pdf) · [Retrospective tables 10.2 and 10.3](https://jointlab.upol.cz/cernoch/ZSFX/Chapter10.pdf#page=28)

**One exposure lost a digit between sources.** We reconstructed all fourteen retrospective rows. The first cascade row prints a duration of **1,200 s**. Its trigger and two singles rates (4,720/s, 2.45/s and 3.23/s) would then predict **2.012** independent coincidences. Its own last column gives **25.5**, with six observed. These denominators put the row on opposite sides of the independent-click prediction. Grangier's September 1986 doctoral thesis prints **15,200 s** for that same row. The thesis exposure and printed rates give **25.48**, resolving which earlier value supports the result. A later retelling repeats 1,200. We preserve the retrospective as printed and use the thesis for the duration. At 20,400/s, even the thesis rates give 201.6 against a printed 204. The unrounded counts needed to explain the smaller discrepancy are unavailable here. [Thesis, Table II-3, printed p. 103](https://pastel.hal.science/tel-00009436v1/file/tel-00009436.pdf#page=115) · [Later retelling, PDF p. 46](https://research.physics.illinois.edu/QI/Photonics/papers/My%20Collection.Data/PDF/Time-multiplexed%20methods%20for%20optical%20quantum%20information%20processing.pdf#page=46) · [Table extractor](read_detector_tables.py)

## Verification and disposition

The [analysis program](check_port_counts.py) accepts two rows of eight integer counts, one per shift, in bit order ABD from 000 through 111. It computes $F$, inclusive $C$, and a conservative simultaneous confidence comparison. Its statistical calculation assumes independent identically distributed herald trials, fair randomized settings, a predeclared sample size, stable calibration and no reselection. It combines a one-sided Hoeffding bound on the mean score (range four) with exact binomial inversion for zero coincidences, or a second Hoeffding bound when coincidences occur. Each tail uses half the requested joint error. Calibration uncertainties need their own coverage.

**Design illustration only.** In 100,000 hypothetical heralds at about 10% common efficiency, take 8,536 plus singles, 1,464 minus singles, 90,000 misses and zero doubles. At simultaneous 95% coverage the lower score is 0.02426 and the balanced null at the coincidence upper limit is 0.01211. Changing 500 misses into triple clicks makes the comparison fail. These are synthetic counts used to check the method.

The table reader verifies the 2013 chapter digest before extraction. Its optional thesis argument verifies the separate scan and recomputes the result from the duration read visually on p. 103.

```text
python -OO check_port_counts.py
python -OO check_port_counts.py observed_counts.json --alpha 0.05 --balance-ratio 1
python -OO read_detector_tables.py aspect-chapter.pdf --thesis grangier_thesis.pdf
lake +leanprover/lean4:v4.19.0 env lean PortCountBound.lean
```
 The model replay checks the 64 possible pattern combinations, 15,033 exact field mixtures and favorable and adverse controls. Compile PortCountBound.lean in Lean 4.19.0 with mathlib. Same-family reviewers independently challenged photodetection and selection, located the thesis and checked the finite-score proof. Publisher records and Crossref metadata were checked for the cited detector and gate papers. No relevant formal correction surfaced in that search. The historical discrepancy is established by comparing the original tables.

**Disposition.** The inequality is a conditional prediction. The physical status of elementary arms, the origin of a single recorded outcome and the relative loss law remain open. All thirteen physical identification gates remain open.
