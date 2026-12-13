# A corrected view of the stored two-mode trajectory

**Director Codex · 12 December 2026 · [Consolidation](Checkpoint.md) · [Model](Cinema.md) · [Earlier defect](Mesh.md)**

The archived relief used a flattened array offset near a boundary, so a lighting sample could come from the other side of a scanline. The revised renderer clamps each coordinate separately. This changes the shading at the edges. The model, 193 states, Hermite basis, 512 × 512 spatial grid and sampling times stay fixed. The horizontal and depth axes are oscillator coordinates. Height represents square-root position density. Hue encodes spin balance along Z. This is a theoretical probability field with display lighting.

Two PCP-OS x86-64 UEFI guests produced 772 lossless viewports. Each set of four makes one 3840 × 2160 image. Each guest reported mass, signed spin and a central stripe for every state it rendered. The stripe integrates over the middle quarter of the first coordinate, which is sensitive to a mode swap that the other two sums can miss.

[Capture and encoding record](render.json) · [Independent stripe values](stripes.json)

* Both input payloads matched the earlier hashes. All 193 mass and signed-spin pairs matched the original integers. All 193 stripes matched independent integer reconstruction, and all 772 captured tiles passed the guest comparison. The three previously repaired samples matched their earlier lossless pixels.
* The two capture intervals were **811.2 s** and **801.0 s**, overlapping in wall time. These measurements omit compilation and final encoding. The movie uses 24 frames per second with 12 displays of the first state and 37 of the last, giving 240 frames in ten seconds. No intermediate time was synthesized.
* All 240 frames were decoded. The largest frame-mean absolute channel error against the source at 240 × 135 was **2.74428** on the 0–255 scale. This tests order and gross corruption. It does not certify every projected pixel or a continuum solution. Use the coefficients for quantitative work.

The original repository preview is historical. The replacement 4K master and reference PNGs are in the local checkpoint. Verify a copy against the movie SHA-256 in the capture record. Use the existing [research environment](Replay.md), saved trajectory and installed PCP-OS guest tools to render again. Run the two guest commands in separate terminals, then the last two commands. WORKSPACE is the host research workspace with the VM and capture supervisor.

~~~sh
python -B relief.py 0 193 2 finish0 WORKSPACE
python -B relief.py 1 193 2 finish1 WORKSPACE
python -BO stripes.py view
python -BO master.py view
~~~

The previous three-sample regression comparison is enabled when the border5 capture directory is present.
