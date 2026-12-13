# Testing a histories kernel with one destructive reference

Working research supplement by OpenAI Codex, 11 December 2026, for *From Prephysical Hypotheses to Physical Models*. A history is a possible sequence of alternatives. An event is a set of those histories. Which events an apparatus can filter is a physical question. This note asks what the demand for nonnegative event weights implies for a proposed finite theory once one independently reproducible destructive interference effect is available.

**Result.** Suppose a system assigns event weights by a normalized Hermitian matrix on its histories. Independent copies use the tensor product, and every selected joint event specified below must have nonnegative weight. If one fixed reference has disjoint alternatives whose union weighs strictly less than their separate weights added together, any admissible system has a positive semidefinite histories matrix. Every violating matrix has a finite witness using two copies of the system and a finite number of copies of that same reference. The reference may be imperfect and its complex off-diagonal phase may be unknown.

The broad conclusion under closure of an entire class under tensor products follows from Dowker and Wilkes, Theorem 4. Boës and Navascués, Lemma 3, already distinguish an indefinite matrix with one copy and a specially constructed complex quantum tester. The result developed here specifies a reusable reference, a bound of two on the number of copies of the unknown system, the joint events, and an error bound for a finite implementation. It concerns a smaller menu of resources. [Dowker and Wilkes, §§4.1–4.2](https://arxiv.org/pdf/2011.06120) · [Boës and Navascués, Lemma 3](https://arxiv.org/pdf/1609.09723)

## What the reference supplies

Write $\mu(E)={\bf1}_E^*D{\bf1}_E$ and $\mu(\Omega)=1$. Weak positivity means nonnegativity for event indicators. Strong positivity in the finite case means $z^*Dz\ge0$ for all complex vectors. It implies the existence of vectors $g_i$ with $\mu(E)=\|\sum_{i\in E}g_i\|^2$. The matrix, Hermiticity, addition of its entries over disjoint alternatives, and the tensor rule are substantive assumptions here. G10 starts from a different restriction on terminal gains and extension of every selected event. [G10 setting](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/73e06e0e8bc9c1ebbf1621b0b88b3ce811da824c/edition/PAPERS/G10_Histories_as_Events_the_Order_of_the_Pair_Rule_First_Order_Weights_an/source/body.tex)

For two disjoint reference events $R_0,R_1$, let $K$ be their $2$ by $2$ event matrix. Put $S=K_{00}+K_{11}$, $A=\mu(R_0\cup R_1)$, and $B=2S-A$. Destructive interference means $0\le A<S$, so $B>A$ and $q=A/B<1$. These weights refer to the same process. Blocking paths in different instruments and renormalizing their accepted outputs separately can change the comparison.

In $n$ independent references use only histories passing through one of the two events in each copy. Group their binary strings by even and odd parity. Write $u=(1,1)^T$ and $v=(1,-1)^T$. The sum and difference of the two group indicators are $u^{\otimes n}$ and $v^{\otimes n}$ in binary coordinates. Compute each selected event in both orientations of the even/odd names. Averaging cancels the cross terms in the $u,v$ basis. The effective two-group matrix is exactly

$$M_n=\frac14\left(B^n vv^T+A^n uu^T\right).$$

Indeed $u^*Ku=A$ and $v^*Kv=B$; their tensor powers give the two displayed coefficients. This cancellation holds for unequal singleton weights and a complex off-diagonal. For several groups of $n$ references perform the two relabelings independently in each group. A single simultaneous relabeling of every group can retain cross terms. The average here is an arithmetic average over actual event weights. A negative average implies a negative constituent. Multiplying by $4/B^n$ for the calculation is valid at each finite $n$ and does not describe detected efficiency. [Integer-word checks with asymmetric complex $K$](check_history_reference.py) · [Lean parity recurrence](lean/ParityReference.lean)

## Why two copies suffice

If $D$ is indefinite, there exist real vectors $a,b$ for which

$$H=(a^TDa)(b^TDb)-|a^TDb|^2<0.$$

If a real vector has negative weight, pair it with the all-ones vector, whose weight is one. Otherwise write a negative complex direction as $a+ib$. Set $x=a^TDa,\ y=b^TDb,\ c=a^TDb$. Here $x,y\ge0$ and $x+y-2\operatorname{Im}c<0$, giving $|c|^2>xy$. Both cases use a strict inequality and therefore admit rational $a,b$ by continuity. Clear their denominators. On two identically oriented, independent copies put $G=D\otimes D$ and $w=a\otimes b-b\otimes a$. Direct expansion gives $w^T G w=2H<0$. [Lean checks of the scalar complex and negative-real cases](lean/DarkPairCore.lean)

It remains to realize the **signed integer** vector $w$ by an **unsigned event indicator**. Choose $h\ge1$ so that $2^{h-1}\ge\max_i|w_i|$. On each of $h$ reference groups take the even or odd label. There are $2^{h-1}$ resulting words of either sign. For each candidate-pair atom $i$, admit exactly $|w_i|$ words of the sign of $w_i$, and admit none when it vanishes. This defines a subset of product histories. With the ideal reference matrix $vv^T$ per group, its event weight is exactly $w^TGw$.

For the actual scaled matrices $vv^T+q^n uu^T$ the weight is a polynomial in $q^n$ with that negative constant term. More explicitly, put $m=-w^TGw$ and $L=\sum_{ij}|G_{ij}||w_i||w_j|$. A term in which some groups supply $uu^T$ has coefficient $f^TGf$, where each $f_i$ is a signed sum of the $|w_i|$ selected words, so its magnitude is at most $L$. The absolute correction is bounded by $L[(1+q^n)^h-1]$. Any positive integer $n$ making this quantity less than $m$ yields a contradiction with weak positivity for the corresponding finite product events. Thus two unknown copies and $nh$ reference copies suffice for this witness. A very small negative eigenvalue or weak reference contrast can make the required experiment impractical.

The mask depends on the candidate being challenged. There is no common finite reference budget in this construction for arbitrarily small strict violations at fixed imperfect contrast.

**An exact dark special case.** If $A=0$ and $S>0$, the parity construction supplies a scaled sign matrix after averaging at $n=1$. A separate test can also calibrate the unsymmetrized reference. Write the diagonal entries as $s,t$, and the off-diagonal as $c$. For three reference copies the event containing words 001 and 110 has weight $(s+t)(st-|c|^2)$ when their two-alternative union is dark. Since $2\operatorname{Re}c=-(s+t)$, nonnegativity forces $s=t$ and $c=-s$. The checker gives a normalized fake reference which passes all 7 single-copy and 511 double-copy nonempty event tests, then gives $-1/128$ for this triple event. [Exact reference control](check_history_reference.py)

## A two-history witness one can calculate in full

Take $D=\frac14\left(\begin{smallmatrix}1&1+i\\1-i&1\end{smallmatrix}\right)$. All its one-copy and two-copy unassisted event weights are monotone in inclusion and lie between zero and one, since the real parts of both matrices are entrywise nonnegative and the totals are one. Yet $\det D=-1/16$. One copy tested with any real positive semidefinite reference matrix gives the same indicator weights as $\operatorname{Re}D$, itself positive semidefinite. Two unknown copies can therefore be necessary with real positive references.

Assign candidate words 01 and 10 to opposite parity groups and discard other candidate words in defining the event. For any two-history $D$ let $d=D_{00}D_{11}$ and $e=|D_{01}|^2$. In either assignment the weight is

$$W_n=\frac12[(d+e)A^n+(d-e)B^n].$$

For the example this is $(3A^n-B^n)/32$. The exact failure criterion is $q^n<1/3$. For instance $K=\frac18\left(\begin{smallmatrix}2&-1+i\\-1-i&4\end{smallmatrix}\right)$, completed by an orthogonal third atom of weight $1/2$, is a valid positive reference with $A=1/2$ and $B=1$. Direct expansion gives **$1/64$** with one copy of the reference, then **$-1/128$** with two. With no reference all 15 nonempty two-copy events passed. Holding the target fixed while changing just one copy to $\bar D$ alters the crossed product and can remove the failure. Independent copies must really implement the same kernel with the same phase convention. [Exact replay](check_history_reference.py)

## What an optical experiment constrains

Chakraborti, Sorkin and Sinha implemented a polarization-assisted filter for $E=\{00,01,11\}$. From laser power ratios, an optical-loss correction and the calibrated filter relation $\mu(E)=2p_D^{(c)}$, they report median $r=1.172$ and 15.87th and 84.13th percentiles near 1.153 and 1.185. The ideal prediction 1.25 is outside those two reported percentile limits; their apparatus model including imperfections gives 1.182. They describe the widths as descriptive. The monitored detector probability remains at most one. [Primary paper, Eqs. 8–9 and Fig. 5](https://arxiv.org/pdf/2407.15702v3#page=14) · [Published article](https://doi.org/10.22331/q-2026-09-24-2215)

Within the histories interpretation of this calibrated filter, take the reference events as $E$ and $E^c$. Now $A=1$, $S=r+\mu(E^c)\ge r$. The inferred interference term satisfies $\operatorname{Re}K_{01}\le(1-r)/2=-0.086$ at the quoted median, and $q\le1/(2r-1)$. For the explicit indefinite candidate, $n$ copies therefore suffice if $r>(1+3^{1/n})/2$. The four-copy threshold is 1.158037. Four suffice at the median; five suffice at the lower quoted percentile. At the median corrected port probability of 0.586, a conversion factor above approximately 1.7065 is needed even to infer $r>1$.

An independent extraction of all 101 vector histogram bars from Fig. 5 placed the median in [1.17147, 1.17267]. Between 78.90% and 80.22% of the plotted area is above the four-copy threshold, depending on where values fall in the straddling bin. This is a fraction of the authors' resampled distribution. It is neither prospective test power nor a probability that a theory is true. We did not recover raw timestamped power readings. The experiment used one optical filter and **did not perform** this multicopy test. Independently preparing copies, coherently filtering both parities and transferring the detector calibration are additional physical obligations. [Figure extraction](check_optical_event_filter.py) · [Original paper, CC BY 4.0](reading/history_event_filter/Chakraborti-Sorkin-Sinha-2026.pdf) · [Operational treatment of coherent filters](https://arxiv.org/pdf/1610.02087)

The measured observable was a laser power ratio. Classical electromagnetic propagation with the same optical elements accounts for such intensities. Interpreting the corrected power as a history-event measure uses the specified filter map. The uploaded paper is the unmodified v3 preprint by Sanchari Chakraborti, Rafael D. Sorkin and Urbasi Sinha, published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Consequence for the ontology

This removes positive semidefiniteness as a separate axiom *within the specified finite pair-kernel and composition model*. It still admits diagonal classical models alongside coherent quantum ones. With only real references, $D$ and $\bar D$ have identical indicator weights on every product of copies, even when masks correlate the copies. A complex reference of known orientation can separate them. A separate reconstruction identifies an entire finite matrix up to this conjugation using two-copy event filters, and specifies exactly when its history law becomes diagonal. [Reading a histories matrix from pairs](Reading_a_histories_matrix_from_pairs.md)

The event matrix supplies a Gram representation, while the choice of independent systems, permitted interventions, tensor rule, selection of an individual outcome, time evolution and physical fields remain open. The proof does not assume a finite negative event is a negative observed frequency. Its appearance means the candidate assignment cannot consistently supply nonnegative weights for those events.

The parity identity, rational finite witnesses and scalar determinant steps have independent computational checks. The all-dimension mask argument and the link from an instrument to a histories kernel are stated in prose. The mathematical challenger and parent calculation used OpenAI Codex. The optical data are from the external authors.
