# Reproduction of conditional calculations

Run from this directory using Python 3.11 or later. U1 archive checks use the standard library. U3 also requires `python-flint` 0.9.0. A failed comparison raises an exception under `-O` as well. Archive checks read stored evidence. They do not build a theorem, observe a particle or boot a machine.

```sh
python -IBO -X utf8 checks/u1.py
```

For U1 the expected result includes 15 rational enclosures, a largest response width of 23 units at scale $10^8$, $55/73$, $128/73$, five adverse numerical controls and 20 selected declarations.

## Formal checks

Use Lean 4.19.0, commit `6caaee842e94`, with an already built Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies. Supply absolute paths. The checker runs in a temporary directory, checks source names and `#print axioms` output, and permits only `propext`, `Classical.choice` and `Quot.sound`. This assumes trustworthy installed executables, imported libraries and object files. No downloads are performed. For an individual rerun append `--only HiggsThreshold`. Use `--save` with a fresh path outside this directory for a machine-readable receipt.

```sh
python -IBO -X utf8 checks/verify_lean.py /path/to/mathlib4 --lean /path/to/lean
```

## Fresh PCP-OS check

The archived x86-64 run used a disposable copy of a PCP-OS 0.3.1 UEFI research disk, 1920 × 1080 display, no network, one emulated processor and 256 MiB RAM. The disk, firmware, emulator, compilers and libraries are **external prerequisites**, not redistributed in this directory. The Windows runner requires the existing research installation, PyFatFS, and the LLVM tools in the Lean installation. Inspect `guest/run.py` for the layout and exact pinned inputs. The disposable output must be given a **fresh** folder to preserve the archived evidence.

```sh
python -IBO -X utf8 guest/run.py U1_Threshold --work /path/to/work --out /path/to/new-receipts
```

Compare the ordered `payload` list with [the stored JSON](guest/logs/U1_Threshold.json). The [transcript](guest/logs/U1_Threshold.serial) includes incidental boot details that can vary. For an ordinary local process with the same C arithmetic, compile `guest/U1_Threshold.c` with `-DHOST` and compare stdout to that list. This is a fallback for checking arithmetic only. Record fresh compiler and boot evidence separately.

The receipts link measurements to archived source files in this record under ordinary trust in the parent environment. No cryptographic attestation, isolation against a dishonest host, independent physical measurement, or fully verified compiler is claimed.

## U3 crossing and triplet threshold

Use an environment with `python-flint==0.9.0` installed. The verification run used Python 3.14.7. The comparison proof uses exact fractions. The Taylor calculation uses 128-bit Arb enclosures. Either part may be run on its own via `checks/u3_bounds.py` or `checks/u3_taylor.py`. The combined command compares the independently entered laws, checks the five archived theorem records and matches the stored guest results against 12 cases at two mesh sizes. The second command repeats the event and mass brackets with more steps and a higher Taylor order.

```sh
python -IBO -X utf8 checks/u3.py
python -IBO -X utf8 -c "import sys;sys.path.insert(0,'checks');import u3_taylor as t;t.checks(160,16)"
```

For a fresh Lean run choose `--only CrossingOrder`. For a new PCP-OS run use the guest command with `U3_Crossing` and a new output directory. Compare against [the crossing receipt](guest/logs/U3_Crossing.json). Its 24 rows list step count, case index, $10^3 a$, $10^6 s$, $10^6 g$, $10^3 y_t$, conversion flag, upper law code (1 inactive, 2 active), and the crossing time and residual at scale $10^9$. The guest and Taylor solvers use the same stipulated physical coefficients. Their numerical methods differ. No small sign near a decision boundary relies on the guest.

## U4 director calculations

Each subdirectory supplies a self-contained standard-library verifier and its own guest source and receipts. These are separate from the supplied packet. From the directory containing this file run

```sh
python -IBO -X utf8 reviews/U4A/verify.py
```

For a fresh boot, copy the desired C source and the common [runner](guest/run.py) beside each other into a new scratch directory, preserving their bytes. Use an external output folder and the command in the fresh PCP-OS section with that copy of the runner, replacing `U1_Threshold` with the chosen stem, e.g. `U4A_Finiteness`. The companion receipt is named after the stem within that review's `logs` directory. Fresh evidence can vary with startup details. The verifying programs compare canonical result rows. The ability to run a fresh boot assumes the same separately installed research disk and toolchain.

## U4D root degrees

```sh
python -IBO -X utf8 checks/u4d.py
```

