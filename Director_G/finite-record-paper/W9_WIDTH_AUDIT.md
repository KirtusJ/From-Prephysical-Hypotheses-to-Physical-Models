# Nine-step register-width audit

The question is whether a predetermined five-bit write-only XOR register can give the classical binomial position distribution for a Hadamard walk from the basis vertex `(0,+)` after nine steps, for every static site potential. Measurements are terminal Born measurements. A negative answer also rules out five bits for the vertex distribution, whose position marginal is fixed. Appending zero bits embeds every narrower register into the five-bit class. These implications use the stipulated register operations and fixed launch.

## Mathematical interpretation of the formula

The input contains 512 histories, 28 independent plaquette fluxes, 2,285 distinct enclosed masks and 2,030 signed equations indexed by position and visit-count difference up to sign. The DIMACS encoding has 96,359 Boolean variables and 356,590 clauses. Its SHA-256, using LF line endings, is `bef301fc3e3acae26b858f5c64108aa307c5b6d7a313382285455316dde4c157`.

Starting with two copies of the initial walker, the independent calculation evolves the integer density matrix one tick at a time. It retains the two sites, both rails, the phase difference and the accumulated XOR mask. Balanced base 19 uniquely encodes the vector of differences in the interval from −9 to 9 at each site. Summing equal final sites and rails recovers the binomial diagonal counts and every signed coefficient in the encoder, including the factor of two for ordered pairs.

Permuting register bits preserves all merge flags. Each adjacent-row comparison is therefore allowed to impose descending lexicographic order. The audit checks the actual clauses' two-state transitions on all prefix orders. It checks every XOR gate and merge flag in the resulting formula and verifies that the auxiliary variables for the comparators and the signed equations have disjoint scopes.

For fixed merge flags, each equation's clause block is Horn in its auxiliary variables. Its definite clauses determine the least extension. The other clauses have only negative auxiliary occurrences, so they accept some extension exactly when they accept the least one. The audit constructs a reduced ordered binary decision diagram for that projected predicate and checks canonical equality against a separate signed-sum recurrence. This covers 279,645,182,654 local flag assignments across the 2,030 rows, including the largest rows with 37 flags. The count sums assignments over individual rows. As a control on the projection checker, exhaustive SAT truth tables agreed on 195 small examples with and without a single deleted clause, distinguishing 123 equivalent from 72 inequivalent blocks.

## Upper bound

A fresh six-bit model gives zero residuals in all 2,030 integer equations. The largest probability discrepancy on 20 seeded fields was approximately `8.33e-17`. The exact cancellation gives the all-field result. Independently, the six-bit word in Proposition 13 has vanishing signed coefficients at each final vertex. Its diagonal counts at site `2j−9` for final direction `a` are the binomial coefficients `choose(8, j−1[a=+])`, with out-of-range indices assigned zero.

## Reproduction

Use the deposited [encoder at 7f788393](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7f78839387776554b1e7799545e45ebb430f2f15/Director_Z/papers/write_only_records/checks/widths/w8sat.py). Run from a fresh directory using Python with assertions enabled and `python-sat==1.9.dev25`. The five-bit solver is CaDiCaL 1.5.3. Give the final replay command an executable built from [drat-trim 2e3b2dc0](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0) and a new output directory. Allow disk space for the binary solver trace, exported text proof and checker logs.

```
python w8sat.py 9 6 upper.json
python w9_projection_audit.py w8sat.py
python w9_replay.py w8sat.py /path/to/drat-trim proof-output
```

The projection audit imports the two adjacent `w8_` audit modules. The replay streams PySAT's own proof decoder in clause-aligned batches and writes LF text; its eight-step control reproduced the reference DRAT bytes. The checker tests the complete proof and a deliberately incomplete clause-aligned prefix. The unmodified upstream command `python w8sat.py 9 5 lower.json lex,proof` uses more memory for conversion. Different proof hashes for the same DIMACS file require checking each proof against that file.

## Independent verdict

The fresh solve returned UNSAT. The exported proof is 1,054,582,169 bytes with SHA-256 `313c478ad48fee9a2ecd2072a91c11206e9828ff3f0600d35e1de6aa6d8fcd14`. The local drat-trim executable (SHA-256 `fb1e93660987119aff4b97b76ed3b4f645bfd81dd2bb5788096a75e669721f07`) returned `s VERIFIED` for the full proof on the pinned DIMACS file and `s NOT VERIFIED` for a clause-aligned prefix. The accepted core contains 51,970 original clauses and 4,328,677 of 7,148,701 lemmas, using 128,886,131 resolution steps. The checker’s elapsed-time field was negative on this Windows build, so it is omitted as a timing measurement. The certificate differs from the original team's proof for the same CNF.

Together with the six-bit vertex witness this establishes a minimum of six bits for both the position and vertex laws at nine steps under the stated XOR model. The signed submission manuscript treats widths through eight steps.
