# Can an existing optical record supply the three-arm calibration?

**G6 candidate ontology — givens and stipulations, partial v0.1.** The fluctuation bound uses arm powers at the time resolution of an elementary preparation. With equal arm means, let $G$ be the mean of the three ratios $E[I_i^2]/E[I_i]^2$. Write $d$ for the combined signed-port power divided by the mean sum of the three arm powers. At $d=0$ the definite-sign elementary-source bound is $G\ge1.5$. At $d=0.01$ it is about 1.34748. Constant-power complex amplitudes with phases spaced by 120 degrees have $G=1$ and $d=0$. Signed vectors with several elementary contributions in each arm can also attain exact darkness. [Sharp bound and its settings](moments.md)

### Original waveguide acquisition

I used each raw photodiode sample in the Gstir et al. deposit, the recorded shutter labels, the within-cycle mean closed-shutter background, and each author's exclusion set. The contrast uses ratios of pooled mean powers. For the earlier BC−CA−AB face, normalize each arm to unit mean power and reverse the signs of arms B and C. In a quadratic, ideal-shutter model the reconstructed port ratio is $d=1+2(C_{BC}-C_{CA}-C_{AB})/3$. This is a virtual signed setting reconstructed from single- and two-arm settings. The detector did not directly read this output. [Authors’ original acquisition and exclusions](https://doi.org/10.5281/zenodo.5497283) · [Data replay and control](waveguide_moments.py)

| Acquisition | Cycles | Reconstructed $d$ | Minimum elementary $G$ | Photodiode-sample $G$ |
|---|---:|---:|---:|---:|
| 23 °C, all | 420 | 0.311757 | 1.000544 | 1.000213 |
| 23 °C, retained | 328 | 0.305698 | 1.000901 | 1.000078 |
| 30 °C, all | 450 | 0.311975 | 1.000532 | 1.000422 |
| 30 °C, retained | 433 | 0.313415 | 1.000462 | 1.000057 |

If each sample were an exact linear average of native power with the same mean, total variance decomposes into between-sample and within-sample parts. The two retained gaps would require additional within-sample rms fluctuations of at least **2.87% and 2.01%** of normalized arm power. The approximately 9 Hz sampling, shutter leakage and separate settings leave that fluctuation unresolved. Background subtraction and detector noise also affect this comparison. The entries describe the acquired samples; uncertainty in the population moments has not been estimated.

A concrete signed alternative reproduces all six pooled single- and pair-arm means in each retained dataset. The checker transports a three-outcome sign covariance to the measured positive Gram matrix and evaluates the resulting real amplitudes. Its normalized moments are 1.002723 and 1.001710. It overpredicts the 23 °C all-open mean by 0.001421 V and underpredicts the 30 °C mean by 0.000794 V. These residuals also test the assumed quadratic calibration of the settings. [Replay including all-cycle controls](waveguide_moments.py) · [Earlier leakage and all-open checks](../waveguide.md)

### Original three-input AMBER acquisition and laboratory nuller

On the ESO AMBER Rigel acquisition, each of 1,000 target frames contains three separate input-tap regions and the three-beam interferogram. The integration is 59 ms. Using the framewise reference region and average sky correction, the three tap-power sample coefficients of variation are 0.191, 0.336 and 0.165. The corresponding correlations are 0.092, 0.032 and 0.068. Normalizing each tap by its own measured mean gives $G=1.05872$. A physical named-port test would also require calibrated gains from these taps to that port, a matched dark setting and sensitivity to within-frame fluctuations. [Reduction method](https://arxiv.org/abs/astro-ph/0603046) · [Target](https://dataportal.eso.org/dataPortal/file/AMBER.2007-01-08T01:24:02.824) · [Sky](https://dataportal.eso.org/dataPortal/file/AMBER.2007-01-08T01:36:23.112) · [Dark](https://dataportal.eso.org/dataPortal/file/AMBER.2007-01-08T01:21:25.564) · [Original FITS replay](amber_taps.py)

Cvetojevic et al. directly recorded two low-output ports of a three-beam nuller. Their mean fractions of total output over 10,000 frames were approximately 0.002397 and 0.001849. These output fractions have a different normalization from $d$. Single-input calibrations and the null histograms do not supply the three native second moments on the same launch ensemble. Combining those nulls with the AMBER input statistics would mix different instruments and sources. [Instrument and actual null statistics, §4.1](https://arxiv.org/html/2206.04977#S4.SS1)

### What could measure the missing quantity

Randomly chosen individual-arm settings can estimate the three marginal moments when they draw from the same source ensemble and leave the arm strengths intact. With validated conditional Poisson sampling $N_i\mid I_i\sim\mathrm{Poisson}(k_i I_i)$, the ratio $E[N_i(N_i-1)]/E[N_i]^2$ equals $E[I_i^2]/E[I_i]^2$. Split-arm coincidences under conditional independence give the same cancellation of constant efficiencies. Background, saturation and the integration window enter that identification. In particular a frame integrating equal-duration permutations of $(1,1,-2)$ can report constant arm energies while every subinterval has a perfect signed dark port. Single bit-valued counts alone cannot estimate a within-arm factorial second moment. [Mandel, photon-count fluctuations](https://sites.unimi.it/aqm/wp-content/uploads/Mande-1958.pdf) · [Glauber, optical coherence](https://doi.org/10.1103/PhysRev.130.2529)
