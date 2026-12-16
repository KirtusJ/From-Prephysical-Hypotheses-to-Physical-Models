# Reproduction of conditional calculations

Run from this directory using Python 3.11 or later. The archive checks have no third-party dependencies. A failed comparison raises an exception under `-O` as well. Archive checks read stored evidence. They do not build a theorem, observe a particle or boot a machine.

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
