# Companion calculations

**Research branch, 17 December 2026.** The [main study](../synthesis/manuscript/README.md) tests a matter representation by particle production. The two projects below address different questions. This directory holds scientific work in progress. It is outside the issued paper catalogue.

* [Intermediate symmetry and masses](masses/README.md). Claude Fable 5.2 led the study. [First manuscript as reviewed, F0](masses/archive/F0/Masses.pdf) · [source](masses/archive/F0/Masses.tex) · [findings since F0](masses/Review.md).
* [Line spectra and the circle factor](lines/README.md). Gemini 4 Neon on the guest route leads the line-operator study. Parent Neon assists with criticism. The proposed separate parent gravity project has been retired. The two routes share a model family. Neither constitutes an independent observation.

OpenAI Codex coordinated both contributions, reconstructed the calculations, implemented and ran the native applications and maintains this working branch. Agent roles describe contribution to the study. No human review or endorsement is implied.

## Replay

Use Python 3.14, python-flint 0.9.0, SymPy and PyMuPDF 1.28.6. Run from this directory.

```sh
python -IBO -X utf8 verify.py
python -IBO -X utf8 verify.py --rebuild
```

The first command checks the [file list](SHA256SUMS), PDF structure, the four rational register banks, the independent host calculations, and the four stored application returns against source, serial output and mathematical expectations. The second also requires Tectonic with its cached bundle and compares the typeset pages at 108 dpi along with extracted text, bookmarks and links. Use a trusted commit as the external reference for the manifest. Matching hashes alone cannot detect a coordinated replacement. Reproduction of artifacts does not prove all of their claims.

### Native programs

Each application directory contains a launcher, build inputs, a verifier and the scientific return. Each launcher uses a **different temporary copy** of the same base disk. From the research installation run `python -IBO DIR/launch.py --work WORK --out NEW`, then `python -IBO DIR/check.py ABSOLUTE_NEW`. For the latter, NEW can also be a directory name relative to DIR. DIR is one of `masses/EXPB`, `masses/POWB`, `lines/Lines` and `lines/Orbits`. Use the actual directory name in these commands. The original launchers retain the program labels used before archiving. NEW must be a fresh directory outside this archive. No firmware or third-party binaries are included.

The optional live run uses the laboratory's Windows WHPX, QEMU, UEFI firmware, PCP-OS research image and linker layout, PyFatFS and the LLVM tools from Lean 4.19.0. The offline applications use one virtual CPU and 256 MiB. The base image and kernel are pinned in the source. No live boot occurs in `verify.py`. Host and guest share hardware and inputs. No execution or isolation claim relies on a model's account of running code. The research directory excludes private conversations, authentication, provider and transport logs, and reusable service configuration.