Requires the U4A review directory and the Python standard library. Checks the U4A Gram inequalities afresh, 210 signed linear bounds, four witnesses, 15 guest rows and nine formal records. Choose `RootLift` as the Lean module and `U4D_Charges` as the common runner argument for fresh executions. The two squared Gram identities and integer exceptions are checked in Lean. The face selection, projection enumeration and geometric arguments require the separate proofs and programs.

## U4F equality classes and indices

```sh
python -IBO -X utf8 checks/u4f.py
```

The standard library, U4D host source and U4A review directory are required. The host regenerates the list of Gram matrices, checks all 383 guest inputs and summary rows and compares the full tab-separated catalogue, including witnesses. The eleven Lean records belong to `RootIndex`. Use `U4F_Indices` with the common guest runner. The proof of the lattice embedding and the geometry are in [the text](RootIndex.md).

## U4I simultaneous roots

```sh
python -IBO -X utf8 checks/u4i.py
```

Uses the U4F dependencies. Compares 383 guest summaries and the [full arithmetic obstruction table](catalogue/Obstructions.tsv). The `case` column starts at 1 and is repeated when two integral choices of inner products survive the real test. The `gram` column starts at 0 and indexes the sorted list of Gram representatives. The Lean module is `RootTriples`, the guest stem `U4I_Three`. [Scope of the checked claims](RootTriples.md).

## U4J hidden flux

```sh
python -IBO -X utf8 checks/u4j.py --angles
```

The default check (without `--angles`) uses the [U4I table](catalogue/Obstructions.tsv), compares all coordinates and both lower-bound minors against the guest and regenerates the [visible and hidden witnesses](catalogue/HiddenFlux.tsv). The two tables join on `case`. Every row has three undoubled visible roots followed by four doubled visible columns after the hidden coefficients. The hidden root is any fixed root in the second factor. The guest prints case number, squared coefficient norm, four hidden Chern projections and two pairs of minors, zero when unused. The extra switch checks 4,861 fixed-product cases by rational and local tests. Use `FluxShare` and `U4J_Hidden` for fresh Lean and guest runs. [Scope and proof](HiddenFlux.md).

## U4K residuals and descent

```sh
python -IBO -X utf8 checks/u4k.py
```

Requires the U4J dependencies. Recomputes the 4,861 fixed-product tests, the 32 remaining inputs and the [split catalogue](catalogue/SplitSlopes.tsv). Here `case` runs from 1 to 32 within U4K, independently of U4J numbering. Each line gives the total data, a hidden Gram, feasibility flags and the rational residual numerator and denominator. The last pivot is the last nonzero bordered minor. `bad2` marks a visible obstruction at two and `odd_checks` counts placements checked for a singleton degree when required.

Use `SplitTest` and `U4K_Slopes` with the shared Lean and guest runners. Guest rows give index, Gram number, nonzero real-feasible hidden count, count satisfying the lattice half-sum test, zero residual counts with and without that test (disjoint), minimum scaled residual and scale, and sum of scaled residuals within the half-sum test. These figures precede the visible arithmetic test after excluding the original zero matrix. See [scope](SplitSlopes.md).

## U4M

The four component directories each contain a report, freestanding guest program, serial record, receipt and host verifier. The host commands below include the source tables, an alternative basis audit and a comparison to the restricted allocation. Use the repository layout.

```sh
python -IBO -X utf8 reviews/U4G/verify.py
python -IBO -X utf8 reviews/U4H/verify.py --catalogue catalogue
python -IBO -X utf8 reviews/U4L/verify.py --catalogue catalogue
python -IBO -X utf8 reviews/U4N/verify.py --catalogue catalogue --fixed catalogue --audit-bases
```

For the doubled coordinate convention and the distinction between an orbit, a mark and a choice of hidden witness see [U4N](reviews/U4N/report.md). The verifier reconstructs the complete projection in `Placements.tsv`. It also exposes the larger set of 3,642 records, including the cases that fail the subgroup or slope tests.

## U4X

```sh
python -IBO -X utf8 reviews/U4C/verify.py
python -IBO -X utf8 reviews/U4B/verify.py
python -IBO -X utf8 reviews/U4E/verify.py
```

Each program reads its own source, receipt and serial trace relative to its file. The reports distinguish executed checks on finite data from geometric arguments. In particular the 68 rational ranks in U4B check the moving-fibre calculation. Local completeness uses the deformation argument in the report.

## U4Y, U4Z, U4P and U4R

