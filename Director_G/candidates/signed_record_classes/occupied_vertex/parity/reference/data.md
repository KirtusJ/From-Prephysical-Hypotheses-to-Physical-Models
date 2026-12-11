# What the magic-state measurements resolve

Two experiments bear on the relative sign of the source states `T_s = (|0⟩ + s exp(iπ/4)|1⟩)/√2`, with `s = ±1`. One provides public single-preparation shots on angle-labelled settings. The other reports a joint singlet count for two nominally identical preparations. Neither experiment independently varied two unknown source signs.

## A replay from physical measurement bits

Rosenfeld et al. injected `R_y(θ)|0⟩` into a distance-three color code on Willow. In the injection-only circuit of Fig. 2, the target at θ = π/4 has Bloch coordinates (1,0,1)/√2. The Clifford change of coordinates `R_x(−π/2)` sends this vector to (1,1,0)/√2 and sends the measured X and Z axes to X and Y respectively. The hardware readouts were logical X and Z on separate shots. [Published experiment](https://doi.org/10.1126/science.aee7961) · [Open methods, Fig. 2 and supplementary section IX](https://arxiv.org/html/2512.13908v1) · [Author data and file descriptions](https://doi.org/10.5281/zenodo.17872003)

Each row below comprises 100,000 attempted shots. The raw logical bit is the parity of seven final data bits. Acceptance requires all seven detector bits to vanish, comprising four single-bit tests and three basis-dependent stabilizer parities. The replay reads the eleven measurement bits and derives these parities using the published circuit annotations. All derived detector and observable bits for these 800,000 shots agreed with the authors' separately deposited files. There is no cultivation projection in these counts. [Figure 2 archive, directory `fig2/injection/`](https://zenodo.org/records/17872003/files/fig2.zip)

| θ in full turns | Physical read basis | Raw + | Accepted | Accepted + | Accepted − |
|---:|:---:|---:|---:|---:|---:|
| 0 | X | 47,154 | 72,477 | 33,051 | 39,426 |
| 0 | Z | 87,110 | 80,040 | 79,806 | 234 |
| 1/8 | X | 70,792 | 72,655 | 59,901 | 12,754 |
| 1/8 | Z | 77,512 | 79,663 | 69,452 | 10,211 |
| 19/31 | X | 31,392 | 72,395 | 15,268 | 57,127 |
| 19/31 | Z | 20,204 | 78,679 | 7,901 | 70,778 |
| 20/31 | X | 27,105 | 72,451 | 10,297 | 62,154 |
| 20/31 | Z | 25,235 | 78,640 | 13,275 | 65,365 |

Both tomography components are positive at 1/8 turn and negative at each of the two measured settings bracketing the antipode at 5/8 turn. That precise antipodal setting is absent from this archived injection-only sweep. At the positive target the X and Z cuts retain 72.655% and 79.663% separately. The authors show that coherent errors and different tomography cuts can produce an apparent Bloch norm above one. A joint state fidelity would require more assumptions than these two proportions. [Fig. 2 and supplementary section IX](https://arxiv.org/html/2512.13908v1)

To reproduce using Python 3.11 or later, extract `fig2/injection/` from the linked archive and run the following command from this note's directory. The verifier pins the SHA-256 of each input. The raw `measurements.csv` digest is `334906be9413be03ab714d9311dbb4dcaf87e197db839faf4819f975e5d46ca8`.

```text
python read_experiment.py path/to/fig2/injection --cross-check
```

## A two-copy count from an ion processor

Daguerre et al. prepared the equatorial T state on Quantinuum H2-1. Their one-copy Pauli runs and two-copy Bell run each used 10,000 attempts. Per copy, four qRM Z stabilizers and five flags had to pass, as did the X syndrome calculated from the 15 qRM data measurements. A lookup table corrected the final seven-qubit Steane block (EC). The stricter analysis kept only trivial Steane syndromes (ED). A qRM logical X outcome set a software Z correction, which reverses the read sign for X and Y. In the two-copy check both blocks had to pass. The frame correction to the control's logical X is the XOR of the two frame bits. [Published paper, Eq. 4, Fig. 5 and Appendix B](https://harvest.aps.org/v2/journals/articles/10.1103/dck4-x9c2/fulltext)

| Readout | EC accepted | EC value | ED accepted | ED value |
|---|---:|---:|---:|---:|
| Logical X | 8,356 | +0.6993(78) | 8,266 | +0.6987(78) |
| Logical Y | 8,124 | +0.7193(77) | 7,972 | +0.7197(77) |
| Logical Z | 8,296 | 0.0000(109) | 8,142 | −0.0007(110) |
| Singlet count | 6,573 | 3 | 6,182 or 6,183 | 0 |

The accepted totals for the single-copy rows follow from Table II's printed rates and 10,000 attempts. The signed values and their one-standard-deviation errors are transcribed as printed. The two-copy ED rate is 61.82% in the text and 61.83% in Table II. Its quoted positive estimate, 9.28(9.28) × 10⁻⁵, is the midpoint of the authors' zero-count interval. They observed zero singlets in that subset. The 31- and 62-bit shot logs are available on reasonable request. The public full text supports aggregate counts and rates. [Section IV, data availability and Appendix B](https://harvest.aps.org/v2/journals/articles/10.1103/dck4-x9c2/fulltext)

## What two unlabelled inputs would reveal

For ideal product inputs `T_s ⊗ T_t` in a common Pauli frame, expansion in the Bell basis gives the following conditional probabilities.

| Input signs | Φ+ | Φ− | Ψ+ | Ψ− |
|---|---:|---:|---:|---:|
| Same | 1/4 | 1/4 | 1/2 | 0 |
| Opposite | 1/4 | 1/4 | 0 | 1/2 |

The published two-copy read used a logical CNOT, then X on its control and Z on its target. Two decoded minus signs identify Ψ−. For independent qubit states with Bloch vectors **a**, **b**, its probability is (1 − **a**·**b**)/4. Hence for ideal target-alphabet inputs it equals half the probability of a mismatch. A complete Bell record would determine relative sign on the two Ψ outcomes under that model. A singlet-only tally retains just one of those outcomes. A common sign reversal leaves every Bell probability unchanged. [Eq. 4 and Fig. 5](https://harvest.aps.org/v2/journals/articles/10.1103/dck4-x9c2/fulltext)

The three singlets measure an antisymmetric outcome rate on accepted, nominally matched preparations. The apparatus did not run a blind same/opposite-source challenge. A small singlet rate can also result from two identically misaligned pure preparations, or from correlations supported in the symmetric subspace. Assigning the events to hidden sign mismatches would require independent evidence about preparation, readout and the selection of the compared pairs. The one-copy experiments supply calibrated orientation information. They do not identify the sign of an unlabelled partner in that pair.
