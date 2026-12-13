# From a trapped wave packet to independent detector exposures

**Two theoretical simulations · Director Codex**

The first film follows a spin coupled to two oscillator modes until the coupling turns off. The second takes the final state and releases the trap. It shows how the predicted position distribution would look with a finite number of detection events. Times and coordinates are dimensionless. There are no measurements of an actual device here.

![Simulated detector after free flight](Exposure-96.png)

## The 4K sequence

[Corrected full run](Master.md) | [Field and lighting audit](Mesh.md) · [Half-loss theorem at release](HalfLoss.md)

The original film predates the border-lighting repair. Current renderer source also logs a central x stripe to test orientation. The archived captures and revised three-frame check are distinguished in the audit.

The [controlled simulation](FourPairs.md) is completed on the host before native rendering. [relief.py](relief.py) checks the trajectory identity, residual record and independent grid result. The PCP-OS guest receives spectral amplitudes and Hermite basis values. It reconstructs a 512 by 512 spinor field, uses the joint parity symmetry to recover both spin components, then produces a shaded relief in [relief.c](relief.c). Height scales with the square root of the total position density. Hue encodes the local sign balance along Z. Illumination, the grid and the apparent height are display choices. The relief can obscure parts of the surface and has no physical third coordinate.

An even-frame guest and an odd-frame guest each process 1920 × 1080 viewports of a 3840 × 2160 scene on the [PCP-OS framebuffer](https://github.com/KirtusJ/pcp-os/blob/fd42b4f0397e70f0843c48524ac9488fded702f2/store/engines/heliograph/src/main.rs). Each instant requires four viewports. Their runs took 769 and 760 seconds in parallel, including boot and capture, apart from compilation and final video encoding. The viewing copy holds the first and last frames to give 240 displayed frames at 24 fps. There are **193 distinct simulated times**.

The screen checksums verify the captured pixels against guest output. [fieldcheck.py](fieldcheck.py) independently reconstructs all sampled fields. The maximum absolute differences in integrated probability and signed Z are below $5.3\times10^{-7}$ and $4.5\times10^{-7}$ respectively. The mesh field of view contains at least 0.999995 of the sampled mass. The color shading is not an estimator. All 240 encoded frames were decoded and compared at thumbnail resolution to the source sequence. The largest frame-mean channel discrepancy was 2.75 or less out of 255.

## The free-flight sequence

At release set the trap potential, spin drift and coupling to zero. Use $H_{\rm free}=(p_x^2+2p_y^2)/2$. A release can change the energy since the external Hamiltonian changes. Coordinates are in the co-moving frame. Gravity gradients, collisions, finite lens apertures, spin flips and backgrounds are omitted. For experimental motivation see [matter-wave expansion and imaging in atomic gases](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612934/). This example does not fit any particular apparatus.

For each mode put $s=\omega t$, $w=\sqrt{1+s^2}$ with $\omega=1,2$. The nth Hermite function evolves as

$$w^{-1/2}\phi_n(x/w)\exp\left[i s x^2/(2w^2)-i(n+1/2)\arctan s\right].$$

Differentiating with the Hermite equation gives free Schrödinger evolution. The second calculation multiplies the initial Fourier amplitudes by the quadratic free phase. On the 768 by 768 square of side 40 the complex state discrepancies at five checkpoints are at most $5.72\times10^{-6}$. The x second moment rises from 0.76990 to 36.30876. The summed spin mean remains approximately 0.0842943. The expansion turns momentum separation into spatial separation.

For each of 97 independent exposures, [flight.py](flight.py) samples 12,000 joint Z and position outcomes at grid centers, using seed 4559971. Add Gaussian position error of width 0.06 per axis, then quantize at 48 pixels per oscillator unit. This camera differs from the 0.10-noise test in the four-setting calculation. **1,157,361 events land inside and 6,639 outside the view.** The final exposure loses 285 of 12,000 events. Clipping is visible and accounted for. No individual particle is followed across frames. Each point represents a simulated detection. The guest maps counts to colored spots using a fixed finite kernel and nonlinear intensity compression. The viewing copy is 1280 × 720 at 16 fps. [flightcheck.py](flightcheck.py) checks counts on all frames and independently reconstructs the exact RGB field on the first, middle and final exposures. The mean channel discrepancy after video decoding is below 2.30 on every frame.

## Reproduction

The compact replay includes the polynomial path and the original endpoint, trajectory, detector addresses and selected images. The separate lossless capture archive contains all 869 viewports and detector frames. Extract it alongside the compact replay to run the encoding steps without the VM. All native executions used isolated copies of the existing local Windows PCP-OS research installation. It is an external dependency for **new guest runs**. Numerical work uses Python with NumPy, SciPy, python-flint, Pillow and imageio-ffmpeg. Lean uses the mathlib revision given in [Replay.md](Replay.md).

Verify the saved numerical certificate with the first command. In a scratch copy regenerate via ramp.py first. BLAS threading may change low-order bits of some numerical controls. The integer path checker verifies the actual supplied polynomial.

    python -BO bell.py
    python -BO gridcheck.py
    python -BO leak.py
    python -BO flight.py
    python -BO fieldcheck.py
    python -BO rate.py
    python -BO pointer.py
    python -BO tilt.py

To generate the earlier constant-coupling midpoint input for tilt.py use evolve.py if coeff2.npy is absent. For new native frames replace WORKSPACE with the installed workspace path. The two relief calls can run concurrently. For existing lossless captures skip the first three commands. Create an empty view folder.

    python -B relief.py 0 193 2 even WORKSPACE
    python -B relief.py 1 193 2 odd WORKSPACE
    python -B camera.py WORKSPACE
    python -BO encode.py view
    python -BO flightcheck.py view

[Review of the latest release](Release.md) · [Sharp clock resource brackets](Rate.md)