```sh
python -IBO -X utf8 checks/u4y.py
python -IBO -X utf8 reviews/U4P/verify.py
python -IBO -X utf8 reviews/U4R/verify.py
```

Apply the same Lean instructions to `ChargeBound` and `GaugeLattice`. The two receipts `U4Y.json` and `U4Z.json` cover 16 and 8 declarations respectively. In `U4Y_Charge` the 178 rows of type 1 give the one-based placement and the first three unnormalized sums of signed-index powers. Type 2 gives the nonempty six-bit subsets with index of the sum. Type 3 gives ordered differences. Type 4 lists the control number, denominator, first and third projections, visible norm squared, three times the hidden cost and the cubic weak moment. The control vectors are integer numerators, in order the optimum for quarks, the two isolated solutions, the weak-compatible point of the continuous family and the spectator. The [U4R instructions](reviews/U4R/report.md) include regenerating the complementary input from U4N.

## U4S and U4W

```sh
python -IBO -X utf8 checks/u4s.py
python -IBO -X utf8 reviews/U4W/verify.py
```

Formal module `CyclicExtension` has log `lean/U4S.json`. Guest names are `U4S_Cycle` and `U4W_Wilson`. U4S record 0 gives line ordinal in order $A,B,C,L_1L_6,L_4L_6,L_5L_6$, Koszul shift, character and the two ambient involution multiplicities. Record 1 gives arrow characters $A,B$, ambient and boundary support counts and the signed minor in §5 of [Cycle](Cycle.md). Record 2 gives each row of that matrix. Record 3 gives a free column and the six leading entries of the solution with that free entry set to the determinant and the other free entries zero. Record 4 checks the corner minor for the tensor with line six. Indices start at zero. [U4W](reviews/U4W/report.md) uses the U4R tables.

## U4T and U4V

```sh
python -IBO -X utf8 checks/u4t.py
python -IBO -X utf8 reviews/U4V/verify.py
```

Formal module `JointCycle` has receipt `lean/U4T.json`. Guest names are `U4T_Joint` and `U4V_Enhanced`. For U4T, record 1 gives the deck character, source dimension, target dimension and rank of multiplication for $4-6$. Record 0 gives the two arrow characters, $d,\delta$ and six solved coefficients in [Joint deformations](JointCycle.md). Records 2, 3 and 6 give those two characters, the character of the source before mixing, the matrix in row order, its rank and the determinant on the first pivot columns when of full row rank, or zero. For line 2 the third character is $\chi_4+\chi_2$, for line 3 it is $\chi_1+\chi_3$, and for line 6 it is $\chi_5+\chi_6$. Scalars are residues modulo 1009. See [the six-line argument](ColorBlock.md) for the rational calculation. [U4V](reviews/U4V/report.md) uses the U4R tables.

## U4Q

```sh
python -IBO -X utf8 checks/u4q.py
```

Apply the same formal replay to `SecondaryCup`, receipt `lean/U4Q.json`, and the guest procedure to `U4Q_Secondary`. Records 0, 1, 2, 3 and 6 retain the U4T meanings using the new direction. Records 4 and 7 contain $f,g$, the matrix entries in row order and the determinant for the exterior and secondary tests respectively. Record 5 contains $f,g,h$, the three solved coordinates of the extension through line 2, the three-by-sixteen product matrix and the minor on the first pivot columns. See [Sharp](Sharp.md) for conventions.

## U18

```sh
python -IBO -X utf8 checks/u18.py
```

Formal module `WeakPairs` has log `lean/U18.json`. The guest name is `U18_Weak`. Rows start with $f,g,h,o,r$ in [WeakPairs](WeakPairs.md). They continue with six solved coordinates of $a$, three of $p$, the determinants for $c$ and $p$ on the $25R$ source, the stacked determinant, the augmented rank and the minor on the first independent augmented columns. Scalars are residues modulo 1009. For the U4Q color argument run `checks/u4q.py` as well.

## U2

```sh
python -IBO -X utf8 checks/u2.py
```

The formal modules and their single-module logs are `SoftMatching` (`lean/U2m.json`), `UnsignedMass` (`lean/U2p.json`), `ComplexShift` (`lean/U2c.json`). Guest `U2_Phase` writes rows keyed as follows.

