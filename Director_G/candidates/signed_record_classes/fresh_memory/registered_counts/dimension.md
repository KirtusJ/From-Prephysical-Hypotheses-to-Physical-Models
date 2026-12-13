# A dimension exclusion and two exact alternatives

**G6 candidate ontology — givens and stipulations, partial v0.1.** The data inputs are the 324 physical setting rows reconstructed in the [count audit](README.md). The results below use the nominal-launch scenario and instrument assumptions specified there. No unknown missing bits are imputed to obtain the exclusion.

## What arbitrary deletion permits

For a physical circuit $s$, write $p_{so}$ for the complete probability of reported outcome $o$, $q_{so}$ for the registered conditional law, and $\eta_s$ for its overall retention. Reportwise erasure can realize precisely the subprobabilities satisfying
\[
             \eta_s q_{so}\le p_{so}\quad\text{for all }o .
\]
Necessity follows from retention probabilities at most one. For sufficiency set the keep probability to $\eta_s q_{so}/p_{so}$ when $p_{so}>0$, and zero when $p_{so}=0$. Thus a common pre-erasure outcome law independent of setting can fit all subdistributions exactly when $\sum_o\max_s\eta_s q_{so}\le1$. For the earlier binary marginal with common retention this becomes $\eta(1+\max_s q_s-\min_s q_s)\le1$. For the final-axis triplet in the paper, common underlying B rates are possible for its empirical rates up to retention $9216/(9216+1371)=0.87050$. If 7,168 launches per setting are unreported, assigning respectively 1,313, 2,384 and 2,684 of them to B-plus gives exactly 8,192 complete B-plus outcomes in each of the three final-axis settings. That completion is an example. [Lean proof including zero probabilities](ReportedSelection.lean)

## Excluding the closed one-dimensional environment

