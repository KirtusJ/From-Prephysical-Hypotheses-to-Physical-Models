# Four unrestricted spatial layers at eleven ticks

Every seven-bit write-only XOR register passing the eleven-tick B5 vertex law must vary spatially on **at least five** of the eight multi-plaquette temporal layers. Each of the 70 choices of four unrestricted layers has an explicit eight-dimensional subspace whose 255 nonzero directions must survive the register map. Injectivity on that subspace requires eight output bits. Smaller sets of varying layers are covered because each is contained in a choice of four. The unrestricted eleven-tick width remains a separate question. [B5 model](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/Director_Z/papers/write_only_records/manuscript.tex) · [Unrestricted subspace census](../README.md)

## The fold and the certificates

On each uniform layer all plaquettes receive one vector in the register. On each of the four unrestricted layers, each plaquette receives its own vector. In layer order, scanning heights from left to right, assign a fresh input coordinate to each distinct class on its first occurrence. A mask folds by XORing the input coordinates of its plaquettes. The folded domain has dimension nine plus the sum of (s − 1) over the unrestricted layers s, ranging from 19 to 35. The nine-bit spatially uniform control still distinguishes the paths within every final vertex. The restrictions become consequential at seven bits.

The verifier generates the 16,690 eleven-tick vertex equations from 183,732 history pairs. It independently checks that summing the two child vertex equations at each frequency and dividing by two gives the corresponding ten-tick position equation. All 5,144 of these necessary earlier equations are also folded. Coefficients with the same folded mask are added before testing any sign. Identical equations may be used once. [Physical row generator](check.py) · [Last-step identity](../marginal_rows.py)

Let z(m) be one when the register sends mask m to zero and zero otherwise. Each row requires the coefficient-weighted sum of these indicators to vanish, and z(0) equals one. When the surviving coefficients of a row have one sign, every mask in that row is excluded from the kernel. A second deduction supposes that h lies in the kernel. The masks m and m XOR h then have the same indicator. In every row containing h, combine those pairs, give the zero coset its fixed coefficient, and discard each coset containing an already excluded mask. Allow every remaining coset either indicator value independently. The least possible sum adds all negative coefficients to the fixed contribution, and the greatest adds all positive coefficients. If this closed integer interval misses zero, h is excluded. Alternating these deductions until they stop gives between 4,988 and 11,876 folded exclusions across the 70 systems.

The [basis table](four_layer_bases.json) supplies eight integer masks for each case and its exclusion count. The verifier checks each count, verifies the eight generators are independent, and individually checks all 255 nonzero XORs against the derived exclusions. For example, the unrestricted layers (6, 7, 8, 9) give a 35-dimensional domain. The unit vectors with integer masks 2, 4, 8, 16, 128, 8192, 2097152 and 536870912 generate a forbidden eight-flat among 8,567 derived exclusions. Sixty-six archived bases consist of eight coordinate units. The other four contain a noncoordinate eighth generator. These are obstructions for the specified layer identifications.

## Replay

From this directory, run the [standard-library checker](check_four.py) with Python 3.10 or later.

~~~sh
python -IB check_four.py --workers 3
python -IB check_four.py --case 6 7 8 9
~~~

Omitting `--workers` runs sequentially. The checker also compares its conditional interval with direct enumeration for eight small Boolean systems. The proof uses no search-solver verdict, external mask inventory or symmetry-breaking constraint. It independently establishes the four-layer conclusion in the incoming review. Its result supplies no measurement of the reported CP-SAT timings.
