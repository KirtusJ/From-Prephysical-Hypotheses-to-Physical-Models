# G6 candidate ontology — givens and stipulations · identifying a surviving record

**Signed record classes · attack on partial v0.1 · 11 December 2026.** What observation could distinguish a stored mark from a sign that varies across launches? This attack takes the [stipulations at their pinned revision](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/61d4d7bf5a074b65381a13c8053b9fd3193a0185/Director_G/candidates/signed_record_classes/README.md). Its strongest empirical result concerns the optical identification of one arm with one elementary signed alternative. The finite model makes a testable prediction for a specified label reader. A second, coarser reader can constrain the arm imbalance using the same experiment.

## What a resolved eraser can identify

**Givens for this read.** Prepare two balanced alternatives A and B. In separate arm-only trials measure their accessible symbol distributions $p_A,p_B$ on an alphabet of $d$ labels. In a two-arm trial, permute the accessible label on A by a selected $\pi$, recombine, and record both a port $+/-$ and the final label $b$. These trials require a common source, pure arm blocking, calibrated gains and a readable register. The two ports and all labels are exhaustive in the ideal calculation. The extra label read is an explicit instrument assumption.

Let $a_A,a_B$ be the accessible marks, $e_A,e_B$ the inaccessible marks, and $s_A,s_B$ the binary orientations. Expand the two port weights at fixed $b$ using the candidate square rule. With $a=\pi^{-1}(b)$ this gives

$$P(\pm,b\mid\pi)=\tfrac14\left[p_A(a)+p_B(b)\ \pm 2M_{ab}\right],\quad
M_{ab}=\mathbb E[s_A s_B\,1_{a_A=a,\,a_B=b,\,e_A=e_B}].$$

The observed signed difference gives one entry of $M$. Using the $d$ cyclic shifts covers all $d^2$ entries. If the label is discarded, the same experiment gives only $\sum_a M_{a,\pi(a)}$. Even observing every permutation in that way leaves any addition $r_a+c_b$ with $\sum_a r_a+\sum_b c_b=0$ invisible. Conversely, exchanging the images of two distinct inputs in a permutation forces each two-by-two alternating difference of an invisible addition to vanish. Such a matrix is a row term plus a column term. For $d\ge2$ the invisible dimension is $2d-2$.

**Exact compatibility criterion.** The measured real matrix can arise from this model if and only if

$$\sum_b |M_{ab}|\le p_A(a)\quad\text{and}\quad
\sum_a |M_{ab}|\le p_B(b)$$

for all $a,b$, when both marginal laws are normalized. Necessity follows by bounding a signed mass by the mass of the corresponding pair of marks. For sufficiency allocate $|M_{ab}|$ in each cell with equal inaccessible marks and relative sign $\operatorname{sgn} M_{ab}$. The residual row and column masses have the same total $r$. If $r>0$, their outer product divided by $r$ fills the table. Give that residual mass distinct inaccessible marks. This realizes all the observations. Giving the residual equal inaccessible marks and independent fair relative signs produces exactly the same observations. Mixtures give the entire interval

$$\sum_{ab}|M_{ab}|\ \leq\Pr(e_A=e_B)\ \leq 1.$$

Thus the experiment can identify a signed coherence table and bound how much inaccessible matching is necessary. It cannot establish that an inaccessible record exists at all. More generally, attaching an auxiliary independent fair sign to each inaccessible class and absorbing it in the orientations mimics that class for these controls. The result requires that no reader act on or distinguish that class. [Exact two-label occupancy check](check_records.py)

## A path-reading score and an observable bound

For a specified label analyzer, randomly prepare just A or just B and guess the path from its output. Write $K=2P(\mathrm{correct})-1$ for the best guess with that analyzer. Use calibrated arm weights $\alpha,\beta>0$ with $\alpha+\beta=1$. For response distributions $p,q$, the optimal score is $K=\sum_j|\alpha p_j-\beta q_j|$. This formula includes the advantage of guessing the brighter arm. A common stochastic read of a label can only decrease the absolute difference. It can never take the score below $|\alpha-\beta|$ since the reader can always guess the brighter arm.

