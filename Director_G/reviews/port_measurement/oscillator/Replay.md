# Replay and limits

## Calculation first

In a working copy with NumPy, SciPy and Pillow, run the following in order. Python 3.14, NumPy 2.5.5, SciPy 1.18.1 and Pillow 13 were used. A single BLAS thread is sufficient. The numerical test also works without PCP-OS.

    python -BO evolve.py
    python -BO settings.py

The first command calculates and saves the full states before the scene compiler can ingest them. The second recomputes the measurement statistics directly. For the Lean checks use Lean 4.19.0 with mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b and run lake env lean with the absolute path to Clock.lean in that project. The proof assumes the local Bloch bound and normalized weights. It covers finite convexity, spinor identities and the immediate X-dephasing control. It does not formalize numerical evolution, the laboratory assumptions or the physical validity of a detector.

## Replay from saved states and frames

The local evidence archive additionally includes the original coefficients, captures, numerical serial extracts, machine identities, Lean output and encoding report. Use a fresh extraction for these commands. The host need not reproduce the solver's precise coefficient bytes. Validate SHA256SUMS.txt before changing files.

    mkdir view
    python -BO verify.py
    python -BO paircheck.py view
    python -BO join.py 2 80 view
    python -BO movies.py view

The last step uses imageio-ffmpeg 0.8.2. The receipt records the original captures. Re-encoding can change the compressed bytes. All three 1280 × 720 streams have 161 frames at 16 fps. The animation time is a viewing choice. The original captures were checked against guest checksums, then against double-precision fields. Only lossless captures are used in field tests. The compressed videos were independently decoded and compared to the captures.

## Rendering path

The solver runs on the host. The Python scene compiler checks the coefficient digest and supplies quantized spectral data and Hermite basis values. The freestanding C backend inside PCP-OS reconstructs complex wavefields using integer contractions, performs the spin decomposition, shades and displays each frame. It shares the [Heliograph framebuffer interface](https://github.com/KirtusJ/pcp-os/blob/fd42b4f0397e70f0843c48524ac9488fded702f2/store/engines/heliograph/src/main.rs). No texture sequence is supplied. This is a specialized quantum field viewer for this two-mode calculation. Reuse for other Hamiltonians requires validating the basis, symmetry, ranges and numerical tests again.

For position spinor $(u,v)$ let $f=u+v$. By joint parity $g=f(-x,-y)=u-v$. The X channels have densities $|f|^2/2, |g|^2/2$ and the Z channels $|f\pm g|^2/4$. In the complementary view the guest additionally applies $(-i)^{n_x}$ to obtain the momentum representation. The probability displays are sampled at cell centers. The control and coupled movies use a square of side 11.2 in oscillator coordinates. Each panel has 256 by 256 samples. The two-settings left panel spans 19.2 momentum units horizontally. The reconstructed position panels retain at least 0.999994 sampled mass. Peak brightness in the coupled trajectory reaches 1.0101 before capping. The integer guest's four integrated statistics differ from the double-precision reconstructions by less than 0.00000187. The maximum field color error is under 2.28 on a 255-level scale. These are numerical and rendering checks, separate from physical validation.

The 3840 × 2160 detail shot uses 1536 by 1536 distinct samples per panel, with each field independently evaluated from the coefficients and drawn at full resolution. The guest presents nine 1280 × 720 tiles. The host joins them without interpolation. Only one 4K instant has been tested. These timings include guest launch, frame synthesis and capture and exclude compilation, simulation and video encoding. The control, coupled and two-setting runs took about 46, 42 and 47 seconds respectively on this machine. The tiled capture took about 17 seconds.

## Optional native rebuild

The Windows adapter requires the existing local PCP-OS Enterprise research installation, its measured boot disk, isolated QEMU runner, supervisor module, toolchain and Segoe UI fonts. That installation is external to the archive. Use a working copy and substitute its workspace path for WORKSPACE. Each scene is compiled before booting a disposable guest for capture. The adapter uses a separate temporary disk and has no need for the main desktop. To only generate the native sources omit the capture commands and the last argument to detail.py or complement.py.

    python -B compile_scene.py 0 0 161 1
    python -B capture.py WORKSPACE control gap0
    python -B compile_scene.py 2 0 161 1
    python -B capture.py WORKSPACE active gap2
    python -B detail.py 2 80 WORKSPACE
    python -B complement.py WORKSPACE

The saved evidence is specific to the simulated trajectory. Ordinary plots need no guest rendering. For the clock checks install python-flint 0.9.0 and run ring.py. The original third-party PDFs and scripts are separate inputs. The packet comparison takes the two results directories described in Packet.md.
