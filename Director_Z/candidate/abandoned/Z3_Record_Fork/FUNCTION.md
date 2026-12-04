# Z3 Record Fork: Function

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026.

## Exact instances

Program: [`Director_Z/computation/z5/z3_instances.py`](../../computation/z5/z3_instances.py), SHA-256 `9ddce5cb242f50e3992b5e476e16d0ea35169a85773410d87ff6060caff9e881`. Predicates are in its docstring, fixed before the first run. Standard library only, exact integer arithmetic, no randomness.

Command, run in a fresh directory twice; the result files were byte-identical, and a third run in the same directory refused to overwrite (exit 1):

```
python3 -I -B Director_Z/computation/z5/z3_instances.py 3,4,5,6 3 3
```

Result: [`z3_instances_result.json`](../../computation/z5/z3_instances_result.json), SHA-256 `d0e37479c4b25563cdff11b67df0ba6c989c4bb3d05d72f6ac93ca23724403c8`. Exit 0; 4 of 4 carriers qualify under the hypothesis check H0.

| Instance | Checks | Statement | Result on rings n = 3, 4, 5, 6 |
|---|---|---|---|
| H0 | A^T A = 2I exactly; in- and out-degree 2 | hypothesis of G10 Thm 5.2 and S1 | 4 of 4 qualify |
| Z3-I1 (P1) | consistency of the squared rule with factor 2, every event of length ≤ 3 from (0,+1) | F6 | holds on 274 events per carrier |
| Z3-I2 (P2) | powers 1, 3, 4 of the modulus break consistency | G10 Theorem 5.2 (G10-01-04), an instance | breaks for each power |
| Z3-I3 (P3) | Sorkin third-order term zero; a second-order term non-zero | F3 | I3 = 0 on 1736 disjoint triples of events of at most two walks, length 3; I2 ≠ 0 somewhere |
| Z3-I4 (P4) | with the walk kept as a record, the squared rule equals the count | F4 | holds on 274 events |
| Z3-I5 (P5) | trivial gains: count consistent, square not | F9 | holds |

**Limits of these instances.** One carrier family (the Hadamard-type signed ring) and one gain group (±1). Events of length at most 3, from one start vertex. The Sorkin check uses only events of one or two walks. The strong-connectivity proviso of F1 (derived digraph) is not checked, and F1, F2, F5, F7, F8 are not recomputed here; they are taken from the issued manuscripts, which are unrefereed (status PROOF_IN_MANUSCRIPT).

## Predictions that could fail

Each is what the candidate, taken as true, would lead one to expect; none has been tested here against data.

1. **No third-order interference** (from F3). Any reproducible non-zero Sorkin term at the level of a three-path experiment breaks S4. This is also a prediction of standard quantum mechanics, so it does not distinguish the candidate from it.
2. **Interference is lost by which-history records, not by gain records** (from S5 with F4 and G10-01-11). An apparatus that records only the accumulated phase class of a path (and not which path) leaves the squared rule. A demonstration that recording only a phase label, without distinguishing paths, produces additive (classical) statistics breaks S5.
3. **Bounded-order force resolution** (from S8 with F8). On a carrier whose gains have order at most q, the smallest uniform force represented exactly moves the quasi-momentum by 2π/q per step. Exact uniform forces below that step require gains of higher order. This is candidate-specific and concerns the carrier, not yet any laboratory quantity: S6 and S7 give no units.