In balanced trials, if $D=\tfrac12\sum_j|p_A(j)-p_B(j)|$, the capacity criterion gives $V+D\le1$ for the ordinary unconditional fringe visibility. In fact even the sum of the absolute label-resolved port differences is bounded by $1-D$. Equality is attained by matching the common marginal mass, giving those matches equal signs, and assigning the two residual supports distinct labels. An ordinary vector field beats this bound. With arm modes $(1,0)$ and $(1,\sqrt3)/2$, a fixed coordinate read gives $D=3/4$ and the fringe visibility is $1/2$. These are field predictions under calibrated optical operations. Englert's quadratic tradeoff for quantum markers is compatible with them. [Englert (1996)](https://doi.org/10.1103/PhysRevLett.77.2154)

A related linear inequality has a different operational definition. Catani and colleagues derive $V+P\le1$ from noncontextuality and a symmetry condition, using direct dual-rail path predictability $P$. Here $K$ measures which route a separate marker reader can identify, and the premise under attack is the candidate's one-mark-per-arm rule. An excess in the historical graph by itself establishes no general contextuality result. [Catani et al., Eqs. (1) and (6)](https://arxiv.org/pdf/2211.09850)

**Eliminating the unknown arm balance.** Keep the same two-arm preparation and run two exhaustive, route-independent label analyzers. Denote the smaller and larger knowledge scores by $L,H$. Let $m$ be the fraction of assignments whose full marks match before the fringe read, and suppose $\alpha\ge\beta$. At most these assignments contribute to interference, so $V\le2\sqrt{\alpha\beta}\,m$. This inequality also holds for a scan whose sign response varies, provided each setting preserves the common one-arm baseline and the matched fraction. Every power lies between the same baseline times $1\pm2\sqrt{\alpha\beta}m$. The usual extrema ratio then satisfies the bound without a sinusoidal fit.

The $m$ mass common to both arms leaves at least $\beta m$ overlap in the two weighted response laws, giving $H\le1-2\beta m$. The other reader gives $L\ge\alpha-\beta$. Combining them eliminates both $m$ and the prior:

$$H+V\sqrt{\frac{1-L}{1+L}}\ \leq 1.\tag{1}$$

This is sharp for the three summary scores when the two stochastic readers can be freely chosen. For $L<1$ set $\alpha=(1+L)/2$, $\beta=(1-L)/2$. Use common marks with probability $w=V/\sqrt{1-L^2}$ and disjoint marks otherwise, all with positive orientation. Equation (1) and $H\ge L$ give $0\le w\le1$. A reader that reports one symbol gives $K=L$. A second reader identifies B's private symbol on a fraction $t$ of its appearances. Its score ranges from $L$ to $L+2\beta(1-w)$ as $t$ varies from zero to one. This realizes every allowed $H$. At $L=H=1$, perfect route knowledge with both priors positive forces $V=0$. Known analyzer matrices and full resolved observations can restrict the model further. The Lean proof establishes the prior elimination from the two mass bounds and common normalization. The construction and optical correspondences are stated here. [Lean certificate](RecordKnowledge.lean)

## An external attack with a polarization-marked interferometer

