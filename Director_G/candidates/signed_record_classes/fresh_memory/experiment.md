# Two-interval memory in a superconducting qubit

**Partial v0.1 · comparison with measured data.**

**Count-level follow-up, 11 December.** Undoing the outcome-dependent preparation labels recovers 9,216 reports at every physical UQ setting. The earlier marginal varies with the later measurement label. A finite-sample exclusion and two exact alternatives now delimit what follows if the nominal launch count and stipulated readout model apply. The spectral figures below remain descriptive properties of the archived fit. [Physical counts, scope and witnesses](registered_counts/README.md)

**G6 candidate ontology — givens and stipulations.** Giarmatzi et al. measured a corner transmon at the University of Queensland across two 97 ns free-evolution intervals with a nearby coupled transmon. Their public archive allows separate checks of a conditional count, temporal entanglement, and the spectrum relevant to the pure-memory bound. The experiment characterized the processor's native noise. It did not impose fresh, independent dephasing on each interval or certify the purity of the total environment. [Published experiment, protocol and Table 1](https://quantum-journal.org/papers/q-2025-12-18-1952/) · [Pinned author deposit](https://github.com/Christina-Giar/NMN-tomo/tree/154235f8bbf5e70eb71c325370a67b1894490452)

## A conditional count anyone can check

The experiment prepares a Pauli eigenstate at A, measures at B, rotates the measured qubit, and measures again at C. A fixed rotation after B prepares one of two states according to the measurement outcome. The authors assign the re-prepared state using the reported B bit. Their notebook reads the two digits as B then C. For two all-Z rows, hold the assigned preparation at B fixed to Z+ and keep the reported B=0 bin. [Count file](https://github.com/Christina-Giar/NMN-tomo/blob/154235f8bbf5e70eb71c325370a67b1894490452/NMN_lab_rslts.json) · [Authors' decoding, function `exp2probs`](https://github.com/Christina-Giar/NMN-tomo/blob/154235f8bbf5e70eb71c325370a67b1894490452/All%20codes.ipynb)

| File row | B=0, C=0 | B=0, C=1 | C=1 given B=0 | Four-bin row total |
|---|---:|---:|---:|---:|
| `zp,z,zp,z` | 8,062 | 241 | 241/8,303 = 2.903% | 9,384 |
| `zm,z,zp,z` | 1,448 | 146 | 146/1,594 = 9.159% | 9,305 |

The 6.257 percentage-point difference is a count-level example of dependence on the earlier preparation. A history-independent second channel with an ideal measurement and the same actual re-prepared state predicts equality. A correlated classical environment, an imperfect B readout that leaves different mixtures in the two selected bins, and drift across settings each break that inference. The file contains 324 aggregate rows with four-bin totals from 8,189 to 10,243. The protocol reports 16,384 shots per physical sequence. The selected fractions use their own denominators. The deposit provides neither trial ordering nor an optical all-herald/loss count. [Methods and error-estimation appendix](https://arxiv.org/abs/2308.00750)

## What the full process reconstruction adds

The authors fitted a positive, causally constrained 16-by-16 process matrix. Divide the deposited `Wph_uq_9797` by its trace 4 and group the two interval spaces as `A_out B_in | B_out C_in`, of dimensions 4 and 4. Independent diagonalization gives the following. [Physical matrix archive](https://github.com/Christina-Giar/NMN-tomo/blob/154235f8bbf5e70eb71c325370a67b1894490452/Ws/Wphys_all.mat)

| Quantity | Reconstructed UQ matrix | Published Table 1 |
|---|---:|---:|
| Mutual information of interval spaces, natural logarithms | 0.230118 nats | 0.2318 ± 0.0080 |
| Negativity across the same cut | 0.021657 | 0.0215 ± 0.0024 |

Mutual information detects departures from a product of the two channels, including classical correlations. The partial transpose has eigenvalues −0.013812, −0.005709 and −0.002137 below zero. A classical register passed between the two intervals gives a separable process across this cut under the authors' trusted quantum-instrument model. Under that model the negative partial transpose witnesses a coherent memory contribution. For the fitted state alone, let H be the partial transpose of the projector onto this negative eigenspace. Every positive-partial-transpose state has nonnegative mean H, while the fit has mean −0.021657. Dividing by the spectral width of H gives a **0.015486 lower bound** on trace distance to this comparison class. [Quantum-memory criterion](https://quantum-journal.org/papers/q-2021-04-26-440/)

### Applying the finite pure-memory bound

In the normalized Choi experiment one can imagine feeding in halves of two independent Bell pairs, retaining their partners and both interval outputs. A closed sequential unitary with a pure initial environment of dimension D leaves a joint pure state. Tracing out just that environment leaves rank at most D. Initial environment rank r raises the ceiling to Dr. Unrecorded resets, ancillary sources, controller randomness and loss add discarded degrees of freedom. The published tomography reconstructs the Choi state from different settings on separate shots.

For each k the sum of the fitted state's eigenvalues below the largest k equals its minimum trace distance to a normalized state of rank at most k. Measuring the complement of the comparison state's support gives the lower bound. Renormalizing the restriction of the fitted state to its leading k eigenvectors attains it.

| Maximum rank k | Minimum trace distance from fitted state |
|---:|---:|
| 2 | 0.294517 |
| 4 | 0.149592 |
| 8 | 0.015176 |

These margins quantify the calibration a hardware claim would need. For example, a trace-distance confidence radius strictly below 0.294517 for the true normalized Choi state would exclude a closed pure-start two-dimensional environment under these assumptions. The paper supplies credible intervals for mutual information and negativity alone. Its bootstrap models sampling and readout error, with stated UQ correct-report probabilities of 0.964/0.914 at B and 0.945/0.912 at C for plus/minus. The authors explicitly leave hardware systematics such as gate miscalibration outside that calculation. Their long-wait preparation and the single nearby transmon do not independently bound all hidden degrees of freedom or their initial rank. [Error model and hardware description](https://arxiv.org/abs/2308.00750)

An optical control illustrates the distinction. Bernardes et al. sent one member of a photon pair through four voltage-controlled liquid-crystal cells and used the random emission time to sample programmed Pauli rotations. Correlations between the rotations led to signatures of non-Markovianity in process tomography and, in part of the scan, a recovery of concurrence. Their apparatus implements the correlations with a classical voltage schedule. A revival measured in detected coincidences therefore cannot, by itself, certify a pure, finite memory. [Experimental implementation and Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4667253/)

Run `python check_experiment.py` with Python, NumPy and SciPy. The checker reads the two digest-pinned files directly into memory. For offline replay, give `--data-dir DIRECTORY` containing `NMN_lab_rslts.json` and `Wphys_all.mat`. It recomputes the two selected count fractions and all matrix point estimates above. The authors' physical fit and bootstrap remain distinct steps. [Replay](check_experiment.py)