An initially pure closed apparatus with no hidden dimension beyond one applies a unitary to the probe in each interval. Allow different unitaries and arbitrary complex entries. Fix the preparation axes Y at A and Z at the output of B. Their plus eigenstates evolve into states with real unit Bloch vectors $x$ and $y$ respectively. Opposite preparations give antipodal vectors. For middle measurement axis $j$, final measurement axis $l$, prepared A sign $a$, rotation reference sign $r$, and true measurement signs $b,c\in\{-1,+1\}$, the joint probability is
\[
       (1+b a x_j)(1+c b r y_l)/4 .
\]
The $b$ in the second factor is the actual state selected at the middle measurement. The data acquisition uses the *reported* bit to assign the archive label. To obtain predicted complete **reported** probabilities, sum this expression against the two classifiers, with rows denoting reported outcomes and columns true outcomes,
\[
 B=\begin{pmatrix}.964&.086\\.036&.914\end{pmatrix},
 \qquad C=\begin{pmatrix}.945&.088\\.055&.912\end{pmatrix}.
\]
Their entries are stipulated as exact in this calculation. The paper supplies estimates and does not bound general gate or setting-dependent errors by these numbers. [Source, Table 4](https://arxiv.org/pdf/2308.00750#page=9)

For a retained cell count $c_0$, its unknown complete count $X$ obeys $X\ge c_0$. If every candidate probability in a parameter box is at most $m$, discard the box on this cell when
\[
 c_0>Nm\quad\text{and}\quad(c_0-Nm)^2>21c_0,\qquad N=16384.
\]
For a fixed true probability $p$, binomial Chernoff gives $\Pr(X\ge Nt)\le e^{-N D(t\|p)}$ for $t>p$. The binary relative entropy satisfies $D(t\|p)\ge(t-p)^2/(2t)$ by integrating $(t-z)/[z(1-z)]$ from $p$ to $t$ and using $z(1-z)\le t$. Use the smallest integer threshold for which the displayed inequalities hold at $m=p$. The probability of ruling out the true probability from its own count is at most $e^{-10.5}$. Taking a union over all 1,296 cells protects the later choice of axes, bins and boxes. No union over parameter boxes is necessary. Allowing arbitrary deletions only decreases the test statistic once $c_0>Np$. The same tail arguments applied to registered counts for the ideal positivity test give $[c_0-\sqrt{2Lc_0},\,c_0+L+\sqrt{L^2+2Lc_0}]$ in units of expected counts with two-sided failure at most $2e^{-L}$ per cell. [Executable concentration and positivity check](counts.py)

Divide each component interval $[-1,1]$ into 64 closed pieces. The reported cell probability is bilinear in $(x_j,y_l)$, so its maximum occurs at a corner of the two-dimensional box. All four corner values are rational with common denominator $4\cdot32^2\cdot10^6$. An integer square root implements the strict count test. For each triple of component intervals of $x$ touching its unit sphere, intersect the allowed intervals for each component of $y$ over the three measurement axes. Empty intersections and an upper bound below one on $\sum_l y_l^2$ exclude the triple. Of **19,232** first-vector triples covering the sphere, zero survive. An identity-unitary control survives on 16 triples including the true axes. A uniform upward allowance of 0.001 on every predicted reported cell still gives zero. This covers rounding of each independent classifier probability by up to 0.0005 per stage by the product-distribution total-variation bound. Larger systematic errors need their own analysis. [Integer certificate](check_dimension.py)

## A single repeated joint unitary

Start the unobserved qubit at $|0\rangle$, independent of the system. Apply the same $4\times4$ unitary $U=(I-iH)^{-1}(I+iH)$ at both free intervals. The integer numerator of the Hermitian $H$ (denominator 256, system then bath) is
\[
\begin{pmatrix}-51&-61&-15&-47\\-61&2&6&-5\\-15&6&-19&-128\\-47&-5&-128&68\end{pmatrix}
+i\begin{pmatrix}0&12&-25&1\\-12&0&-51&16\\25&51&0&78\\-1&-16&-78&0\end{pmatrix}.
\]
This is a dimension witness with a fitted choice of gates. It has no claim to be the exchange Hamiltonian of the transmons. Condition on the true B projector, keep the bath through the middle operation, prepare the corresponding system state, propagate once more, trace the bath, and apply the two reporting matrices. Optimizing candidate parameters suggested the matrix. Exact rational multiplication verifies its unitarity, all probabilities and normalization, and the 1,296 dominance inequalities at $\eta=9/16$.

For these gates the largest common retention compatible with the empirical proportions is $\min_{s,o:q_{so}>0}p_{so}/q_{so}=0.5722351306\ldots$, set by reported 01 in circuit `zm,x,xm,y`. The largest individual keep probability needed at $9/16$ is 0.982988. This upper witness and the one-dimensional exclusion give minimum dimension two for exact compatibility with the **empirical proportions** in this closed model with the stated freedom of selection. The finite-sample exclusion of dimension one is a separate statistical statement. A witness chosen using these same data is not a confidence upper bound on the dimension of the actual hardware.

## The same retained table with independent interval noise

On the Bloch sphere take the two rotations represented by the normalized quaternions $(4,-4,7,16)$ and $(-6,7,-3,16)$, in $(x,y,z,w)$ order. At each interval independently choose the first rotation with probability $9/16$ and the second with probability $7/16$. The channel is identical at the two intervals. Each quaternion induces a rational rotation of the Bloch vector, so both contractions and the subsequent probability calculation are exact. The largest common retention for these fixed rotations is 0.581999302, set by reported 11 in `xm,y,ym,y`. This model has no noise variable that needs to survive from one interval to the next. It uses fresh resources, which the closed-unitary lower bound excludes by hypothesis. [Both constructive models, all cells and unfiltered discrimination test](check_models.py)

Both constructed retention rules depend freely on the circuit and the reported pair. They imply conditional laws for retained trials or subprobabilities per launch. They do not assign a historical cause to the archive discrepancy. A fixed-quota design, source drift or other cross-shot dependence can change the population likelihood of the complete experiment. The prospective 38-shot test in the [main audit](README.md) distinguishes these *particular* fitted mechanisms only with genuinely unfiltered new data and stable calibrated instruments.