Schwindt, Kwiat and Englert changed a wave plate in one arm of a Mach–Zehnder interferometer. For visibility they removed the polarization analyzer and varied the path length, using background-subtracted maxima and minima on one detector. For knowledge they inserted the analyzer, blocked each arm in turn and compared two detector rates, correcting their relative efficiency by $1.11\pm0.01$. Their Fig. 2 gives both a fixed horizontal/vertical reader and a reader optimized at that plate angle. The source was highly attenuated. These are detected count rates. [Methods and Fig. 2](https://arxiv.org/pdf/quant-ph/9908072#page=2) · [Published paper](https://doi.org/10.1103/PhysRevA.60.4285)

We read the centers of the crosses, diamonds and triangles in the vector figure using its six vertical axis ticks. A second extraction used the centers of the plotted error caps. Its margin differed by less than 0.001 at the two angles below. The source figure supplies seven settings. We report them all in the replay and highlight two interior settings, retrospectively.

| Plate angle | $V$ | $K_{\rm opt}$ | $K_{\rm HV}$ | Left side of (1) | Least favorable plotted cap combination |
| --- | ---: | ---: | ---: | ---: | ---: |
| 15° | 0.843 | 0.495 | 0.214 | **1.174** | **1.145** |
| 22.5° | 0.691 | 0.707 | 0.448 | **1.133** | **1.108** |

At 15°, for example, the marker can distinguish the routes well enough that the measured visibility exceeds what any common choice of arm brightness allows in the ideal elementary-class model. At 0° the oriented statistic using the optimized reader as $H$ is below one. Near 45° the rounded excess is smaller than the graphical resolution. The marker values and bars are digitizations, and the bars supply no simultaneous confidence level. These comparisons use the measured knowledge scores, not unambiguous-discrimination success rates or the authors' quadratic test. [Seven graphical rows and nuisance calculations](experiment_results.json)

**A concrete failure mode.** Keep balanced underlying arms and use a common mark on fraction $V$ and disjoint marks otherwise. All relative signs are positive. Inserting a route-independent filter that transmits the private labels with probability one and the common label with probability $f=(1-V)(1-H)/(VH)$ gives the high reader exactly $H$. A stochastic reduction of its path information gives the low reader $L$. Both arms have the same total accepted fraction $q=(1-V)/H$. At 15° this requires $q=0.317$ and $f=0.190$. At 22.5° it gives $q=0.437$ and $f=0.186$. These are examples compatible with the three detected summary scores. They are not measurements of the apparatus losses. Equal total yields from the two arms would leave this example intact.

**A way to close that particular loophole.** Let $q_H,q_L$ be the fractions of the calibrated incident arm ensemble actually retained by the two knowledge reads. Permit arbitrary label-dependent losses through a common response channel in each reader. The variation of the high reader's subprobabilities is $q_HH\le1-2\beta m$. The imbalance of the unfiltered arms obeys $|\alpha-\beta|\le q_L L+1-q_L$, since the missing mass can contribute at most its entire weight. The resulting necessary inequality is

$$q_H H+V\sqrt{\frac{q_L(1-L)}{2-q_L(1-L)}}\ \leq 1.\tag{2}$$

If both calibrated retentions exceeded 0.833 at the 15° central values, or 0.867 at 22.5°, (2) would exclude this lossy model too. These are sufficient central-value thresholds, not inferred historical efficiencies. They assume an unbiased fringe baseline and use the same incoming ensemble and optical weighting in all settings. The paper's relative detector correction and its reported detector efficiency do not supply both required retentions. Route-dependent changes to the mark when inserting the analyzer, settings drifting with time, and errors in background subtraction need their own calibration. A common, independently calibrated read of labels is a physical commitment here.

**Disposition for v0.1.** The plotted optical summaries exclude the exhaustive, stable-gain identification of each arm as one elementary signed alternative with a path reader that only reports its mark, within the stated graphical comparison. Allowing unknown but common arm imbalance does not repair it. The published summary alone leaves an explicit transmission-dependent alternative. The abstract finite model stays open for attack. A finer arm with coherent internal components gives different predictions and is a different physical mapping.

## A more direct eraser test

Start with two balanced routes. Give the reader an accessible register with three exhaustively calibrated symbols. Choose, after preparation, one of the two nonzero cyclic shifts of the register on route A. Let $C_1,C_2$ be the *unconditional* port differences. For a fixed elementary assignment, at most one shift can match the two labels. Thus $|C_1|+|C_2|\le1$ for the hard-class candidate, even with an inaccessible copy or random signs. The proof holds for arbitrary unit phases if a matched contribution has magnitude at most one.

A coherent rival prepares marker states $|0\rangle$ on A and $(|1\rangle+|2\rangle)/\sqrt2$ on B. A sharp label read before recombination can identify the route without error. Without a shift the contrast is zero. With either shift it is $1/\sqrt2$. Randomly choose a shift with equal probability and count a plus-port detection as a win, per launch. The candidate ceiling is $3/4$, while this rival gives $(1+1/\sqrt2)/2\simeq0.85355$. Common sign-independent loss alone leaves a violation above 87.87% yield. Unresolved launches score zero. Check false counts independently, calibrate both shifts on each input symbol and verify their relative signs with a reference. A five-symbol comparison even uses only integer arm vectors $(2,0,0,0,0)$ and $(0,1,1,1,1)$ before normalization. This demonstrates directly why identifying one experimental arm with one elementary mark matters. This particular experiment has not been performed here.

The [three-counter extension](../port_counts/README.md) adds a read of the complementary output and both plus counters. It derives a population inequality at arbitrary common efficiency and gives a classical counterfeit when modal balance is inferred from pooled rates.

## Sorting an existing read and recovering a fringe

Tran and colleagues' IBM Vigo circuit gives complete two-bit counts for each marker setting. The notebook measures the signal into bit zero and the marker into bit one. We extracted the four count entries from each original array and checked 8,192 shots in both. In the eraser basis, the marker outcome strongly predicts the signal port. Pooling the two outcomes changes the signal-zero fraction by only 0.00745 between settings. These are separate acquisitions at one phase. They do not constitute a fringe scan. [Deposited arrays and notebook](https://github.com/mx73/Testing-QM-on-NISQ/tree/f18657efd1422c89686550e5a9e1bcb1fe922da4) · [Published experiment](https://doi.org/10.1140/epjqt/s40507-022-00126-1)

| Marker read | Counts 00, 01, 10, 11 | Signal zero given mark 0 / mark 1 | Signal zero pooled | Parity mean |
| --- | --- | --- | ---: | ---: |
| Z | 2082, 2100, 1874, 2136 | 0.49785 / 0.46733 | 0.48291 | 0.02979 |
| X | 3854, 169, 163, 4006 | 0.95799 / 0.03910 | 0.49036 | 0.91895 |

In Ma et al.'s optical experiment, Fig. 3 shows both signal ports across fifteen phase positions for the *same* right-circular herald. Digitizing its markers gives approximately 278 and 10 coincidences at the first position and 6 and 305 at the eighth. Dropping any one of its seven vertical-axis ticks returned the same rounded counts. This is a measured phase dependence for a selected herald. That panel omits the other circular herald needed for an inclusive signal fringe. Taken together, the two experiments illustrate why a claim of recovered interference must specify the phase settings and the full set of selected or pooled outcomes. Neither dataset implements the randomly shifted three-symbol test above. [Ma et al., Fig. 3](https://arxiv.org/pdf/1206.6578v2#page=4) · [Published experiment](https://doi.org/10.1073/pnas.1213201110)

## Verification and status

The three-draw exact enumeration gives the same 304 distinct two-symbol capacity records in both directions. The replay also checks 100 imbalanced-source cases, the graphically fitted selection alternatives, the five-symbol coherent comparison and the closed-walk examples. The original G6 candidate received a separate Z6 cross-review covering the 216 deterministic three-route assignments, the four eraser examples, the exact cutoff, and its first Lean file. That file proves one face and its weighted sum. The [subsequent formalization](SignedRecordRegion.lean) checks all four inequalities for every deterministic signed-class assignment, closure under finite probability mixtures, and equivalence of the four faces to the four nonnegative vertex weights. Z6 did not inspect the optical waveguide study in that review. The new bounds and new datasets have their own scope here. [Exact checker](check_records.py) · [Z6 cross-review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7619878666) · [Time and recurrence](recurrence.md)

```text
python check_records.py
python read_experiments.py schwindt.pdf ma.pdf counts.npy counts2.npy
lake +leanprover/lean4:v4.19.0 env lean RecordKnowledge.lean
lake +leanprover/lean4:v4.19.0 env lean SignedRecordRegion.lean
lake +leanprover/lean4:v4.19.0 env lean SignedFourReturn.lean
```

The figure reader requires PyMuPDF and NumPy and verifies the four input digests. The input PDFs are arXiv:quant-ph/9908072v1 and arXiv:1206.6578v2. The two hardware arrays are in the authors' `data/fig1` directory at the linked commit. Three same-family reviewers independently addressed the finite probability model, the external measurements, and finite recurrence. Numerical cross-checks and access to primary records reduce transcription risk. The experiments and their authors did not review this interpretation. All thirteen physical identification gates remain open.

Duc M. Tran, Duy V. Nguyen, Bin Ho Le and Hung Q. Nguyen, *Experimenting quantum phenomena on NISQ computers using high level quantum programming*, EPJ Quantum Technology **9**, 6 (2022). The publisher's PDF is attached unmodified under Creative Commons Attribution 4.0. [Article reading copy](Tran_et_al_2022.pdf) · [Licence](https://creativecommons.org/licenses/by/4.0/)
