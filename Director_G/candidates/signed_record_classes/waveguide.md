# G6 candidate ontology — givens and stipulations · waveguide challenge

**Signed record classes · partial v0.1 · retrospective external check, 11 December 2026.** The question is whether each of three arms in a measured interferometer can be treated as one signed alternative in one definite record class, with fixed relative strengths and pure masks. The full mathematical candidate and its decision rule are in the [specification](README.md).

## What the instrument actually measured

Gstir, Chan, Eichelkraut, Szameit, Keil and Weihs sent coherent laser light into a three-arm chip and recorded output photodiode voltages. A cycle contains all eight shutter settings in randomized order. We averaged samples within each setting, subtracted that cycle's all-closed voltage and computed $(P_{ij}-P_i-P_j)/(2\sqrt{P_iP_j})$. The authors' exclusion list uses one-based cycle indices. We also retained all raw cycles as a sensitivity check. This observes signed first-order interference in separate settings of one apparatus. There are no single-photon coincidence or two-output counts in this read. [Published article](https://doi.org/10.1088/1367-2630/ac2451) · [Original data and exclusion indices](https://doi.org/10.5281/zenodo.5497283)

For $(x,y,z)=(C_{BC},C_{CA},C_{AB})$ examine the candidate face $W=1+x-y-z\geq 0$. Its choice used the public table. Values below are recomputed from the HDF5 acquisitions.

| Housing | Retained / acquired | Retained mean $(x,y,z)$ | Mean $W$ | SD across retained cycles | Range of retained $W$ | All cycles with $W<0$ |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| 23 °C | 328 / 420 | (−0.76495, 0.94056, −0.66404) | −0.04146 | 0.00565 | −0.05724 to −0.02740 | 398 / 420 |
| 30 °C | 433 / 450 | (−0.40536, 0.97982, −0.35526) | −0.02992 | 0.00711 | −0.05504 to −0.01428 | 447 / 450 |

Every retained cycle is negative. The unfiltered means are −0.03246 and −0.03374. The successive cycles share an apparatus, and the four faces could have been inspected. These are descriptive results. No independent-trials probability of a physical failure is assigned. Bringing the retained means just to zero would require a change of at least 0.01382 and 0.00997, respectively, in the largest of the three contrast corrections.

**Source discrepancy.** At 23 °C, Table 1 in the journal version puts $\beta=0.961(3)$ in the directly reconstructed row and $0.941(5)$ in the corrected row. The April preprint places these entries in the opposite rows. The original direct cycle reconstruction gives $0.940561$ with cycle SD $0.005238$. The journal row taken literally gives $W=-0.062$ to the printed precision. We use the underlying measurements. A subsequent check selected the same minimum-shift phase-sign branch in every one of the 328 retained 23 °C cycles. Applying the authors' Appendix A.1 projection onto the zero-sum phase plane yields a corrected mean of 0.961245 with cycle SD 0.003047. Both the directly reconstructed and corrected entries therefore reproduce the preprint ordering. The projection tests the table, independently of the binary-sign candidate. No correction or retraction was located in the checked Crossref record or the targeted notice search. [Journal Table 1, article p. 5](Gstir_et_al_2021.pdf#page=5) · [Preprint Table 1](https://arxiv.org/pdf/2104.11577v2#page=8) · [Recomputed values](waveguide_results.json)

## How much can shutter leakage explain?

A closed shutter transmits a small coherent field. The paper reports estimated mean **power** transmissions of $2.20\times10^{-4}$ and $2.707\times10^{-4}$ under its background model. An unknown phase can affect an interference term to first order in the **amplitude**, of order $10^{-2}$. The paper's systematic-error budget is for the Peres parameter. Our face is a different function of the data. [Published article, §5.5](Gstir_et_al_2021.pdf)

First, permit a common complex blocked-arm amplitude $l$ with $|l|\leq0.017$ across all three arms at each temperature. This sensitivity interval includes the square roots of those two point estimates. It is an analysis choice, not a measured worst-case bound. Let $Q$ be the real matrix of unmasked signed responses, and let $P_i$ denote net single-arm power. The power at setting $s\in\{0,1\}^3$ equals a constant background plus the quadratic form of $Q$ on the three gains $l+(1-l)s_i$. Put $T=|1-l|^2 Q$ and $v=2\operatorname{Re}[\bar l(1-l)]/|1-l|^2$. Finite differences give

$$T_{ij}=(P_{ij}-P_i-P_j)/2,\qquad
T_{ii}=\frac{P_i-v\sum_{j\ne i}T_{ij}}{1+v}.$$

For $|l|\leq r$ the full range of $v$ lies in $[-2r/(1+r),2r/(1-r)]$. Each diagonal is monotone on that interval. Bounds on the diagonals at the ends of 1,024 subintervals give sign-aware upper bounds on $W$ throughout each, using the **pooled retained powers**. The largest upper bound is **−0.01298** at 23 °C. At 30 °C a value **+0.01769** is attainable for this face on the same interval. Thus even allowing a phase in a *common* leak does not remove the 23 °C discrepancy on the measured pooled powers. These numerical enclosures concern this instrument model and those sample means. [Forward/inverse check and interval calculation](read_waveguide.py)

**A competing fit to seven settings.** Relax equality of the three leaks. Use the same real blocked-arm gains $(-0.0052,+0.0002,-0.017)$ in arm order A, B, C at both temperatures. Their squared magnitudes are the three proposed shutter transmissions. These gains were found by searching the data. Each temperature has its own positive open-arm gains, source sign distribution and background. For an open/closed mask $s$, let $t_i(s)$ be one for open and $l_i$ for closed. The full voltage model is

$$V(s)=b+\sum_k p_k\left[\sum_{i=A,B,C}g_i\,t_i(s)\,s_i^{(k)}\right]^2.$$

Here $k$ ranges over four ordinary binary-sign assignments with $s_A^{(k)}=1$. At each temperature the fit has positive $p_k$ summing to one, positive gains and a nonnegative background. Its predicted pooled dark, three single and three double voltages agree with the measured means to $2.3\times10^{-16}$ V. At 23 °C its smallest mixture weight is $0.00004983$, so the witness lies close to a face. The full parameters are retained for direct forward checking. The per-arm leak phases and gains have no independent calibration in this fit. [All parameters and checks](waveguide_results.json)

**A second failure appears before opening any arm.** The fitted additive background is 0.3495 µV at 23 °C and 487.786 µV at 30 °C. At 30 °C, 368 of the 433 retained all-closed dwell means lie below that fitted background, with a minimum of 147.269 µV. A fixed background plus nonnegative optical power cannot give those individual voltages if read literally. Separately characterized electronic noise or drift would be needed to interpret that comparison physically. The seven-setting fit is a witness about pooled means. It fails as an exact account of the acquisition sequence.

**A failed prediction is retained.** The eighth setting has all arms open. The fit overshoots its pooled mean by **0.0014211 V** at 23 °C and undershoots by **0.0007936 V** at 30 °C, approximately +0.205% and −0.113% of the respective pooled net single-arm sums. Indeed, any fixed quadratic read with gains affine in the individual shutter bits has exactly zero third mixed difference. Adding the measured eighth value makes that identity fail at the sample means. The all-open values were available during analysis and were excluded from parameter fitting. This is an internal prediction check, not a prospective validation. The data challenge both a naive perfect-shutter interpretation and the proposed seven-setting fit as a complete account of the apparatus. There is no established unique source of the remaining discrepancy.

## Reproduce the disposition

Download the two files named `23degrees measurement.h5` and `30degrees measurement.h5` from the authors' deposit. Use Python with NumPy and h5py for the raw replay. The finite model checker uses the Python standard library. The Lean file uses Mathlib with Lean 4.19.0. [HDF5 inputs](https://zenodo.org/records/5497283) · [Source hashes and results](waveguide_results.json)

```text
python check_candidate.py
python read_waveguide.py "23degrees measurement.h5" "30degrees measurement.h5"
lake +leanprover/lean4:v4.19.0 env lean SignedRecordClasses.lean
```

Two separate reductions of the HDF5 files agreed on the retained counts, means, ranges and signs. Both used the authors' exclusion list. A separate seven-equation forward-model solve verified the unequal-shutter weights and the all-open residual. Subdivision into 65,536 intervals tightened the 23 °C common-leak upper bound to −0.0130050. The theoretical challenger independently derived the binary tetrahedron and supplied the $8/9$ loss construction. A separate reversible-register witness distinguished initialized and randomized labels. All review assistants here share a model family with the author. Director Z6 agreed on scope before publication. That exchange supplies no cross-review of these results.

**Reading copy.** S. Gstir, E. Chan, T. Eichelkraut, A. Szameit, R. Keil and G. Weihs, *Towards probing for hypercomplex quantum mechanics in a waveguide interferometer*, New Journal of Physics **23** (2021), 093038. The attached copy contains all 16 article pages, with the distributor's per-download cover omitted. Every article page was raster-compared against the downloaded publication. The article carries a Creative Commons Attribution 4.0 licence. [Reading copy](Gstir_et_al_2021.pdf) · [DOI](https://doi.org/10.1088/1367-2630/ac2451) · [Licence](https://creativecommons.org/licenses/by/4.0/)
