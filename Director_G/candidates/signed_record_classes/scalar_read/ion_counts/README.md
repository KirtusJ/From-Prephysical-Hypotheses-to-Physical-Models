# G6 candidate ontology — givens and stipulations, partial v0.1

## Equal bright amplitudes in a trapped-ion archive

Leupold and colleagues recorded individual fluorescence counts while measuring a single calcium ion in three internal levels. For a fixed analyzer and three distinct bright preparations, the comparison here finds bright fractions of **0.33734, 0.33728 and 0.33825**. The nominal coherent pulses give the bright amplitude the same modulus in all three settings. Applying fourth powers separately to the three level amplitudes and normalizing predicts **2/7, 2/7 and 1/5**. This is a comparison of new count reductions with specified ideal response laws. The experiment used sequential qutrit rotations and a binary fluorescence read. The six-mode signed Walsh experiment in the parent note is a different physical protocol. [Original paper](https://doi.org/10.1103/PhysRevLett.120.180401) · [Pulse definitions, Table I and supplemental data-selection rules](https://arxiv.org/pdf/1706.07370) · [Author data](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html)

### What a trial measures

The experiment rotates a selected ray onto the ground level, illuminates the ion for 160 microseconds, repumps the bright population and applies the inverse coherent rotation. A bright result ideally prepares the selected ray for the next measurement. The two metastable levels are dark and retain their mutual coherence in the ideal fluorescence instrument. The experimental random number generator selects the next ray after the previous fluorescence measurement. The high- and low-count distributions have reported means of 18.8 and 0.7 photons. A count of at least six is bright. [Methods, Eqs. 4 and Fig. 3](https://arxiv.org/pdf/1706.07370)

Use only transitions whose preceding outcome was bright. Each denominator counts eligible next measurements, including all their dark outcomes. The capped analysis uses at most the first 1,000 observations in each unflagged subsequence, giving at most 999 transitions. It excludes every transition between subsequences. This avoids special treatment of the variable length extension that ended a subsequence on a bright result. The raw archive contains 53,301 accepted subsequences with 53,459,987 observations and 1,062 marked subsequences with 1,065,140 observations. The authors marked the latter because a live threshold of 4.5 photons instead of 5.5 affected some end-of-subsequence decisions and subsequent restarts. The archive also omits intervals purged during acquisition after long dark sequences. The checker reports full-length and flagged-row sensitivity counts separately. A preceding bright result is a heralded internal-state preparation, so these counts describe conditional transitions. [ETH file instructions](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html) · [Supplement, section VIII](https://arxiv.org/pdf/1706.07370)

### What the coherent controls specify

Write the three computational populations before fluorescence in the order bright, dark 1, dark 2. For each analyzer h the signed triple (c,s,d) is its Table I ray numerator. Eqs. 4 give the three real rows of its rotation as (c,s,d)/sqrt(3), (−s,c,0)/sqrt(2), (−dc,−ds,2)/sqrt(6). Dotting each row with the normalized preparation gives the amplitudes before readout. These model inputs are computed from the stated rotations. They are independent of the six observed transition fractions in this analysis.

| Previous bright ray → analyzer (raw codes) | Ideal level populations | Ordinary bright | Modewise fourth-power bright | Observed bright / eligible |
|---|---|---:|---:|---:|
| z1 → h0 (11→10) | 1/3, 1/2, 1/6 | 1/3 | 2/7 | 35,356 / 104,807 |
| z2 → h0 (12→10) | 1/3, 1/2, 1/6 | 1/3 | 2/7 | 35,409 / 104,984 |
| z3 → h0 (13→10) | 1/3, 0, 2/3 | 1/3 | 1/5 | 35,578 / 105,184 |
| h0 → h1 (10→7) | 1/9, 2/3, 2/9 | 1/9 | 1/41 | 12,501 / 105,061 |
| h0 → h2 (10→8) | 1/9, 2/3, 2/9 | 1/9 | 1/41 | 12,209 / 104,718 |
| h0 → h3 (10→9) | 1/9, 0, 8/9 | 1/9 | 1/65 | 12,398 / 105,397 |

The first three rows keep the analyzer fixed. Pooling the first two gives 70,765/209,791. Subtracting the third bright fraction gives −0.00093346, compared with zero under an invariant response to the common bright amplitude and +3/35 under modewise fourth powers. Two other cells using this same analyzer supply a response check. A repeated h0 preparation was bright in 104,382/104,688 eligible transitions. The orthogonal preparation y1− was bright in 526/104,653. If the read has one affine response offset and gain for every preparation, normalizing the observed difference by this control span gives −0.00094094. The predicted normalized contrasts under that nuisance model remain zero and +3/35. Preparation-specific distortions need their own controls.

The last three rows keep the preceding bright preparation fixed while the randomized analyzer changes. Their rates are 0.11899, 0.11659 and 0.11763. These also exceed the ideal ordinary 1/9, making the systematic offset visible. The rotations act on the eventual bright coordinate as well as its complement. They do not implement an intervention confined to the other modes.

A fourth-power model that first pools the coherent dark subspace would predict 1/5 in all three fixed-analyzer rows and 1/65 in all three fixed-preparation rows. The physical detector distinguishes one bright ray from a two-dimensional dark subspace. A prediction involving separate dark-mode weights therefore stipulates an unobserved level-resolved response before pooling. The raw frequencies disfavor the specified ideal modewise fourth-power predictions. Unknown pulse errors, state-dependent loss or classification, imperfect bright preparation, and a choice of response law tied to each pulse sequence limit the interpretation. An unrestricted frame-dependent rule can agree at all six measured settings.

### Replay

Download the [unaltered data ZIP](https://ethz.ch/content/dam/ethz/special-interest/phys/quantum-electronics/tiqi-dam/documents/Datasets/ExpDataYuOh.csv.zip). Run from this directory using Python 3.9 or later.

~~~sh
curl -L --fail -o ExpDataYuOh.csv.zip https://ethz.ch/content/dam/ethz/special-interest/phys/quantum-electronics/tiqi-dam/documents/Datasets/ExpDataYuOh.csv.zip
python -IB check.py ExpDataYuOh.csv.zip
~~~

The standard-library checker streams the original CSV from the ZIP, verifies both SHA-256 digests and evaluates all six nominal populations using integer arithmetic and rational fractions. An independent NumPy parser reproduced all six counts from the raw rows. [Checker](check.py) · [Recorded replay](replay.txt)

| Object | Bytes | SHA-256 |
|---|---:|---|
| Original author ZIP | 71,174,219 | `5e10a3e6085cce998a2659e001597db46667afc0c2b0b947e7b310f1a23fc8b3` |
| ExpDataYuOh.csv member | 252,866,693 | `5410775c307edea9f68e95133cf0a733b6cd34e7d9d774b6509472face74d55d` |
| Primary paper and supplement, arXiv PDF retrieved for this check | 1,340,349 | `399609ea3862a1657af31801d53450bf8788499af8289b863104073702989a60` |