1. Count of the $3^7$ signed input grid, positive projected mass count, vanishing residual count, vanishing residual with nonzero adjoint and positive projected mass count, sum of squared residuals.
2. $10^6D$ and $-73^2 10^{12}N(u,D,-u)/2$ at $u=110/73$.
3. Upper radius numerator and denominator, triangle count, first, last and number of displacements excluded by that radius, in steps of $1/1000$.
4. $20x,9h,cR,cS,3600c^2\det M$ with $c=719100$.
5. $341172$ times the squared moduli of $1,z,w,11-5z/3+w,1-3z+w,3-2z$ in order.

The grid in row 1 is an algebraic control. Positivity and the other physical requirements are not imposed on its inputs. See [Matching](Matching.md) and [Phases](Phases.md).

## U18C, U20 and U21Y

[U18C](reviews/U18C/report.md) is an analytic check of U18. Run the following from this directory.

```sh
python -IBO -X utf8 reviews/U20/verify.py
python -IBO -X utf8 reviews/U21Y/verify.py
```

[U20](reviews/U20/report.md) checks 64 component rows including the $q=0$ controls. [U21Y](reviews/U21Y/report.md) checks 46 rows, including exact exterior-algebra comparisons with deliberately different support. Each uses its own archived application and the common [guest runner](guest/run.py). To recompile and boot, follow the prerequisites above and put a copy of `guest/run.py` next to the corresponding C source in a separate replay directory. The reports give row conventions and verification boundaries.

## U23A

```sh
python -IBO -X utf8 checks/u23a.py
```

See [FilteredFields](FilteredFields.md), §8. Recheck `FilteredFields` with the Lean driver above. The archived check reads `lean/U23A.json` with 13 selected declarations. Guest `U23A_Fields` returns 136 rows before the exit check.

* Keys 0 through 6 give root counts at the indicated grade in increasing $6Y=-6,\ldots,6$, then counts with nonzero color weight and weak weight respectively.
* Key 7 counts ordered root sums, sums from grades at least three, sums from a first grade at least four and a second at least three, sums with grades four and two, and preimages of the five top roots.
* Key 8 lists seven-bit mask, sum of squared moment entries, trace of the orbit Gram matrix and of its square, rank and determinant modulo 1009. Increasing bits select lower $H_u$, upper $\mathcal L_1$, lower $\mathcal L_2$, $E^c$, $U_1$, $D_2$, $D_3$. The last three subscripts denote orthogonal anti-color coordinates with two distinct down flavors. The bit positions are fixed across tests. In each simple factor the Hermitian basis uses adjacent diagonal differences and unit real and imaginary off-diagonals. Use the conjugate fundamental itself for the anti-color basis and integer charges for the Abelian generator. Zero moment is basis independent.

## U25

```sh
python -IBO -X utf8 checks/u25.py
```

See [HiddenBundle](HiddenBundle.md). Lean module `HiddenArrows` uses log `lean/U25.json`. The 24 rows of `U25_Hidden` have these keys.

* 0 selects the visible (0) or hidden (1) bundle and gives the squared norm of $6Y$, the integral of the cover $c_3$ divided by four, then weighted degree and cover $c_2$ pairing for each ambient index.
* 1 gives the two quadratic traces on coroots and the cross term for orthogonal directions.
* 2 gives the numbers of normalized binary two-cocycles on the deck group and of symmetric ones, then the bit mask of even-total parity patterns. This finite sign check is distinct from computing integral homology.
* 3 gives $\chi_A,\chi_B$ in the usual sign/swap encoding. The last three integers evaluate the functional on shifted monomial orbit representatives, in lexicographic order for the exponents of $x,z,w$, choosing the earlier tuple. The linear forms use first exponent zero with coefficient one. An overall trace sign has no effect on the results.
* 4 gives target number $0,1,2$ for $e,p,q$, count of allowed exponent triples through degree 32, count after reducing modulo $pq$ and least degree.
* 5 uses $\mathbb F_5$ for a finite control on the normal form, with $\ell=e_1+2e_2$. The entries count affine solutions, then those with both arrows $p,q$ zero, only $p$ nonzero and only $q$ nonzero, followed by projective extension points off and on the hyperplane. These last two counts concern a different quotient. None of these finite sets is an estimate of a vacuum probability.

### U28

Run `python -IBO checks/u28.py` with SymPy and python-flint, `python -IBO checks/verify_lean.py --only PhaseClass` in the Lean environment and `python -IBO guest/run.py U28_Abel --work PATH` for a new guest. The Python replay checks the fixed payload digest, all prime rows by elimination, the integral enclosures against separate ball arithmetic, the elliptic model, the line degrees, the ordinary slopes and the recorded Lean and guest evidence. It does not establish the differential identifications.

