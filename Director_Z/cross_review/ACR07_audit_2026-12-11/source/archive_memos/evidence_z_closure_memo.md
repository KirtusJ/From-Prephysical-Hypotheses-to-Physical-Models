# Closure refresh: Z6-02 and Z6-03 evidence/provenance

**Pinned input:** Z head `73e06e0e8bc9c1ebbf1621b0b88b3ce811da824c`, 32 downloaded file versions. **Date:** 11 December 2026. This is a narrow continuation of the evidence branch. The general Z6-03 mathematics and Z6-02 consistency claims are assigned to other branches.

## Findings

The declared manifest hashes are accurate. Z6-02's manifest covers its complete received folder apart from the manifest itself. Z6-03's manifest covers five core files but omits the five subsequently preserved stopped-challenger files. That is a **manifest coverage limitation**, not a corrupt file or a demonstrated false claim of complete manifest coverage. The parent retrieval receipt separately binds all five omitted files to the pinned Git tree.

Z6-02 openly preserves seven failed predicates and a truncated crash artifact. Its tally reconciles to fifteen distinct predicates, eight passes and seven failures. Z6-03 correctly describes itself as self-checked with challenger work pending. I found no claim that the stopped attempt completed a substantive attack or established “no kill.”

The unchanged Z6-03 checker and the stopped challenger's control were replayed in isolated new directories. Both exited zero; all five Z6-03 predicates were true. The new full result JSON and the control output file are byte-identical to their supplied counterparts. This reproduces the limited calculations, not the historical challenge process or an asymptotic proof.

## 1. Manifest coverage

`check_records.py` and `record_checks.json` retain the exact inspection.

| Folder | Declared entries | Hash mismatches | Unlisted files, apart from manifest |
|---|---:|---:|---:|
| `Z6-02_total_stipulations` | 17 | 0 | 0 |
| `Z6-03_leak_inside_carrier` | 5 | 0 | 5 |

The five unlisted Z6-03 files are all under `challenger/attempt1_stopped/`:

- `NOTES.md`
- `STOP_NOTE.txt`
- `carrier.py`
- `p0_control.py`
- `p0_control.result.txt`

All five appear with matching Git blob identities in the inspected parent `round7/remote/closure_download_receipt.json`. That receipt records 32 file versions and zero failed matches. The local manifest should be refreshed if it is intended to bind the entire finding folder, or explicitly described as covering five core files. Do not call this a hash failure: all listed SHA-256 values match.

## 2. Failed and interrupted work is visible

The primary Z6-02 result files selected by its README contain these fifteen distinct predicates:

- `run2`: Q1–Q5; Q2 and Q4 fail.
- `followup_run1`: Q4′ passes and Q2′ fails.
- `followup2_run1`: Q2″ fails.
- `followup3_run1`: Q2a passes; Q2b and Q2c fail.
- `followup4_run1`: Q2d, Q2f and Q2g pass; Q2e fails.

This is exactly eight passes and seven failures. The two follow-up-3 result files are byte-identical, as are the two follow-up-4 files. These byte comparisons verify record consistency; they do not independently observe the claimed historical reruns.

`runs/run1/result.json` is truncated and fails JSON parsing. The neighboring `CRASH_NOTE.txt` explicitly identifies the serialization crash and says no predicate is taken from that file. The truncated artifact is preserved and included in the manifest. It is therefore inappropriate to describe it as an undisclosed corrupt success result.

The exploratory Z3 note records `unknown` at p=4 for horizons three, four and five, and explicitly says that no exact decision was obtained. Its earlier “T=5 has not ended” sentence is followed by the completion addendum. That old sentence is not the latest status. None of those `unknown` results refutes existence. No long optimization or SMT run was repeated by this branch.

The README also discloses that the factor 100 in Q2f was selected after earlier solutions were seen. It is a post-selected descriptive separation test, not an independently fixed universal threshold. This limitation is already disclosed, not a newly found concealment.

## 3. Stopped challenger: control only

`Z6-03/challenger/attempt1_stopped/STOP_NOTE.txt` reports that the first attempt answered its calibration control, then hit a provider usage limit before attacking a proposition. It reports a failed resume and a relaunch on another model in the same family. Those are historical statements in the artifact, not provider events independently authenticated by this review.

The available notes contain only the control: five of eight three-step histories end on the tree, with square weight 5/8. I read both small source files before running them. The new replay produces exactly the saved output file.

The current Z6-03 README says “Working. Self-checked only,” describes the challenger as running, and commits to reading and rerunning its eventual work before changing the map. No completed challenger report is present in this received tree. There is no observed basis to upgrade the status, but there is also **no present “no-kill” assertion to refute**. A published pending status is not proof that the remote agent was still active when this review read the repository.

## 4. What the unchanged Z6-03 replay establishes

`execution.json`, the stdout/stderr files and `replay/` preserve the executed commands and source copies. Python 3.12.16 was used here; the received record names Python 3.13. Despite that difference, the result bytes match.

The checker declares Z1–Z4 exact finite controls and Z5 a numerical comparison of exact rational accumulated weights to a 50-digit approximation of 2/π. Its code has those arithmetic boundaries. The README explicitly says four horizon values do not prove the limit and warns that the two computations share an author and conventions. It is not an entirely exact asymptotic proof.

The new run returned:

- Z1: 2,086 finite columns, 18 pairs with a common successor, zero violations.
- Z2: 476 comparisons, zero mismatches.
- Z3: no counted violations; first opposite-sign root arrivals at tick five in the four stated cases.
- Z4: 240 finite count checks, zero mismatches.
- Z5: the four reported positive decreasing gaps, matching the supplied decimal strings.

The program does not turn a successful finite test into proof of every general proposition. The propositions' analytical and source-dependent support is assessed separately. In particular, this branch does not infer the infinite-horizon absorption limit merely because Z5 passes.

One minor implementation description is inaccurate: Z2's docstring calls the alternate calculation a “dense vector.” The actual `measured()` function uses dictionaries. It is a separately written boundary-removal recurrence in the same file, not a dense-matrix implementation. The README's explicit shared-author/shared-convention qualification already prevents an independence claim. If describing implementation diversity, correct that docstring rather than claiming a second numerical representation.

Similarly, Z6-02's original, failed Q4 labels itself “exact rationals” but decides its two-percent criterion after converting a ratio to `float`. The current successful Q4′ uses a rational comparison. The old predicate's failure and replacement are already preserved; this is a small historical precision-description correction, not a new refutation of the current bound.

## Scope and record status

There are no repository edits, external postings, new laboratory observations or independent-model review in this branch. The research assertions depend on their declared mathematical setup. Hashes identify the received records and arithmetic replay checks selected computations; neither establishes authorship, completeness of search, historical source-reading acts, challenger completion or physical correspondence.

The original prephysical pipeline is not promoted by these evidence checks. The associated general mathematical findings and substantive source-quantifier issues belong to the other closure branches and should be integrated beside this record.
