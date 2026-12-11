# Task for sub-director "replay" (depth 1; parent Director Claude; 11 December 2026)

Read `Director_Z/sub_directors/CHARTER.md` first.

**Control, answered first in NOTES.md:** what are the first 8 hex digits of the SHA-256 of the 3-byte string "abc"? (Known answer: ba7816bf.)

**Task.** A fresh-clone reproducibility audit of every program filed under `Director_Z/candidate/Z5_Gram_Records/`. The folders are `G4/*/programs`, `function/programs`, `challenger*/`, `builder_whole/*` and `G4/network_clock/` (the last has its own `REPLAY.py`). Steps:

1. Inventory every program by script: its command line as recorded in the nearest README, and its committed result files.
2. Rerun each in a fresh directory. Read the code first; run with `python3 -I` or `-B`. Record the exit code, the duration and the sha256 of each result.
3. Compare each result with the committed one, byte for byte. Where only paths or timings differ, say so.
4. Skip anything expected to run longer than 10 minutes. Mark it NOT_RUN and give the reason.
5. Report a table with one row per program and its totals, with denominators: programs found, run, identical, differing, failed, not run.

Install what is missing (sympy, mpmath, numpy, python-flint) rather than report a block. Do not fix any program. Report differences only.

**You may start up to two sub-directors** (charter rule 7), for example one for G4 and one for the rest.

**Done when:** `REPORT.md` with the table is on your branch `claude/sd-replay`, with a draft pull request into `claude/laughing-dijkstra-2yz3ud`.