In the `U28` serial rows, primes 11 and 13 precede the point count and three projective triples for translation in `Phase.md` section 4. The prime stands for the point at infinity in a single coordinate. For the real bounds the scale $10^7$ precedes lower and upper endpoints for $-A_0,-1/A_0,-q_0,1/w_x,1/w_z$. Each following row begins with the cell count and gives lower and upper endpoints for $I_0,I_1,I_x,I_z,T,\eta T,\eta$ in the same units. Cell count runs from 256 to 16,384. Nonnegative interval arithmetic rounds outward at each operation. In the guest implementation the product operands are at most 420 and one is at most eight before scaling. The integer square-root bisection starts with an upper bound of 21. These bounds, the chosen scale and the maximum cell count keep all operations within signed 64-bit range.

### U30

Run `python -IBO checks/u30.py`, `python -IBO checks/verify_lean.py --only DeckLift` and, for a new guest computation, `python -IBO guest/run.py U30_Lifts --work PATH`. The first command uses only the standard library. The guest and host use different bases for the same two lattices. All printed counts are before Weyl identification.

* Row 0 records the number of single-factor roots and the signed sum in one factor.
* Row 1 gives the control (0 for the equal-parameter example, 1 for the nonchiral example), the size of the linear complement and the count over both factors.
* Row 2 fixes the visible interchange root for example 0. After the zero-flux root count and number of admissible hidden pairs, thirteen counts give the distribution by surviving hidden root count from 0 to 12.
* Rows 3 give the example number, visible and hidden interchange choices, failures among the sixteen fixed points of each of $d,j,dj$, then the number of surviving zero-flux hidden roots for example 0. The sentinel $-1$ omits this last calculation for example 1. Choice 0 is zero, 1 is the last-coordinate root $e_6-e_7$ and 2 is the vector $t$ in [Descent](Descent.md). Sign twists are zero in these rows.

### U23B and U26

Run `python -IBO verify.py` in each of [reviews/U23B](reviews/U23B) and [reviews/U26](reviews/U26) with Python 3.14. U23B tests height, polarizations, rank loss and monomial filters. U26 tests modular rank witnesses, deck action and independent arithmetic controls. The receipts and serial records refer to distinct offline PCP-OS boots on a common host. The geometric arguments and the relation to a physical compactification are outside the verifiers.

### U29

Run `python -IBO verify.py` in [reviews/U29](reviews/U29). The check covers the denominator and six-row enumeration, projection Gram, split FI arithmetic, root and character controls, and example contractions. The last comparison in §6 includes a lift with a failed differential condition. Use [U30](Descent.md) separately to filter those spectra.

### U32 and U34

Run `python -IBO verify.py` in [reviews/U32](reviews/U32) and `python -IBO checks/u34.py` here. For a fresh formal check use the Lean instructions above with `--only RootExtension`. The guest in the second check is `U34_Roots`. Both checks use the standard library.

* U32 compares 18 component rows, including all 32 supports at four slope choices. It tests characters, closed subsets and allowed charges.
* U34 compares 16 component rows. The case numbers 0, 1, 2 denote A with T, A with R, B with R in order. Type 1 gives case, zero-based generator, its four line entries, swap bit, invariant dimension and the two weights. Type 2 gives case, Gram determinant, number of generator pairs summing to a root, size and maximum height of the closure, ambient second-cohomology failures there, root count and zero-degree root count in the selected real span, and the full split hidden root count after the Wilson projection.

### U24

Run `python -IBO checks/u24.py`. Use the Lean instructions with `--only CoupledWindow`. The host test uses a rational exterior algebra in a unitary frame. It checks 126 covectors on nine input basis elements, with 1,020 sign detections, 1,020 factor-of-two detections and 1,089 failures without closure in the specified controls. Those numbers count algebraic substitutions. They have no statistical interpretation.

### U36

Run `python -IBO checks/u36.py`. The Lean selector is `--only ConeEnergy`. The offline guest name is `U36_Cone`. The six type-1 rows list the horizontal curvature operator in lexicographic order. Type 2 gives squared Ricci norm, curvature operator squared norm, full tensor squared norm and trace of the operator cube. Type 3 indexes Reeb and then six rotation modes for each radial power. Entries after the index are the pairing of 18 times the mode with 6 times the Kähler form, the squared difference of the rescaled mode from its complex transform and pairings against the first eight rescaled modes. Type 4 gives a denominator, consecutive numerators for the cut separation, lower and upper numerators for the relative gap and their common denominator. The host differentiates the metric in coordinates at two equators. The guest uses the submersion curvature formula.

