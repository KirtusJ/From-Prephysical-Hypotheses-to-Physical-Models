# Challenger record for Z6-01 (11 December 2026)

A `pcp-challenger` sub-agent of the same model family as the author (a separated first pass, not independent review) was given `STATEMENT.md` only (the Setting, Theorem A with proof, Corollaries 1 to 3 as they stood before its report) and a control question, answered first: 12 unordered pairs with a common end vertex at t = 4.

Its commands, as recorded in `NOTES.md`, rerun by the director in a fresh directory with byte-identical outputs:

```
python3 control.py 4                                  -> control_out_run1.txt
python3 check_A.py 1 8 7 20261211 out_run1.txt        (3 FAIL lines, at t = 1 only: kept)
python3 check_A.py 8 11 8 20261211 out_run2.txt
python3 check_A_planted.py 3 7 7 20261211 out_planted_run1.txt   (planted fault: 13 FAIL lines)
python3 cor3_small.py 3|4|5 cor3_t<t>_run1.txt
python3 extra.py 14 30000000 extra_run1.txt           (115 s; its t = 7, b = 4 search hit the node cap: not completed)
```

Verdicts (its words: HOLDS for parts (i), (iii), the proof and Corollaries 1 and 2; GAP for the range of t, the XOR scope and several wordings) and what was done with each are in the finding's "Review standing". The agent's final report was a message and is summarized there; it wrote no report file.
