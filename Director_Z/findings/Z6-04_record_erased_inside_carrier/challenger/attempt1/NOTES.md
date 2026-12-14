# NOTES (challenger, Z6-04)  -- appended after each step
Source read: README.md of Z6-04, lines 1-37 only (Construction, Results). Nothing else in the finding opened.

## Step 0: control, prediction by hand before the program
Variant b, start phase 0, bits all 0. Hand: final state (|00>+|11>)_{SR}(|0>+|1>)_A / 2,
so the square end weight of (S=0,R=0,A=0) is 1/4. To be confirmed by program (step 1).

## Step 1-2: program z604check.py (predicates in docstring, written before first run)
Command: python3 z604check.py run1.json   (exit 0, 0.1 s)
C0 control: program gives 1/4 for b, start all 0, end (S,R,A)=(0,0,0). Matches hand prediction.
P1..P9 all pass (E1', E2, E3, E9', E4, E5/E10, E6 both sentences, E7). Failed predicates: none in run1.
Denominators: a,b 8 starts each; c,d 16 starts each; P7 over 48 (variant,start) pairs x 2^n end vertices;
P8/P9 16 start pairs (b start (s,a,r) with c start (s,a,r,r2)).
Extras: Hadamard-before/after-CNOT order changes nothing in a-d (squares identical, all starts).
Start phase matters: in b and d, P(xor == s0) = 1 only for start phase 0; 1/2 for every other start phase.
The README does not say in words that the start is at phase 0 (before H_S): wording gap candidate.

## Step 3: exhaustive search, z604search.py (predicates Q1-Q3 in docstring before first run)
Command: python3 z604search.py 2 4 i,ii,iii s_n2_P4.json  (exit 0, 43.8 s)
n=2 original qubits, P=4 phases, <=1 CNOT per phase: 1296 bases, 1264 qualify (strongly connected etc.).
class i  (copy CNOT x->C only): 10112 pairs, 10048 qualify; count law of original qubits differs in 0; square differs in 1520.
class ii (copy + H_C phase):    50560 pairs, 50560 qualify; count differs in 0; square differs in 7600.
class iii (C feeds back, not a copy): 80896 pairs, 80640 qualify; count differs in 8208 (boundary check: Q-search can detect differences).
Q1 holds on this range.
Command: timeout 170 python3 z604search.py 3 3 i s_n3_P3.json  (exit 0, 23.7 s)
n=3, P=3, class i: 9261 bases, 5928 qualify; 53352 pairs, 47016 qualify; count differs 0; square differs 3858.
Q1 holds on both ranges. Failed predicates in this task: none.