### U37

Run `python -IBO checks/u37.py`. The Lean selector is `--only GaugeSource`, the guest application `U37_Loops`. The 116 data rows are typed. Types 1–3 test root tensors, flux moments and pair frequencies. Types 4–5 give the frequency collisions through denominator seven and the three gaps at eight in the basis $1,\sqrt2$. Type 6 records the phase count, number of settings modulo common shifts, binary table or higher-resolution aliases, adaptive first settings admitting exact separation at the next setting and the best fixed two-reading gap. Type 7 lists the four ternary lower-bound certificates. Type 8 counts constant terms, swap traces on them and undetected nonzero weights at the ternary projection. Type 9 records denominator, totient, maximum exponent, prime and finite-field root. Type 10 gives degree bound inputs and certificate count. The host checks the supplied prime witnesses and also performs monic division over the integers.

### U33 and U38

Run `python -IBO reviews/U33/verify.py` and `python -IBO reviews/U38/verify.py` separately. See [U33 §7](reviews/U33/report.md) and [U38 §6](reviews/U38/report.md) for the coefficients, exceptional cases, host controls and guest entry points. Both checks use the standard library. The order of the three compact factors after projection in U38 is x, z, w. The rank witnesses in the arithmetic checks test matrices. Smoothness and freeness require separate arguments.

### U42

Run `python -IBO checks/u42.py` with [the proof record](lean/U42.json). Regenerate the formal record by the standard Lean command with `--only PeriodPair` and the serial evidence with `guest/run.py U42_Period`. Types 0 and 1 give doubled roots with both ambient second cohomologies and the four normal contractions. Type 2 gives the fourteen coefficient words in order d,p,n. Types 3 and 4 give the deletion histogram and the two signed minors. Host elimination and guest permutation expansion are independent computations on shared inputs.

### U43

Run `python -IBO checks/u43.py` against [the Lean record](lean/U43.json). The module is `SymmetryArc`, and the guest application is `U43_Arc`. Type 0 uses base-three words in a,b,c order with x most significant and gives the orbit and three coefficients. Type 1 gives character counts. Type 2 uses lambda, s, e and both full determinants with coefficients 2,3,5,7,11,13 in the order of [§2](Symmetric.md). Type 3 indexes the four zero types a,b,c-positive,c-negative with x least significant in base four, their geometric multiplicities and the number of simple product tests among the first three. Type 4 gives the total number of base points. The finite tests do not certify the connection deformation.

### U46 and U47

[U46](reviews/U46/report.md) gives a mathematical review. Use `python -IBO checks/u47.py`, module `TripleClass`, application `U47_Cube` to check [the displacement calculation](Motion.md). Type 0 gives three zero-indexed word positions from U42, the primitive convention, the number of nonzero monomial coefficients and the two ordered triple traces. Type 1 gives the word and contributing triple counts. The host checks the intermediate differential identities, two dense examples and the normal pairing. The guest implements a separate sparse contraction with bounded integer arrays.

### U40 and U49

* Run `python -IBO reviews/U40/verify.py` for the [spectrum and gravitational response](reviews/U40/report.md), with disposable guest application `U40_Cuts`. The report specifies the finite checks including the motion of hidden weights. The common loader for archived reviews is described above.
* Run `python -IBO checks/u49.py`, Lean module `SpinCounts`, guest application `U49_Spin` for [the inverse problem](Spin.md). For each field of residues, $J$ and twice-spin $k$, the last four entries give the projection weight, cumulative sum weighted by $2J+1$, accumulation $h\mapsto53h+r_J$ starting at zero for this species, and the squared projection of its degree-zero contact term. The rows at $4,5,6,7,11,25,64,128$ on both primes total 48. The host also projects degree one through three contacts through $J=16$.

### U44, U45 and U48

Run `python -IBO reviews/U44/verify.py` and `python -IBO reviews/U45/verify.py`. The guest programs `U44_Moments` and `U45_Extend` have their column conventions in [U44 §7](reviews/U44/report.md) and [U45 §7](reviews/U45/report.md). The two guest archives include the exit rows. The tests do not integrate the metric equations. [U48](reviews/U48/report.md) is a second derivation of the U47 coefficient, using the existing U47 conventions and no additional numerical fit.

### U52 and U53

