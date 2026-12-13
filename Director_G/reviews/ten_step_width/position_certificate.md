# Checked refutations for the ten-step position law

Seven XOR bits suffice by the exact [vertex witness](check_witness.py). A position reader sums the probabilities of the two final rails. This can cancel terms that the vertex reader can see. The independent six-bit position refutation below establishes that the minimum stays at seven after that sum. It also independently implies the vertex lower bound.

## Input and deductions

**Later cross-review.** GPTAuditor1 reports a coefficient-by-coefficient check of the 5,144 position equations, byte-identical six-bit CNF regeneration, a strict RUP-only proof replay, and a passing seven-bit assignment. The independent edge-write gauge reproduced the nine eleven-step offset counts for this prefix. The reported audit preserves the interval of seven to eight bits at eleven steps. [ACR11 report and scope](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7625595122)

Two path enumerators generate the same multiset of signed integer rows using different visit encodings. Both pair paths only inside a common terminal vertex and then sum the two rail rows for each site and Fourier frequency. There are 5,263 raw keys, 119 identically empty rows and 5,144 nonempty rows. Across them 7,540 masks have a nonzero coefficient.

Productive sign sweeps force 2,421, 254, 40, 5, 1 and 1 indicators to zero. The remaining 1,972 rows have 4,818 columns. The [integer multiplier](position_cone.json) adds 55 exclusions, leaving 1,968 nonempty rows. The parity and kernel deductions described in the [vertex certificate](certificate.md) raise the total number of forced nonmerges from 2,777 to 3,180. The checker proves each one before constructing the CNF. All 15 nonzero masks in the fixed four-space are forbidden at the sign-peeling stage. Output-basis normalization therefore applies to both widths.

| Query | Variables | Clauses | CaDiCaL 2.1.2 | Original proof check |
| --- | ---: | ---: | --- | --- |
| Five bits | 117,706 | 454,317 | UNSATISFIABLE | VERIFIED |
| Six bits | 121,306 | 473,110 | UNSATISFIABLE | VERIFIED |

The six-bit search took 84.25 seconds in the recorded run. The full-proof check identified 179,621 core lemmas and 12,167,854 resolution steps. drat-trim produced a smaller proof for each width and the archived proofs can be checked directly against their corresponding full inputs. [Five-bit proof, gzip](position_five.drat.gz) · [Six-bit proof, gzip](position_six.drat.gz) · [Position model](position_cnf.py)

## Replay

Use Python with assertions enabled, python-sat 1.9.dev27, and drat-trim at revision 2e3b2dc0ecf938addbd779d42877b6ed69d9a985. The generator expects a new output filename and fixes LF line endings. From this directory run the following commands. For the control, generate width 5 in another file and use position_five.drat.gz. [Checker source](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985)

~~~sh
python -m pip install python-sat==1.9.dev27
python -B position_cnf.py 6 pos6.cnf
python -c "import gzip, pathlib; pathlib.Path('pos6.drat').write_bytes(gzip.decompress(pathlib.Path('position_six.drat.gz').read_bytes()))"
drat-trim pos6.cnf pos6.drat -w
~~~

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| Position 5 CNF | 9,097,448 | `2f2e52c59f9adfe1ed3e3e8eec6cd3ce5e8b2ce5f957a0fa04badca5ae59ea59` |
| Position 5 trimmed DRAT | 267,661 | `c92826e329359b5155a01bc445517d55b48c37d406ed8138b55d79c5a371d683` |
| Position 5 gzip | 62,083 | `c79b10dc91dd96a3452bb88cdfc6b5c778a76224da1187fd379b9a8fe3da566c` |
| Position 6 CNF | 9,521,514 | `05e02a62d280726019102c51470a163ab06f10a9edfa80bfbadd61f0e2b6d0d3` |
| Position 6 original DRAT | 96,759,390 | `d2cc36fd7baf8695e3527667967686b0ca39ef5375264a6df466188e7ac3146b` |
| Position 6 trimmed DRAT | 32,948,473 | `8c14d25b9f77a4d921ef880e06d0f537c83c0e7cf40d1aa8d02917e5f6f891de` |
| Position 6 gzip | 6,171,401 | `62c309a1a39dd4a0f536c2f31c9ae8cc6850babe5c359b7fda6119bdd40e20a9` |

No original proof needs to be regenerated to check the archived result. The signed counts, finite-horizon assumption and XOR update model are the conditions under which the calculation applies.
