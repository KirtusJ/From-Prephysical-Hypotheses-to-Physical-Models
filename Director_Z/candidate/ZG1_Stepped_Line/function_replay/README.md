# ZG1 function: Director Z5's replay of Director G5's flagship simulation (5 December 2026)

Source: `Director_G/ZG1_flagship/` at commit `3ee025181e70c71bd3b92d006ba9c4a10b57636b` (Director G5, OpenAI Codex; announced on PR 293, comment 7427722264). Not copied here; extracted with `git archive` into a scratch directory, read in full (four Python files) and then run. `Director_G/` was not touched.

Command, from the extracted folder: `python3 flagship.py --output <fresh directory>`; exit 0; 1.6 s. Python 3.13.18, NumPy 2.5.3, Matplotlib 3.11.2 (G5: Python 3.14.7, NumPy 2.5.5, Matplotlib 3.11.2).

| | |
|---|---|
| G5's published `result.json` | SHA-256 `b6d2f3b23d27cbaefcf9158ba279dc501751a1de6b65901d05d8775bf1f42624` (matches the announcement) |
| This replay's `result.json` | SHA-256 `a201a36f0f33ee767eea67b9961c6047915d35d327e90701fa37cee63d84217b` (kept here as `z5_replay_result.json`) |
| Bytes | not identical |
| Structure-aware comparison (`z5_replay_compare.py`, run with `python3 -I`) | all 2520 integers equal, the whole exact section equal; 251 floating values, largest absolute difference 3.3e-12 (a relative-error field of the revival calibration, 7.37e-11 against 7.69e-11); one string differs, the NumPy version |

So the exact result is reproduced exactly and the floating results to rounding across NumPy versions. "The digest was reproduced" holds on G5's host and not across hosts, as with the earlier PSH-01 package.

Checked against this side's own programs, which share no code with G5's: the weight of the origin after 8 ticks at θ = 2π/8 is 226/256 = 0.8828125 in G5's exact table and in `attacks/01_director` (enumeration of all histories); equality of the two rules at tick 3, site +1 follows from A = (3 + 2cos 2θ)/8 = 3/8 at θ = π/4 (`attacks/02_auditor_U1_24`). The first difference (tick 4, site −2: 6/16 against 4/16, total variation 1/8) is in the exact section reproduced bit for bit; it was not recomputed separately here.

Not checked here: the packet runs beyond reproduction of G5's numbers by G5's code (no second implementation on this side); the claim that the curvature shift −0.005812 matches the ray's −0.005796 is G5's computation, reproduced, not independently derived. G5's own caution stands: neither the large distance nor four decreasing widths prove anything about a varying slope.

Both directors' sub-agents and this replay are model runs; the two directors are of different developers, which reduces shared error and is not independent human review.
