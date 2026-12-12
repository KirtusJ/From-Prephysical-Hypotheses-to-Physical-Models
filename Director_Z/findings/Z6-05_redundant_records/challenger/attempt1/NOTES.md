# Challenger attempt1 notes (separated first pass, same model family as the director: not independent)

## Step 0: CONTROL (answered first)
Single-qubit carrier, phase "H on S", period 1, start bit 0, square end law after 2 steps:
w(0) = 1, w(1) = 0 (amplitudes 2 and 0; walks 0-0-0 (+1), 0-1-0 (+1) to 0; 0-0-1 (+1), 0-1-1 (-1) to 1).
Command: python3 control.py  -> control_out.txt

## Step 1: read ../STATEMENT.md; wrote challenge.py with predicates P0-P11 in docstring before first run.

## Step 2: run1, k=1..4: python3 challenge.py 4 result_k4_run1.txt (3.7 s)
P0-P7, P11, P9-F2, P9-F3det all pass. P8 FAILS 120/120 as anticipated: for E full the S-marginal is 1/2, not s_S
(S alone is not restored; only the parity with all R readings is). P9 fails 429/840: under other sign conventions the
F3 parity is still deterministic but equals s_S xor 1 in some cases. The "F3 constant by convention" summary in run1 is
BUGGY (Python `True and 0 or ...` maps parity 0 to None); kept as is; fixed in followup.py.
P10 (A position) was listed but NOT implemented in challenge.py; recorded as not checked by program
(A has no CNOT and only an H; position is a relabeling).

## Step 3: followup and k=5
python3 followup.py result_followup_run1.txt : under the text's convention (1,1) parity == s_S, 120/120 starts (k=1..4).
Under the other uniform sign conventions the parity is still a function of s_S alone (Q2: 0 failures) but equals
s_S xor 1 for (0,1) all k, for (1,0) at even k, for (0,0) at odd k. F3's constant is convention-dependent; the text fixes it.
python3 challenge.py 5 result_k5_run1.txt (9.4 s): P0-P7 pass at k=1..5 (F2 5208 starts, F3 248, F5' 10912, F6 5456,
structure 62 carriers). P9, P11 gated to k<=4 (same counts as run1). P8 fails 248/248 (kept).
Reading: count side holds in the precise form P7 (count end law = uniform on phase-0 slice of the start's SCC).
Not computed: path (multi-time) statistics under the count do depend on E (e.g. R1 end == R1 after phase 1 has
probability 1 if 1 not in E, 1/2 if 1 in E) -- by argument only; the Reading restricts itself to the end law.
