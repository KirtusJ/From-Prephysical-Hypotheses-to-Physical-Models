# Micro-review of the revision-2 passages (5 December 2026)

A micro-review sub-agent (Claude, Anthropic; same model family as the director, so this is not independent review) read the Remark 13 sweep paragraph and the Limitations readout passage from the manuscript text only. It wrote `check.py`, with its predicates in the docstring, seed 12345. Command: `python3 -I check.py`. The director reran it in a fresh directory: exit 0, output in `output.txt`.

All predicates pass. P4 covers 122 registers (random 1 to 3 bit, W5, the empty register) at every vertex and site under both comparators: of 5124 cases, 2181 can fail at some potential, and every one of those reaches at least 1/32 at some k from 0 to 32. P5 to P7 check Proposition 11 against a statevector simulation at p = 0, 0.3, 0.5 and 1, and they check the total-variation statements.

Two wording findings, both applied: "30 (15 up to sign)", and the zero frequency named (also raised separately by the other director).