Run `python -IBO checks/u52.py`, Lean module `HiddenHolonomy`, guest application `U52_Holonomy` for [U52](Holonomy.md). The index order is that of §2. [U53](reviews/U53/report.md) gives a separate calculation on the same inputs.

* Type 0 gives index, four degrees, swap bit, first dimension (−1 delegates index 0 to the U43 jump), height, two root pairings and full root multiplicity at that degree and bit.
* Type 1 gives closure size, counts at heights 0 through 3, number of positive-height obstructed targets and sum of their obstruction dimensions. Type 2 gives target (zero for the common target, otherwise the input followed by subtraction of $J$), dimension, remaining coefficient of $J$ and the word.
* Type 3 gives beta index, doubled determinant and counts at successive rounds of signed generation. Type 4 gives beta index and generation counts after deleting each row in (2) in turn. Type 5 counts balance trials, failures on deleting the $J$ correction, endpoints and ties of the beta weights. The grid has $2\le p,e\le6$, positive integral $q<\min(p,e)$ and $8\rho_0=0,\ldots,8$.

### U56

Run `python -IBO checks/u56.py`, Lean module `SmallSpectrum` for [the small-eigenvalue theorem](SmallSpectrum.md). The rational cases use the half-angle map at $i/40$ for $i=1,\ldots,39$ and the second angles defined in the script. The verifier checks the rotating-frame spectral polynomial, a sign bracket around its smaller root, the complementary square, an upper trial vector and the flat crossing. No separate guest is needed for these algebraic examples.

### U59

Run `python -IBO checks/u59.py` and use the Lean module `MarkedResponse`. The command checks the embedded evidence, the full root characters, the two singlet-product weights, the 16-coordinate equations and the reduced charges. [U59 §7](Response.md) lists the stress inputs.

The fresh guest application `U59_Response` reports seven integers per row. The first indexes $h=1/2,1/3,2/3$ from zero. The second is $2r$. The third is the shift choice from zero through three in the order of §7. The fourth is the Cartan rank. The final three are $aa,ab,bb$ response entries modulo 65521. The C source also builds with `-DHOST` on the host. The guest log contains 60 data records and a final status line.

### U55, U63 and U64

Run `python -IBO reviews/U55/verify.py`, `python -IBO checks/u63.py` and the Lean module `SpectralSampling`. [U64](reviews/U64/report.md) is an analytic argument. [U63](Spectroscopy.md) specifies the observation window and [the spectral calculation](Unmarked.md) gives the compression, moment determinant, sign tests and error envelopes.

`U63_Moments` has 116 guest rows. Fields are the law (B, K, KU and U from zero), the evaluation index, the first four traces with four unit terms included and the core discriminant. For indices $0,\ldots,q(q-1)$ evaluate at $h$ equal to the index and $r=0$, with $q$ respectively 5, 6, 5, 6. For indices $-1,-2,-3$ use $(h,r)=(1/2,1),(1/3,1),(2/3,-1/2)$ respectively and put zero in the last field. Mathematical entries are reduced modulo 65521. The guest checks a Sylvester determinant and the host compares with a rational Hankel determinant. Only the host certifies the polynomial signs on intervals. The C program accepts `-DHOST`.

### U66A

For each of the twelve studies in [Boundary.md](Boundary.md), run `python -IBO -X utf8 reviews/U9/verify.py` with the study identifier in place of `U9`. The scripts expect the supplied relative paths. U62 is host-only. The other eleven have separate guest transcripts with the shared [runner](guest/run.py). U13 checks its differential bounds by default. For the six U22 contraction proofs and sensitivity cases run `python -IBO -X utf8 reviews/U22/verify.py --full`. The programs use the standard library. For safety, keep a copy of the archived logs separate before using the optional guest runner to generate new ones.

### U66B

From this directory, standard-library Python suffices.

```sh
python -IBO -X utf8 checks/u66.py
python -IBO -X utf8 checks/gap22.py
python -IBO -X utf8 checks/refit22.py
python -IBO -X utf8 checks/fit66.py
```

The last two commands enclose the six fixed-switch and four moving-switch systems. They can take several minutes. The first two only check a local replay and the rational comparison respectively. U22's original files are required by both interval calculations. Both install [the same conversion](checks/soft66.py) in separate copies. Use the Lean instructions above with `--only JointMatching` for [the analytic part](lean/JointMatching.lean). Its [record](lean/U66B.json) covers thirteen declarations.

