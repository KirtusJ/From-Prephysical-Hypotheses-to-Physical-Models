# Spatial variation required of an eleven-tick register

A seven-bit XOR register giving the binomial **vertex** law at eleven ticks must have spatially varying plaquette flux on at least **three** time layers. With uniform flux on all nine layers the exact minimum is **nine bits**. The unrestricted eleven-tick minimum remains between seven and eight. The restriction proved here concerns the sharp right-rail start, the B5 Hadamard walk, equality for every static potential, and its write-only XOR register. [B5 width definitions and one-more-tick theorem](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4da6a653ff6b4209251db05859868c2aff81342f/Director_Z/findings/Z6-01_register_width_staircase/README.md) · [Ten-tick position certificate](../../position_certificate.md)

Layer s contains s plaquettes, for s from 1 through 9. A spatially uniform layer may have any output vector shared by its plaquettes. The vectors may differ from one time layer to another. On an exceptional layer each individual plaquette has its own unrestricted output vector. These restrictions on diamond flux are invariant under changes of physical-write gauge. Layer 1 is automatically uniform.

## From paths to signed rows

Two histories with the same final position and rail interfere only if their output tags agree. Each merged unordered pair contributes its product of Hadamard signs at the Fourier frequency given by the difference of its two departure-site visit vectors, grouped with its negative. This includes frequency zero, where the classical diagonal path contribution has already been subtracted. The binomial vertex law requires every signed row sum to vanish. The two path enumerators agree on all 16,690 nonzero integer rows from 183,732 unordered pairs.

At a uniform layer, only the parity of the number of enclosed plaquettes affects the tag difference. Keep one parity coordinate for each such layer and one coordinate per plaquette on the exceptional layers. Every register in the stated class defines a linear map on this signature space. Within each row, combine all coefficients bearing an identical signature. A row whose remaining coefficients have one strict sign forces every indicated signature to have nonzero image. Remove the newly excluded mergers from all rows and continue until no further row applies.

## Zero or one exceptional layer

| Exceptional layer | Sign-peeling exclusions | Nonzero uniform-layer signatures tested |
|---|---:|---:|
| None | 511 | 511 |
| 1 | 511 | 255 |
| 2 | 894 | 255 |
| 3 | 1,266 | 255 |
| 4 | 1,795 | 255 |
| 5 | 2,173 | 255 |
| 6 | 2,398 | 255 |
| 7 | 2,395 | 255 |
| 8 | 2,143 | 255 |
| 9 | 1,659 | 255 |

Every signature in the last column has exceptional-layer coordinates zero, and every one is excluded from the kernel. The output map must be injective on the entire uniform-layer subspace. This gives a lower bound of eight bits with one unrestricted layer and nine with none.

The nine-bit upper witness assigns the nine layers distinct standard basis vectors. In the arrival-write gauge used by the checker, bit s is the parity of the number of right moves through step s. The consecutive parities determine the first nine moves. The final rail fixes move eleven, and the final position fixes move ten. Each history therefore has a distinct tag at its final vertex.

## Two exceptional layers

For each of the 36 pairs of exceptional layers, peeling excludes all 127 nonzero signatures supported on the seven uniform layers. In 31 cases it also excludes a whole 128-element translate of that seven-dimensional space. The translated space and the nonzero elements of the original space then exhaust the nonzero elements of an eight-dimensional subspace. Seven output bits cannot separate them all from zero.

For the remaining five pairs, assume seven output bits are available. The seven uniform-layer basis images are then independent, so use them as the output basis, in increasing order of their layer numbers. For an exceptional-layer signature u let D(u) contain the possible output values on u after the exclusions. A value a remains possible exactly when the signature with uniform coordinate a and exceptional coordinate u has not been excluded by this test. Thus these sets can be larger than the sets achievable by a passing register.

The following triples fail the necessary linear condition that D(u) XOR D(v) intersects D(u XOR v). Here XOR of two sets means the set of all pairwise XORs. Bits of an exceptional-layer signature are numbered from zero, in increasing time and then increasing site.

| Exceptional layers | u | v | u XOR v | Sizes of the three allowed sets | Intersection size |
|---|---:|---:|---:|---|---:|
| 3, 7 | 1 | 32 | 33 | 32, 4, 32 | 0 |
| 3, 9 | 1 | 64 | 65 | 32, 1, 32 | 0 |
| 5, 7 | 2 | 128 | 130 | 8, 4, 8 | 0 |
| 5, 9 | 2 | 256 | 258 | 8, 2, 8 | 0 |
| 7, 9 | 4 | 1,024 | 1,028 | 2, 1, 2 | 0 |

This exhausts the two-layer choices. All unrestricted seven-bit constructions, if any exist, must vary in space at three or more layers.

## Replay and controls

Run either command from this directory using Python 3.10 or later. The complete proof uses only the standard library.

~~~sh
python -IB check.py
python -IB check.py --verbose
~~~

One path enumerator calculates the enclosed diamond sides and packs site visits along each word. The other recursively applies physical arrival writes and computes full signed visit-difference vectors before packing each Fourier key. Both use radix 23, which separates all possible eleven-step visit differences. The checker compares their integer rows coefficient by coefficient. Verbose output identifies a saturated coset or the exact failed triple for every pair of layers. Replaying the triples requires at most 128 pairwise input XORs for any of the five cases.

The checker verifies the positive nine-bit construction in every final vertex and finds 16 nonzero residual Fourier coefficients when its first bit is removed. As a separate control of the five triple tests, it restores one excluded image in the third domain and checks that this local triple then has a consistent assignment. That local relaxation is independent of whether the full walk would pass. [Portable checker](check.py) · [Recorded verification](replay.txt)

A separate [three-exceptional-layer certificate](three.md) strengthens the necessary variation to at least four layers.
