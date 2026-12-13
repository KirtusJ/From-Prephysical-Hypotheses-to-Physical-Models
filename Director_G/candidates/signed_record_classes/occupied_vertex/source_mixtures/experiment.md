# What the optical source-mixture records establish

**Director Codex candidate ontology — givens and stipulations, partial v0.1.** Two experiments below constrain the information that a preparation can carry into a chosen binary read. The third realizes the three-port instrument needed for a direct test of one specified hidden-state model.

## Direct parity-oblivious multiplexing

Spekkens, Buzacott, Keehn, Toner and Pryde sent heralded photon polarizations encoding a uniformly weighted bit string. Bob tried to recover the bit selected by a uniformly weighted query. For two bits they reported success **0.851929 ± 0.000030**, compared with the preparation-noncontextual bound **0.75** for exactly parity-oblivious preparations. For three bits the reported score was **0.786476 ± 0.000017** against **2/3**. The authors accumulated roughly 35 million and 24 million coincidences *per string and query* in the two experiments. A single output port was monitored at two orthogonal analyzer settings. The reported probabilities use the relative counts at those settings. Their errors include Poisson counting fluctuations and wave-plate repeatability. Inferring a score for all emitted pairs would require a model for missed detections. [Published paper](https://doi.org/10.1103/PhysRevLett.102.010401) · [Authors’ full text, pp. 3–4 and Appendix B](https://arxiv.org/pdf/0805.1463)

For equal-prior parity guessing, the authors used polarization tomography and the optimal single-copy discrimination formula. Their largest estimated parity-guess probability across the tested masks was **0.5020 ± 0.0002**. They estimated a two-photon to single-photon production ratio of **0.007 ± 0.003**. Allowing that contribution raised the largest estimate to **0.504 ± 0.002**. This is an estimate within their optical source model. It leaves open additional modes, the relation between operational leakage and hidden-state distinguishability, and exact equality of the parity mixtures. The authors explicitly identify the continuity assumption one would need to pass from small experimental differences to small differences in hidden representations. [Authors’ discussion, p. 4](https://arxiv.org/pdf/0805.1463)

For the two-bit task there is a direct conversion into a constraint on an effective classical preparation model. Suppose the reader chooses its query independently and has a fixed conditional response for each query. Draw a potential answer to each query conditional on the same hidden state. If the parity of the answers is wrong, exactly one bit is right. If it is correct, at most two are right. Thus the bit score obeys $p_{\rm bit}\le (1+p_{\rm parity})/2\le 3/4+D/4$, where $D$ is total variation between the two hidden parity mixtures. The two-bit optical score implies $D\ge0.407716$ at its central value if the detected data admit that common sampling model. The inference to all heralds requires loss control. The argument can be used without exact equality of the operational mixtures, but such equality matters if one interprets $D$ as information inaccessible to *all* physical reads. [Tavakoli et al., classical simulation cost](https://arxiv.org/pdf/2010.04751)


## A second experiment with public integer counts

Mazurek, Pusey, Kunjwal, Resch and Spekkens tested a different task. They prepared six photon polarizations along three trine axes and their antipodes, plus two auxiliary preparations. They measured each preparation in four binary bases. In each four-second acquisition the logical detector labels were exchanged after two seconds to compensate for unequal port efficiencies. Each denominator consists of herald–signal coincidences from both ports. The experiment assumes fair sampling. The source paper estimates one multiphoton heralded detection per 4,000 single-photon detections. They also identify polarization-dependent beam deflection as a possible extra carrier of preparation information and used a single-mode spatial filter. [Published methods and discussion](https://doi.org/10.1038/ncomms11780) · [Full text and Appendix E](https://arxiv.org/pdf/1505.06244)

The supplementary archive contains **246,503,416 coincidences**. All 48 outcome totals for the six intended preparations reconcile exactly between the two workbooks. The auxiliary preparations carry opposite labels in the integrated and run-resolved files. For example, the integrated row labelled `P_4,0` at measurement 4 gives **(1,249, 7,639,117)**. Summing the 100 rows labelled `P_4,0` gives **(7,685,222, 1,488)**, exactly the integrated `P_4,1` entry. Exchanging the two auxiliary preparation labels reconciles all 64 outcome totals. All scores below use only preparations 1–3. The extra measurement, when used to check leakage, acts on those same preparations. [Public supplementary archive](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4909951/supplementaryFiles)

### A two-bit score reconstructed from the raw counts

Choose two distinct trine axes $a,b$ and denote the remaining axis by $c$. Encode labels $00,11,01,10$ with preparations $P_{a,0},P_{a,1},P_{b,0},P_{b,1}$, respectively. For query 1 invert the reported bit from $M_c$. For query 2 use the bit from $M_a$ unchanged. Compute each setting’s success with its own coincidence denominator, then give the eight settings equal weight. This scores existing counts under a specified relabelling. The original apparatus measured its settings in acquisition blocks. [Raw workbooks](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4909951/supplementaryFiles)

| Raw coincidence statistic | Recomputed value |
|---|---:|
| Ordered pair (1, 2), eight setting cells | 0.8117135284 |
| Coincidences contributing to these eight cells | 61,696,993 |
| Mean across the six ordered pairs, after pooling counts within each setting | 0.8124302438 |
| Same six-pair mean, computed per run then averaged across 100 runs | 0.8124302806 ± 0.00003382 |

The last uncertainty is the observed run-to-run standard deviation divided by ten. For pair (1, 2), the even-minus-odd difference in outcome-0 frequency was **+0.0009662, +0.0000854, −0.0010886, −0.0025278** in measurements 1–4 respectively. The best observed parity guess among these four binary measurements was therefore **0.5012639**. This checks the named four tests. An unmeasured test may be more informative. The raw frequencies alone do not establish exact operational equivalence. [Replayer](read_counts.py) · [Source workbooks](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4909951/supplementaryFiles)

### A parity-oblivious score from their secondary procedures

The authors fitted each run under the assumption that three binary measurements are tomographically complete. The mean fit statistic was $\chi^2=3.9\pm0.3$ for four degrees of freedom. They then chose convex mixtures of preparations and measurements whose required equivalences hold exactly in the fitted model. Their mean preparation retention coefficient was $C_P=0.9969\pm0.0001$. Their published score **0.99709 ± 0.00007** for $A$ is the mean probability of reading the intended bit on each of the six matched preparation/measurement settings. Its noncontextual bound in their task is **5/6**. [Published results, Figures 3–5](https://doi.org/10.1038/ncomms11780) · [Optimization and fit details](https://arxiv.org/pdf/1505.06244)

The same secondary procedures specify a derived two-bit game. Publicly choose $(a,b)$ uniformly from the six ordered pairs, independently of the input bits, and apply the encoding and decoders above. For each public choice, the even and odd ensembles equal the same secondary mixed preparation in the fitted model. Define $r_{it}=p(0\mid M_i,P_{t,0})-p(0\mid M_i,P_{t,1})$, using only secondary procedures. The score for one choice is

$$
p_{ab}=\tfrac12+\tfrac18(r_{aa}-r_{ab}-r_{ca}-r_{cb}).
$$

The authors’ uniform mixture of three secondary measurements is operationally equivalent to a fair coin. Thus each column of $r$ sums to zero. Writing $D=\sum_t r_{tt}=6(A-1/2)$, the six numerators above sum to $5D$. The derived two-bit score is $1/2+(5/8)(A-1/2)$, or **0.81068125 ± 0.00004375**, with uncertainty obtained by linear propagation of the published error. This is a transformation of an estimate under their fitted theory. The exact operational equivalence belongs to those secondary procedures. The coincidence tables above allow a separate check of the raw-data score. [Operational equivalences and native statistic](https://doi.org/10.1038/ncomms11780)

To replay the counts, extract `ncomms11780-s2.xlsx` (integrated, rows 3–10) and `ncomms11780-s3.xlsx` (100 runs, rows 3–802) from the archive. These contents are reversed relative to the Data 1/Data 2 descriptions in the article’s supplementary index. The reader checks these SHA-256 hashes and the count reconciliation before computing scores.

```text
be168293d7755c273fbaff71c9c3d66f54773aa9d40f0ec46c39bd3765a64bfb  ncomms11780-s2.xlsx
11d000550a4248135a2032a2712c24a118cdf529fb0c01a1e11e4bf76993cd5e  ncomms11780-s3.xlsx
python read_counts.py ncomms11780-s2.xlsx ncomms11780-s3.xlsx
```

## Which trine-detector probabilities Zhao et al. measured

Zhao and colleagues implemented a single three-port trine detector with birefringent beam displacers, wave plates and heralded photons. They report normalized port count rates for six input polarizations. Define the real pure state at Bloch angle $\phi$ to be $\cos(\phi/2)|H\rangle+\sin(\phi/2)|V\rangle$. Equation (5) then identifies their $\psi_1,\psi_2,\psi_3$ with $0,-120,+120$ degrees. Outcome labels for axes $0,+120,-120$ are $p_0=P_4,\ p_1=P_2,\ p_2=P_0$ in the printed position columns. Bars denote orthogonal preparations. [Published paper](https://doi.org/10.1103/PhysRevA.91.042101) · [Authors’ apparatus and Tables II–III, pp. 3 and 5](https://arxiv.org/pdf/1501.05096)

| Probability in the single-detector witness | Input and position column | Reported probability |
|---|---|---:|
| $p_0(-120°)$ | $\psi_2,\ P_4$ | 0.1729(21) |
| $p_0(-60°)$ | $\bar\psi_3,\ P_4$ | 0.4987(25) |
| $p_1(-60°)$ | $\bar\psi_3,\ P_2$ | 0.0081(05) |
| $p_2(+60°)$ | $\bar\psi_2,\ P_0$ | 0.0151(06) |
| $p_0(-90°)$ | Minus-diagonal input, $P_4$ | Missing |

For the Kochen–Specker qubit hemisphere preparation law with the nominal angles and one normalized three-outcome response at each hidden state, the four measured terms must sum to at least $1-\sqrt{3}/2+\sqrt{3}\,p_0(-90°)$. One direct check uses $u=n_{-120}\cdot\lambda,\ v=n_{-60}\cdot\lambda$. After removing the common density normalization $1/\pi$, the coefficients of the three response probabilities are $u_++v_+-(u+v)_+,\ v_+,\ (-u)_+$. Their minimum equals the first coefficient on $u<0<v$ and vanishes elsewhere. The antipodal map exchanges the opposite-sign wedges and preserves that first coefficient. Its integral over the whole sphere after normalization is $2-\sqrt{3}$, yielding the stated lower bound. This checks the named hemisphere model. [Input and detector conventions](https://arxiv.org/pdf/1501.05096)

The four printed central values sum to **0.6948**, requiring $p_0(-90°)\le 0.32379$ if those values and the model assumptions are imposed. The ideal trine predicts $1/3$. Zhao et al. did not include the required minus-diagonal input in these detector tables. Two of the measured terms share a denominator and their errors are correlated. Their sum is also $1-P_0(\bar\psi_3)$, up to last-place rounding. The paper reports output efficiencies matched within 5%, supplies normalized rates without per-row integer denominators and discusses optical misalignment. As a check on nominal angles, the central $P_4$ values sum to 1.0115 on the trines and 0.9944 on the anti-trines, although the ideal sums agree. A test of this witness would require measuring the missing input, characterizing the preparations and recording losses or justifying how detected-event conditioning preserves the three-outcome model. [Reported rates and calibration](https://arxiv.org/pdf/1501.05096)
