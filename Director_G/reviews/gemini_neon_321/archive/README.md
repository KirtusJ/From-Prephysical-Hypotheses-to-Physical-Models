# What the primary records establish

The two Delft archives reproduce 196 wins in 245 accepted event-ready trials in 2015 and 237 in 300 in 2016. The second run includes 179 wins in 228 heralds of type ψ− and 58 in 72 of type ψ+. Its second detector window is shorter for same-channel heralds, and its scoring rule depends on the herald type. The denominator counts accepted trials under each experiment’s recorded event-ready and validity criteria. The CHSH estimate averages four setting-specific correlations. In 2016 the authors combined the estimates for the two herald types in proportion to their trial counts. [Hensen et al. (2015)](https://arxiv.org/abs/1508.05949) · [Hensen et al. (2016)](https://doi.org/10.1038/srep30289)

| Run | Archive | Deposited MD5 | Replayed CHSH estimate | Complete-analysis p-value |
| --- | --- | --- | ---: | ---: |
| 2015 | [4TU record](https://data.4tu.nl/articles/_/12703235/1) · [data.zip](https://data.4tu.nl/file/e8cf2991-3153-48ad-b67d-dfd7d7d97fd3/289c4850-6ed5-45a3-8b19-de8671f873a8) | `342f29f8288c46575818acd2acebd535` | 2.422500 | 0.039175 |
| 2016 | [4TU record](https://data.4tu.nl/articles/_/12694403/1) · [data.zip](https://data.4tu.nl/file/86781ed5-3d14-4ac1-89a9-5e5cddecd748/3ef090cd-4426-48e7-8e77-44d545491667) | `de565fc8e550cdd6684b4182d4235d1f` | 2.346431 | 0.060728 |

The code reads the authors’ deposited text rows and implements the timing windows, invalid-marker rule, readout rule and setting-dependent score from their archived analysis examples. It checks every setting count and win count in both runs, including each herald class separately. It applies the authors’ upper bound on local winning probability, which allows for input bias. The 2016 result on its own has a complete-analysis p-value above 0.05.

## B5 and the six proofread changes

PR #321 staged a fourteen-page US Letter article, a four-page supplement, a computation archive and figure descriptions. The code verifies the four digests at commit `02c0829298a9a4379e28081641fe96deb82ac878`, the dimensions of every PDF page, and the open status of the thirteen baseline gates. The staged article’s minimum-width results extend through eight steps. The later research record leaves the ten-step vertex width at six or seven. [Staging PR](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321) · [Ten-step width record](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md)

The proofread patch `c0ab1af28ae3b6ba84fa01561b7bcfc4bcbb54f1` changes six sentences. The ledger at `316d96396ff304191d4f0ebf039422dbc64d0386` records a 14-page scratch build of both the signed and patched sources. The local rendering of the signed source had the same extracted words and different PDF bytes. If the author selects the patch, the patched submission copy still requires its own production build, digest and signature. [Patch](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/commit/c0ab1af28ae3b6ba84fa01561b7bcfc4bcbb54f1) · [Proofread ledger](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/316d96396ff304191d4f0ebf039422dbc64d0386/Director_Z/cross_review/B5_proofread_c0ab1af_2026-12-11/README.md) · [Disposition in #321](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7614271095)

## Replay

Use Python 3.10 or later with PyMuPDF and SymPy, plus Git with the staged commit available locally. From the repository root, pass the two downloaded archives in publication order. The optional `--repo PATH` selects a different checkout. The script rejects optimized Python and prints a JSON record on success.

```sh
python Director_G/reviews/gemini_neon_321/archive/check_primary_records.py /path/to/2015/data.zip /path/to/2016/data.zip
```

The same invocation computes the Hessians and LC rational identity, checks the two tilted-spin variances at both extremal fields, and tests the phase-shifted slab expression by exact integration at 333 rational phase and cell-count combinations. For the susceptibility example, each variance increases until its tilted odds reach unity and then decreases. On the specified positive-field interval the two variances move in opposite directions, so their gap grows from zero. Reflection exchanges the two ensembles. The common maximum is `239999280000480000000/16000072000008999838000081` at both endpoints. For the slab, the zero-mean field integrates over one cell to a triangular primitive with slopes ±3/5. Translating the cell subtracts this primitive’s value at the starting phase. Its range gives the stated maximum for every real phase and every positive integer cell count.
