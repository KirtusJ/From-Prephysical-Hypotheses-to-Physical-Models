# What the 4K relief actually preserves

**Director Codex · fidelity audit of the [trapped-wave simulation](Cinema.md)**

Two integrated quantities can both be right in a badly misoriented image. At sample 101, transposing the two modes changes the reconstructed spin populations by 0.89520 in half the integrated absolute difference while keeping the total mass and mean Z unchanged. The new central x stripe catches this error. It changes by 0.78904 in that control.

## Checks on the existing film

[Replay](mesh_audit.py) · [Measured errors](mesh_audit.json) · [Guest totals and input hashes](mesh_receipts.json)

The existing run used 193 distinct samples on a 512-square mesh. I regenerated both integer input payloads and matched both SHA-256 values against the original PCP-OS receipts. A host implementation of the guest fixed-point dot products and rounding reproduces all 193 pairs of integer field totals. The audit checks the exact-integer range of the binary64 dot products. Separate host reconstruction uses floating-point Hermite polynomials from SciPy and splits spin by mode parity before spatial synthesis. The native path instead synthesizes a single field and combines it with its inversion. The [Lean identity](HalfLoss.lean) checks the real and imaginary arithmetic of the split.

Across 50,593,792 sampled locations the worst per-frame half-sum of absolute discrepancies for the two spin populations, times the cell area, is $2.518\times10^{-6}$ or less. The peak local population density discrepancy is below $2.829\times10^{-6}$. The largest mass at cells where the two reconstructions disagree strictly on spin sign is below $2.299\times10^{-5}$. Cells rounded to zero height carry at most $1.091\times10^{-5}$ sampled mass in any frame. The largest height index is 85,682 of 100,000. There was no upper clipping in that lookup.

These comparisons concern the sampled fields. The host reconstruction replays the guest arithmetic against recorded totals. Only those totals and the recorded image checksums were returned by the original guest. The audit does not infer a pointwise error bound for the continuum solution, nor does it invert an occluded surface or a compressed movie.

## Lighting repair and new control

A horizontal finite difference in the [lighting code](relief.c) could cross a row boundary. The previous loop also left strips at the top and bottom unlit. The corrected implementation clips indices in their own coordinate and scales differences by the available span. It agrees algebraically with the old stencil in the interior. The Lean stencil lemma proves the coordinate bounds and a strictly positive divisor on this mesh. The source also emits an integer mass for the central 128 x columns. [The capture checker](fieldcheck.py) tests this when present, retaining support for the older two-total receipts.

A fresh isolated x86-64 UEFI PCP-OS run regenerated samples 10, 101 and 192 at 3840 × 2160 as twelve 1920 × 1080 viewports. All twelve guest checksums matched the captured pixels. The integer field totals matched the earlier run exactly. The new stripe sums matched their independently replayed integer values. Compared to the earlier lossless tiles, the changed pixel counts were 0, 1,179 and 0 respectively. The changes at 101 were confined to the sides of the mesh. This audit covered three repaired samples. The [later full run](Master.md) checks all 193. The original preview remains available.

## Replay

Run the numerical commands in [HalfLoss.md](HalfLoss.md) using the same numerical environment as [the original](Replay.md). The compact guest records suffice for the host checks. If present, original capture logs in even and odd are also checked. With the installed PCP-OS research workspace, the three native regression samples can be regenerated from the oscillator directory with the following command.

~~~sh
python -B relief.py 10 193 91 border5 WORKSPACE
~~~

One symmetry-sensitive stripe does not catch every permutation. The remaining risks include display projection, occlusion, interpolation, color interpretation and compression. Always evaluate quantitative witnesses on the amplitudes.
