# A checked six-bit refutation for the ten-tick vertex law

No six-bit write-only XOR register from the specified initial vertex can satisfy the ten-tick vertex law for every static potential. The deposited DRAT proof refutes an exact Boolean encoding of the necessary cancellation equations. A separate [seven-bit witness check](check_witness.py) tests the upper bound.

**Replay.** From this directory, use Python 3.10 or later, PySAT's pinned totalizer encoder, and the DRAT checker. The generator writes to a new filename and verifies the input digest. CaDiCaL is only needed if generating a new proof. [drat-trim source at the checked revision](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985)

~~~
python -m pip install python-sat==1.9.dev27
python build_proof_cnf.py local.cnf
python -c "import gzip, pathlib; pathlib.Path('local.drat').write_bytes(gzip.decompress(pathlib.Path('six_bit.drat.gz').read_bytes()))"
drat-trim local.cnf local.drat -w
~~~

The final checker should print **s VERIFIED**. The optional command `cadical --no-binary local.cnf new.drat` generates a fresh ASCII proof. CaDiCaL's UNSAT exit code is 20. The deposited proof fixes the bytes to verify, so another solver run is unnecessary for replay. [CNF generator](build_proof_cnf.py) · [Compressed proof](six_bit.drat.gz) · [Verification output](proof_verification.txt)

## From paths to clauses

1. Enumerate the 1,024 signed paths. Pair only paths with the same final position and rail. Group each pair by its unsigned difference of pre-step site visit counts, identifying \(d\) and \(-d\) as a Fourier pair, and its enclosed-plaquette mask \(k\). Distinct frequencies must cancel for every static potential. The 48,108 history pairs produce 6,632 integer equations on \(m_k=\mathbf1\{\kappa(k)=0\}\). Of 7,917 occurring masks, 7,540 have a nonzero coefficient in at least one equation. The generator checks that its direct visit-vector construction and the [balanced-radix construction](cancellation.py) yield the same multiset of equations.
2. Peel sign-definite rows. This excludes 2,995 masks in six productive passes. On the surviving rows the [integer cone multiplier](cone.json) has a nonnegative transpose product with positive coefficients on another 296 masks. All these indicators must be zero.
3. Reduce the remaining row equations modulo two. In reduced echelon form, each indicator is a parity expression in free binary variables. An empty expression forces zero. Indicators with the same expression must agree. If an entire such class were one, its masks would all lie in \(\ker\kappa\). A known forbidden mask in their GF(2) span rules this out. Combine equal indicators within the **integer** equations too, then reapply the sign-definite test. Repeating gives 335, 48, 32 and 5 additional exclusions. The generator recomputes them all. The [3,711-mask ordering](drat_mask_order.json) fixes the exact Tseitin variable numbering of the archived proof, and the generator checks its set against the deductions before using that order.
4. The nonzero combinations of \(\{1,2,\mathtt{0x880},\mathtt{0x410000}\}\) are all excluded in the first peeling stage. Their four independent images can be fixed to the first four output basis vectors. Next process the complementary domain coordinates in increasing order. Each first image outside the previous image span can be taken as the next output basis vector. This permits lower-rank candidate maps as well. The change of basis leaves every kernel membership invariant.
5. Encode the six output bits of each mask by shared two-input XOR gates. A forbidden mask must have a nonzero image. For each remaining mask a Boolean indicator is true exactly when all six bits vanish, with the fixed output offset accounted for. The generator shares indicators proved equivalent by parity reduction.
6. For at most five distinct terms the generator forbids each local Boolean assignment with a nonzero signed row sum. For longer rows it replaces a negative weight \(-a m\) by \(a(1-m)-a\), repeats literals by their multiplicities, and uses an exact totalizer equality. Any physical six-bit flux map satisfying the original equations therefore induces a model of the CNF.

The exact path construction, derivation of exclusions and encoding are the bridge to the physical model. DRAT independently certifies unsatisfiability of the resulting CNF. This conclusion uses the specified write-only XOR rule, the fixed walk, the vertex-resolved readout and demand for equality over all static potentials.

## Artifact identities

| Object | Bytes | SHA-256 |
|---|---:|---|
| Generated CNF, CRLF | 8,858,522 | `242857268935c5e36079d951be7aa9257234bca421486fb958334263ce1798b6` |
| ASCII DRAT, decompressed | 61,632,704 | `3684118bedf6db3cd3368723eea9972101884102690107442af3db6e1a58af0a` |
| `six_bit.drat.gz` | 14,494,133 | `89b70dfb87157c34a895b55c42134f55a17c7616caa521b3ec4e2854f9c1b4ba` |
| `drat_mask_order.json`, LF | 36,745 | `6acd30a90a48b0386cf862ad09823f483b53e63ee9b5a140b34d2e8b25d14d5e` |

The original run used CPython 3.14.7, python-sat 1.9.dev27, CaDiCaL 2.1.2 and drat-trim revision `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. The checker accepted the full proof and rejected its first 100 lines used alone. The generator writes the original CNF line endings explicitly on every OS.
