# Exact parity-symmetric register width at eleven steps

For the B5 Hadamard walk launched from the positive rail at the origin, a parity-symmetric plaquette register needs **exactly eight bits** to give the classical terminal vertex counts at tick 11 for every static real site potential. The same construction gives a parity-symmetric upper bound of T−3 at every T ≥ 5. Together with the established unrestricted lower bounds, this gives the exact symmetric widths 4, 5, 6 and 7 at ticks 7, 8, 9 and 10. The subsequent unrestricted proof gives the same eleven-step minimum when all fluxes may vary independently. [Unrestricted certificate](spatial_layers/unrestricted.md) [B5 setup and construction](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/02c0829298a9a4379e28081641fe96deb82ac878/Director_Z/papers/write_only_records/manuscript.tex) · [Width results and assumptions](README.md)

## A register at every later horizon

A second construction can place the sole varying layer at **any chosen odd layer** from 3 through $T-2$. At eleven ticks this gives separate eight-bit witnesses varying only at 3, 5, 7 or 9. Every individual-uniform-layer class therefore admits an eight-bit map. [Construction, all-time proof and direct checks](movable_layer.md)

Begin at five ticks with successive flux rows `[1]`, `[2,2]`, `[1,0,1]`, listing centers from left to right. The integers are bit fields and addition is XOR. Exhausting the 256 reflection-symmetric two-bit tables gives exactly six solutions. In a table of the form `[a], [b,b], [c,d,c]`, they have distinct, nonzero a and b, with c=a and d=0. The six solutions differ only by a relabeling of the two-bit output basis.

For each additional tick, retain all old plaquette rows and write a fresh one-hot bit uniformly on the newly exposed row. For instance, the fourth row is `[4,4,4,4]` and the fifth is `[8,8,8,8,8]`. This is the B5 rail-tail construction in a reflection-symmetric plaquette gauge. The only spatially varying row of these witnesses is row 3.

To see the induction directly, realize a flux row at time s by setting the leftmost arrival write to zero and successively XORing the row entries to obtain the other arrival writes. In the extension from T to T+1, the new bit at time T−1 alternates across successive accessible sites. At a fixed terminal vertex at T+1, the site at T is fixed. Its two possible incoming rails have predecessor sites separated by two, hence carry opposite values of the fresh bit. Summing over the new register therefore adds the probabilities of the two old terminal rails incoherently. Within either rail the new bit is constant. The last balanced coin splits each old vertex probability equally, and the potential at the fixed departure site contributes a common phase. This proves the extended vertex law and preserves plaquette reflection. Equality of fluxes at reflected centers does not require equality of the corresponding cumulative arrival writes.

The checker propagates the physical writes and integer visit frequencies, squares only amplitudes with the same terminal tag and rail, and subtracts the binomial coefficient at each vertex. It separately tests all geometric cancellation rows through T=11. Removing the last fresh bit from the eleven-step witness spoils its terminal law. [Executable checks](check_parity.py)

## Why seven bits fail at eleven ticks

Index the 45 original plaquettes by increasing time s, then increasing signed center y. Index the 25 reflection classes by increasing s, then increasing |y|. Bit 0 is the first index. Fold a collision mask by sending each original unit bit to the unit bit of its class and extending linearly over the binary field. For a symmetric register this preserves the deposited XOR value. Combine signed coefficients whenever distinct masks acquire the same image.

The 16,690 vertex equations at tick 11 imply the 5,144 position equations at tick 10. The replay checks the implication coefficient by coefficient by adding the two child equations, yielding twice the unnormalized parent equation. The 26,450 active original masks have 8,922 distinct folded images, all nonzero. The folded system has 21,806 nonempty rows including the transferred rows, counted before deduplication. Thus direct parity folding sends zero masks to zero even if one uses every active column in place of the reported 11,626 exclusions.

There is a geometric explanation for the absence of direct collisions. Two different signed paths to a common terminal vertex first diverge at some tick s ≤ T−2. Their arrival positions at s differ by two, so exactly one plaquette at that tick lies between them. Its image survives any within-layer identification with one unit bit per class. Later times have independent coordinates in the folded mask space. The restriction to seven *output* bits enters only after this fold.

The sign and conditional-row deductions exclude 6,935 folded masks. For the conditional deduction, suppose h maps to zero. Then k and k XOR h share the same kernel indicator. The coset of zero is occupied. A coset meeting a known exclusion is empty. Bounding the integer contribution of each other coset by its better and worse Boolean values gives an interval containing every possible signed row sum. An interval that misses zero refutes the hypothesis. Repeating these deductions and sign peeling gives the sequence 4,609, 5,680, 6,364, 6,760, 6,883, 6,919, 6,923, 6,934, 6,935.

Now take the eight folded masks

```text
2, 8, 21, 128, 581, 8192, 65536, 2097152
```

Their span contains 255 nonzero masks. The preceding deductions exclude 246. For each of the remaining nine, the stored proof assumes the mask is in the kernel and selects an imbalanced row. Any completion must include a compatible coset contributing with the opposite sign. Each internal node enumerates every such coset. At each leaf their total available magnitude is smaller than the required compensation. The independent reader checks that every branch is covered and every leaf contradicts its signed equation. These nine trees have 22 nodes altogether. All 255 nonzero vectors must therefore map to nonzero values. The register is injective on an eight-dimensional space, proving the lower bound. Folding tied fluxes is essential here. [Nine exclusion trees and upper witness](parity_witnesses.json) · [Tree verification](verify_kernels.py)

## Replay

Use ordinary Python with assertions enabled. No solver or third-party packages are needed. From this directory, run

```sh
python -IB check_parity.py
```

The run checks 42, 132, 358, 976, 2,518, 6,632 and 16,690 vertex rows at horizons five through eleven, respectively. Gemini Neon reported parity-symmetric search successes through ten and a timed-out seven-bit trial at eleven. The explicit all-horizon construction and eleven-step eight-dimensional obstruction here replace solver status with independently checkable witnesses.