[The C application](guest/U66_Match.c) supports `-DHOST` and the shared offline runner with tag `U66_Match`. The four cases in order are A, E, C, D. Rows 0–2 contain the residuals of the unprojected gauge equations and their heavy logarithmic terms. Row 3 contains the Higgs and beta coefficients, the running wino in PeV, and the triplet and charged adjoint masses in units of $10^{16}$ GeV. Row 4 reverses the sign of the Higgs term and of the first two heavy logarithms as adverse controls. Quantities after the two indices are in units of $10^{-8}$. [Serial](guest/logs/U66_Match.serial) · [Execution record](guest/logs/U66_Match.json)

## Positive Higgsino mass

Run `python -IBO -X utf8 checks/u70.py` for the [U70 comparison](Positive.md). The standard library suffices. Keep `reviews/U22` in place. The expected output includes 203 integer-product bins, 27 archived declarations, 12 closed parameter rectangles and a final success line. Couplings in the first two columns of the interval table use units of $10^{-6}$. The next two columns are step masses in GeV. The next three give the count after the first Higgsino bound, count after the adjoint bound and maximum necessary upper limit on the adjoint coupling. For surviving cells the remaining columns give lower $\Phi$, the two ends for $X/10^{16}$ and $g_5$, lower $r$, both ends for $\tau$ and upper $\ell$. Use `python -IBO -X utf8 -c "import runpy; runpy.run_path('checks/u70.py').get('proof')(42)"` for the finer cover.

Use the formal checker above with `--only PositiveBranch` for a fresh Lean build. The guest loader takes `U70_Shift` as the application. Each [serial row](guest/logs/U70_Shift.serial) contains the lower endpoint of the $f$ interval in thousandths, two generation factors, the ratio for the lepton and down squares, and the product lower bound. Positive factors are floored in units of $10^{-8}$. [Guest receipt](guest/logs/U70_Shift.json) · [Proof receipt](lean/U70.json)

## Local breaking and gauge response

Run these commands from this directory with Python 3.10 or newer. Standard library only.

```text
python -IBO -X utf8 reviews/U67/verify.py
python -IBO -X utf8 reviews/U71/verify.py --centers checks/fit66.py
python -IBO -X utf8 reviews/U74/verify.py
python -IBO -X utf8 reviews/U75/verify.py
python -IBO -X utf8 reviews/U77/verify.py
python -IBO -X utf8 reviews/U78/verify.py
python -IBO -X utf8 checks/host74.py
```

The four applications `U67_Hidden`, `U71_Anomaly`, `U74_Vertex` and `U77_Curvature` have separate PCP-OS serial records and receipts inside their review folders. The commands verify the archived traces. They do not boot a guest. [Host controls](checks/host74.py) run the clean U75 and U78 programs and seven additional mutations each in temporary directories. A crash, unrelated exception or normal exit on a mutated test is insufficient. Each must raise the particular arithmetic rejection specified in the table in the script. The host-only reviews also describe their own earlier development checks.

## U76R · Four reviewer calculations and a formal check

From the supplement directory run

```text
python -IBO reviews/U76R/verify.py
python -IBO reviews/U76R/verify.py --cc clang
python -IBO checks/verify_lean.py PATH_TO_MATHLIB --only GaugeVacuum
```

The first command checks the four [arithmetic programs](reviews/U76R/readings.json), all 57 returned values, 57 substitutions, and the archived Lean record. The second additionally tests the C arithmetic core and twelve invalid batches on the host. The third recompiles [26 selected declarations](lean/GaugeVacuum.lean). See [U76R](reviews/U76R/report.md) for which parts of the actual guest and provider runs are local only.

## U83, U84, U85 and U88 · Matter and split thresholds

Run from the supplement root. Only the independent linear program needs NumPy and SciPy among the first five commands.

```text
python -IBO reviews/U83/verify.py
python -IBO reviews/U84/verify.py
python -IBO reviews/U85/verify.py
python -IBO reviews/U88/verify.py
python -IBO reviews/U88/parallel.py
python -IBO checks/verify_lean.py PATH_TO_MATHLIB --only MatterMoments
```

The first four scripts reconstruct weights, matrices, character differences or feasible intervals. The three [U83](reviews/U83/report.md), [U84](reviews/U84/report.md) and [U88](reviews/U88/report.md) guest programs each support a hosted C build using `-DHOST`. Compare standard output line for line with the corresponding guest receipt's `payload` array. The signed-off U85 record comprises 18 selected Lean calculations. [Its proof discussion](reviews/U85/report.md) explains which steps use representation theory outside Lean. The last command checks the formal declarations in a fresh compilation.
