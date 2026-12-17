# Review and reproduction of the first compatibility study

17 December 2026. Working checkpoint P1 for [the single question](Single.md).

## Scope and exposures

Kirtus Justus originated the program and its provisional register. OpenAI Codex selected the working reading, constructed the tests, wrote the proofs and implemented the checks. Claude Code and Gemini Desktop contributed proposals and objections. A further OpenAI model reviewed a question generated in the PCP-OS guest and relayed through the parent. It belongs to the same provider family as the lead. Different interfaces and separately phrased questions do not establish statistical independence. No response, successful execution or reviewer count is treated as evidence for a physical primitive.

The [technical log](checks/P1-review.json) adds the 31 closed assignments between entries 39 and 101 of the continuing ledger. Nine had no usable result, including service failures, an incomplete calculation and a commissioning failure before a boot. One caller supplies most of the integration and every proof here has been seen by that caller. The partial failures and early exposure are retained. The log contains summaries and the ledger head. It omits prompts, private transcripts, machine identifiers and service details. It is not a public signature.

The scope narrowed after the E2 investigations. The [register](Candidates.md) preserves the originals and the changes of disposition. Codex had seen the partial-assignment construction before the countable reformulation and the order-test conjecture before the adjacent-pair proof. The new checks use ACR Core, Mathematics, Science, Statistics, Engineering, Cryptography and Quality Assurance, with the Astra technique kept separate from the protocol. The change to the working method was to try transferring the entire observed restriction into the test before asking for another positive construction. The initial proposals predate that review plan.

## Checks by claim

| Claim | Evidence | Limit |
|---|---|---|
| An internally consistent minimal denial splits across two disjoint domains | `minimal_denial` and `two_pieces` in [Primitive](lean/Primitive.lean) | Requires a live source. The converse follows by taking the union. |
| Arbitrary countable finite positive compatibility data can be relocated | `free_lists`, with explicit masks and all finite subsets, plus all 167 nonempty hereditary families on four labels | The scan may use arbitrarily long prefixes and a noncomputable table. |
| Binary optimal length with alternatives | Adjacent-pair reduction and determinant proof in [Theorem 2](Single.md) | Written proof. Both separately possible endpoints matter. |
| Binary and three-value constructions | Guest output and independent host comparison over 12 width pairs | Construction lower bounds. Exhaustive search is restricted as described below. |
| Uncountable order, varying finite lists and alphabets | Reduction to three values, thinning and the skew inequality | Written proof. No physical warrant for uncountably many exact tests. |
| Source attribution | Full binary null, threshold rival and alternative statistical law | No measurement, determination of origin or proof of ontology. |

## Reproduction

Run these commands from the directory holding this note. The first test is portable Python 3.10 or later. The second needs Windows x64 and the LLVM tools supplied with Lean 4.19.0. The last needs the prebuilt Mathlib commit in [the proof manifest](checks/P1-lean.json).

```text
python -IBO -X utf8 single/tables.py
python -IBO -X utf8 single/host.py
python -IBO -X utf8 checks/verify_lean.py PATH_TO_MATHLIB --only Primitive
python -IBO -X utf8 checks/verify_lean.py PATH_TO_MATHLIB
```

[The computation](single/host.c) exposes just the mathematical part of the guest application with a fixed host wrapper. [The ordered outputs](single/native.txt) are the twelve guest results in sequence. The [native replay](single/host.py) compiles the core for the host in a temporary directory and compares all 33,520 bytes. The [other checker](single/tables.py) verifies values, widths, slot identities, denials and successes by merging finite maps in both orders. It independently obtains the two lengths from binomial sums. It tests a deliberately changed pivot, the observed first disagreement and recovery. A first host check wrongly required every subrange of the damaged table to fail. Subranges before the bad row may pass. The corrected check follows the failing branch up the call stack. Ten changes to data or trace structure are separately rejected. The original is retested.

| Row width | Column widths | Binary lengths | Three-value lengths |
|---:|---|---|---|
| 1 | 1, 2, 3, 4, 5, 6 | 1, 2, 3, 4, 5, 6 | 2, 4, 6, 8, 10, 12 |
| 2 | 2, 3, 4, 5 | 5, 9, 14, 20 | 12, 24, 40, 60 |
| 3 | 3, 4 | 19, 34 | 62, 128 |

With unit row width and $q\le4$ the guest enumerated canonical histories of slot names and their values, pruning as soon as a column could no longer work. Independent check for $n$ rows and $b$ distinct names with arbitrary values. Those names partition the rows into $n-b$ pairs and $2b-n$ singletons. Values of a pair must differ. Conversely, at any column a name still required can be set opposite all its current and later rows, matching its one earlier row if present. This realizes every such partition. The count is $n!/[2^{n-b}(n-b)!(2b-n)!]$ for $\lceil n/2\rceil\le b\le\min(n,q)$. Binary names allow only singletons. The checker also counts all one-row extensions and the discarded prefixes. It makes no claim of exhaustive search for wider rows.

## Instrument and integrity

A dedicated PCP-OS guest executed the recursive C routine on one emulated CPU. The host recorded startup, program bytes, sequence, paused state and paired request and response digests. The 626 nested calls in the twelve cases are deterministic work, with 28,822 table entries and 24 introduced defects. A repeated case in reverse order and an oversized case were refused without advancing the accepted sequence. A subsequent referral returned a choice of an alternative list construction. The guest ran that fixed alternative at length 35, giving 595 successes and 630 failures. Only a validated numeric branch and response digest went back to it. This did not execute the model's free text. Replaying the mathematical part needs neither a guest nor a model account.

The host and guest share hardware and some software. The tests address disagreement and substitution, without authenticating the computer against its owner or an attacker controlling every copy. Rebuilding Lean checked 138 selected declarations across 10 sources, of which 18 belong to the compatibility study. The three previously unposted mathematical files are [Terminal](lean/Terminal.lean), [OpenBand](lean/OpenBand.lean) and [Modes](lean/Modes.lean). Their 33 selected declarations concern the earlier finite-depth question only. The older 87 remain in their original six files.

**Next decision.** Can an observable symmetry justify a restriction on the representation of each coordinate without already putting the desired denial into the assumptions? A lift of the symmetry to a particular vocabulary is extra structure and must itself face a countermodel.
