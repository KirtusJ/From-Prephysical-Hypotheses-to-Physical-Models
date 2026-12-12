# Photonic records and access to their phase

**G6 candidate ontology — givens and stipulations.** A four-photon source produced two observations on separately measured copies of each preparation. Reading one photon in the computational basis predicted the other three with small error. Measuring all four in suitable phase bases revealed coherence between the two branches. The record errors bound how much phase contrast can survive when specified photons remain outside coherent control. The observations concern accepted fourfold events. They leave open how long a physical record can be retained or how many observers can read it in succession.

## A four-photon table with both readings

Ruiyang Chen and colleagues fused two path-encoded photon pairs on a chip. A successful read required one photon at each of four qubit outputs. Supplementary Table S1 gives sixteen integer outcome counts for each of five analyzer settings at each of two pump powers. The authors describe them as fourfold counts, supply integration times of 10 s and 3 s per setting, and describe the coincidence window as 2 ns in their loss analysis. The table specifies no subtraction or gain adjustment. This replay uses the table as printed. Version 3 is dated July 20, 2026. The record inspected is a preprint with the numerical table in its source. The data statement anticipates a later Zenodo deposit. [Preprint, Fig. 4 and Supplementary Table S1](https://arxiv.org/abs/2606.26910v3) · [Versioned source with SI.tex](https://arxiv.org/src/2606.26910v3)

Designate photon Q1 as the pointer. Each other photon predicts its computational-basis result by reporting its own bit. The three observers here are possible readers of distinct photons in one joint detection. The table contains the direct joint outcomes, including disagreements. The mutual information entries are empirical Shannon estimates in bits. They are computed separately from each two-photon marginal of the computational setting.

| Pair-generation probability | Pointer counts $+,-$ | Q2 agrees / MI | Q3 agrees / MI | Q4 agrees / MI | All agree | Majority agrees |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.012 | 172, 140 | 306/312 · 0.8767 | 308/312 · 0.9079 | 308/312 · 0.9079 | 302/312 | 309/312 |
| 0.026 | 259, 228 | 448/487 · 0.5951 | 454/487 · 0.6396 | 466/487 · 0.7426 | 427/487 | 460/487 |

The four phase settings use $M_\theta=\cos\theta\,X+\sin\theta\,Y$ at every site, for $\theta=0,\pi/4,\pi/2,3\pi/4$. The alternating average of their four product parities is $C=2\operatorname{Re}\rho_{0000,1111}$. With $P=p_{0000}+p_{1111}$ from the separate computational setting, the GHZ fidelity is $(P+C)/2$. The calculation treats each power as a separate ensemble and assumes stable preparation and calibrated readout across the five settings. [Measurement equations and counts](https://arxiv.org/pdf/2606.26910v3)

| Pair probability | Four phase-setting denominators | Four signed parities in phase order | $P$ | $C$ | GHZ fidelity |
| --- | --- | --- | ---: | ---: | ---: |
| 0.012 | 239, 274, 262, 263 | +0.91632, −0.91971, +0.91603, −0.91635 | 0.96795 | 0.91710 ± 0.01239 | 0.94253 ± 0.00795 |
| 0.026 | 284, 330, 407, 498 | +0.83099, −0.85455, +0.83784, −0.84739 | 0.87680 | 0.84269 ± 0.01415 | 0.85974 ± 0.01027 |

Uncertainties here are plug-in counting standard errors conditional on independent multinomial measurements per setting. At a setting with measured parity $m$ and $N$ counts we use $(1-m^2)/N$ for its variance. The low-power result reproduces the authors’ $0.943(8)$. Optical loss, basis-dependent selection, drift and uncertainty in instrument calibration would require additional measurements. The population read and the four phase reads consumed different detected quartets.

## What losing a record would imply

For a lost subset $L$ of Q2–Q4, let $n_{sx}$ count computational-basis events with pointer $s$ and lost bits $x$. The Bhattacharyya upper bound on recovered phase contrast is

$$
B_L=2\sqrt{p_0p_1}\sum_x\sqrt{p(x|0)p(x|1)}
   =\frac{2}{N}\sum_x\sqrt{n_{0x}n_{1x}}
$$

at the empirical frequencies. For an underlying state, write $K$ for the off-diagonal pointer block on the retained photons after tracing over $L$. Then $D(\rho,Z_1\rho Z_1)=2\lVert K\rVert_1\le B_L$, and $D(\rho,\Delta_{Z_1}\rho)=\lVert K\rVert_1\le B_L/2$, where $D$ is trace distance, $Z_1$ flips the relative phase and $\Delta_{Z_1}$ dephases the pointer. To see the bound, resolve the lost photons in the computational basis in a purification and trace them out. The trace norm of each off-diagonal contribution is at most $\sqrt{p_{0x}p_{1x}}$ by Cauchy–Schwarz, and the triangle inequality adds the contributions. It bounds the best phase discrimination on everything retained and therefore bounds the fringe amplitude accessible by phase-blind recombination. [Access theorem and measurement assumptions](access.md)

| Lost photons | None | Q2 | Q3 | Q4 | Q2,Q3 | Q2,Q4 | Q3,Q4 | Q2,Q3,Q4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $p=0.012$ | 0.99473 | 0.18579 | 0.15169 | 0.15169 | 0.10726 | 0.10726 | 0.07585 | 0.07585 |
| $p=0.026$ | 0.99797 | 0.54226 | 0.50257 | 0.40288 | 0.44022 | 0.36345 | 0.28230 | 0.27805 |

These are plug-in values. An unobserved cell contributes zero to the estimate even when its population probability is positive. The experiment did not physically discard each specified subset and scan the surviving fringe. With all photons available the measured global witness gives the lower bound $D(\rho,Z_1\rho Z_1)\ge|C|$, namely 0.91710 or 0.84269 at the two central values. Distance to a pointer-dephased state is at least $|C|/2$, or 0.45855 and 0.42134. These statements use the algebraic action of the phase flip on the observable. Each refers to the accepted ensemble under the stated optical model.

A conservative finite-count bound follows from a fixed decoder that uses only $L$. Pool its readout into a prediction for Q1 and let $e$ be the probability of error. Cauchy–Schwarz on the joint correct and error probabilities gives $B_L\le2\sqrt{e(1-e)}$. For the three single-photon predictions and three-photon majority the table gives simultaneous one-sided 95% confidence bounds *across these four rules and both powers*. Each error upper endpoint $u$ uses exact binomial inversion at tail probability $0.05/8$. All endpoints fall below one half, so $2\sqrt{u(1-u)}$ is a valid upper contrast. This coverage assumes independent accepted trials with a common error probability for each rule and power, and representative detection of the indicated state. Bonferroni coverage permits correlations between decoders on the same trials.

| Decoder using lost photons | Errors / 312 | Upper $e$ | Upper contrast | Errors / 487 | Upper $e$ | Upper contrast |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q2 | 6 | 0.04835 | 0.42902 | 39 | 0.11587 | 0.64014 |
| Q3 | 4 | 0.03884 | 0.38641 | 33 | 0.10144 | 0.60381 |
| Q4 | 4 | 0.03884 | 0.38641 | 21 | 0.07170 | 0.51598 |
| Q2,Q3,Q4 majority | 3 | 0.03381 | 0.36149 | 27 | 0.08674 | 0.56291 |

### A check against an overinterpretation

The diagonal state with the sixteen observed population frequencies reproduces *all computational-basis marginals*. Adding only $(C/2)(|0000\rangle\langle1111|+|1111\rangle\langle0000|)$ also fits the measured combined coherence. This second matrix is positive at each power because $|C|\le 2\sqrt{p_{0000}p_{1111}}$; the right sides are 0.96538 and 0.87504. The two constructed matrices give identical statistics for every measurement on every proper subsystem because tracing out any single photon kills the corner operator.

That last identity holds between the two constructed matrices. Their match to the experiment uses the population table and, for the coherent completion, the combined phase contrast. Each construction predicts unbiased single-photon marginals in all four equatorial settings. Table S1 actually gives 97 plus outcomes among 262 for Q2 at $\pi/2$ at low power and 291 among 498 for Q1 at $3\pi/4$ at high power. The respective two-sided fair-binomial probabilities are 0.00003168 and 0.00019348. Both are below $0.01/32$ after allowing for the 32 single-photon marginals examined, under independent representative sampling. This challenges the simple completion as a fit to the entire table. Possible explanations include state imperfections and measurement bias. A reconstruction of every observed proper subsystem would need to account for those marginals as well.

## Experiments designed to test Quantum Darwinism

Ming-Cheng Chen et al. separately investigated one system photon and five environmental photons. They compared controlled rotations of $(180,180,180,180,180)^\circ$ and $(180,180,180,72,100)^\circ$. They report roughly 700 sixfold coincidences per setting across $3^6=729$ Pauli settings, a reconstructed state with its eigenvalues adjusted for positivity, and target fidelities $0.859\pm0.002$ and $0.703\pm0.004$. They evaluated the fragment quantities from reductions of those reconstructions. The unit distinguishability of the first target’s ideal records and reduced distinguishability of the last two fragments in the second target are explicit preparation choices. Their posted source contains the manuscript and four figures. We checked the stated procedure and reported fidelities and have not re-estimated either from a sixfold event table. [Science Bulletin 64, 580–585 (2019)](https://doi.org/10.1016/j.scib.2019.03.032) · [Primary source and figures](https://arxiv.org/abs/1808.07388)

Ciampini et al. used *two photons* and four logical qubits encoded in polarization and path. The star graph is locally equivalent to four-qubit GHZ. The reported tomographic fidelities for the star and diamond were $0.910\pm0.007$ and $0.91\pm0.01$. The journal version distinguishes 32 correlators from 128 measurement projections for the restricted star reconstruction. Its Eq. (13) prints eigenvalues with sum $2P-1$ for a trace-one two-branch matrix; the sum must be one. For a population $P$ and coherence $c$, the correct eigenvalues are $(1\pm\sqrt{(2P-1)^2+4|c|^2})/2$. At $P=1/2,c=0$ these are both $1/2$. This checks the displayed formula only. We did not reconstruct their figure from raw counts. No linked correction was found in the publisher and Crossref records checked. [Physical Review A 98, 020101(R) (2018)](https://doi.org/10.1103/PhysRevA.98.020101) · [Publisher’s version, Eqs. (12)–(13) and Figs. 4–6](https://pureadmin.qub.ac.uk/ws/files/161849361/Experimental_signature_of_quantum_Darwinism_in_photonic_cluster_states.pdf)

Run `python check_optics.py` in this directory to replay the transcribed table. Passing `--source PATH` with the arXiv v3 source tar verifies the entire supplementary TeX member by SHA-256 and compares each of the 160 entries against the transcription.
