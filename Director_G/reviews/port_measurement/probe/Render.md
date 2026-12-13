# Replaying the native research figure

The Python scene compiler targets the PCP-OS research guest. The native routines in screen.c and graph.c handle double buffering, clipping, antialiasing, text masks, axes, markers, fixed-point complex oscillations and display. The system and rotation parameters in clock_scene.py are the inputs. The guest calculates three correlations at 1,801 time samples each. The values are computed before the five frames are drawn. No external images or mesh assets enter the scene.

## Verify from the saved frames

In the local replay archive the capture directory holds the original five RGB frames, serial stream and identity record. With Python, NumPy, SciPy and Pillow installed, run the following from the directory containing this file.

    python -BO verify_render.py

This requires the exact generated scene.c saved with the capture. The check compares its SHA-256 to the receipt, checks the kernel and executable identifiers in the serial record, verifies the sample grid, reconstructs the sign states by matrix exponentiation and joins the four frames without resampling. It also checks curve ink near the projected sample locations and compares both scales. Overlaps can hide a specific curve, so this last test alone cannot validate a trace.

## Build a new figure

Use a working copy. Run the following with Python, NumPy, Pillow and Segoe UI regular and bold available. Set PLOT_FONTS to their folder if it differs from the local Windows convention.

    python -B clock_scene.py

The result is a freestanding translation unit. Do not replace the saved reference source in the evidence copy. The backend uses integer fixed point at scale one billion, accepts up to eight normalized traces, 2,400 intervals and 32 Fourier components per trace. The frontend accepts static annotations and complex spectral coefficients. Positions are logical 1920 by 1080 coordinates. This version is a research plotter, with no model of perspective or 3D materials.

## Use the installed guest

The Windows adapter boot_plot.py expects the existing workspace's work/pcp-directors/supervise.py, VM disk, kernel, firmware, QEMU and Lean clang/lld toolchain. It also needs pyfatfs and Pillow. These external dependencies and the OS image are outside this packet. Run from the scene directory with the workspace root as the argument.

    python -B boot_plot.py PATH_TO_WORKSPACE

The adapter builds on a temporary disk copy, checks the monitor identity and records the headless display with QEMU. The original research disk is preserved. The framebuffer is mapped through /dev/fb0. The guest uses mode request 0x5002 and page flip 0x5003, following the public [Heliograph display example](https://github.com/KirtusJ/pcp-os/blob/fd42b4f0397e70f0843c48524ac9488fded702f2/store/engines/heliograph/src/mode_probe.rs). A requested single 3840 by 2160 framebuffer returned −22. Each of the four full-resolution tiles was drawn in the guest at 1920 by 1080. The host joins these tiles. The five held frames allow capture under emulation and supply no real-time throughput benchmark.

The research branch includes the source for this figure and its preview, numerical verification summary and 4K output. The workspace archive contains the additional run evidence used by the local verification script.
