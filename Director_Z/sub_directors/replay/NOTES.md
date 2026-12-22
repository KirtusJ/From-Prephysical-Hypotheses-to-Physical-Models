# Notes of sub-director "replay" (depth 1), appended as work goes

## Control (answered first)
`printf abc | sha256sum` gives `ba7816bf8f01cfea...`; first 8 hex digits **ba7816bf**, matching the known answer.

## Scope decision
52 `.py` files under `Director_Z/candidate/Z5_Gram_Records/`. In scope by the brief: `G4/programs/` and `G4/*/programs/`, `G4/challenger/` (read as "challenger*"), `G4/network_clock/`, `function/programs/`, `challenger_whole/`, `builder_whole/`. Out of scope: `micro_review/new_statements_1/check.py` (not named in the brief; listed, not run). No sub-directors started: the inventory is small enough for one session.

## Step log
- Tools present: Python 3.13.18, sympy 1.14.0, numpy 2.5.3, scipy, mpmath, python-flint 0.9.0 (nothing installed).
- Read before running: every script was grepped for subprocess/network/os.system calls; only `G4/network_clock/REPLAY.py` uses subprocess (to run the ten network_clock checkers).
- Harness `replay.py` (predicates in docstring). Batch b1: harness error (path `G4/G4/programs`), exit 2 on nine rows; kept as `records/b1_harness_error.jsonl`. The five other rows of b1 (f10, f10_followup, recheck, galois, galois_followup) ran and were identical.
- Batch b2: the nine G4/programs rows plus the network_clock copy of network_exact: all exit 0, all byte-identical.

## Completion, 22 December 2026 (a later session)
- The first session stopped at a usage limit after b2. All rows were run again from a fresh clone of `claude/laughing-dijkstra-2yz3ud` at `43179cf`, which holds 59 `.py` files (seven newer than this brief). `replay.py` and its records are left as they were; the new driver is `replay_tip.py`.
- sympy, mpmath, scipy and python-flint were missing and were installed.
- First batch: 58 programs, `records/tip_43179cf.jsonl`. `sorkin_v1_stopped.py` was timed at about 7.5 minutes, added to the driver after that batch started, and took 10.0 (`records/tip_43179cf_sorkin1.jsonl`; its empty "MIXED" label means nothing to compare).
- Three rows labelled DIFFERENT were diffed by hand: only `wall_seconds` or absolute paths differ.
