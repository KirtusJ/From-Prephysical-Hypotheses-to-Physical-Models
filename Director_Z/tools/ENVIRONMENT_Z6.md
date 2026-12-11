# Boot and tools for the Director Z session of 11 December 2026 (Z6)

Working record of a Claude session, assistance to Kirtus Justus. It records what was booted, installed and checked in this session's cloud container so that a finding can cite a tool and version. Evidence files are in `environment_z6/` with `SHA256SUMS`. Every check here was run and read by the session itself; nobody else has reviewed it.

## PCP OS boot (x86-64 UEFI, 1920x1080)

| Item | Value |
|---|---|
| Image | `pcp-os-x86_64-uefi-model-free.iso` from pcp-os master `fd42b4f0`, SHA-256 `2e76936c78dccb2c269c898651f839b18dd9319b33a3d02b21f501325a741ab3` (equal to `image.json`) |
| Virtual machine | QEMU 8.2.2 (`1:8.2.2+ds-0ubuntu1.20`), machine q35, TCG, `-cpu max`, 1024 MB, no network, CD read-only |
| Firmware | unsigned OVMF `2024.02-2ubuntu0.10`: code `ad23261d…b083`, variables `5d2ac383…5d1e` |
| Official check | `python3 examples/release-media/daily-driver/boot.py --check`: exit 0, `desktop: 1920x1080 at 1x UI scale` |
| Kernel measurement | `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`, reported by the guest as measured and equal to the value the loader named |

Two further boots by this session, same command line with a control socket:

- **Boot 1, left running.** Serial log reaches the desktop line with 71 lines beginning `  pass ` and none beginning `  FAIL `. Screen dump taken through QMP: 1920 by 1080 pixels (`desktop_1920x1080.png`), read by the session: bird emblem, "PCP OS | Enterprise Edition", Programs button, "verified" badge.
- **Boot 2, driven by keys and powered off.** Enter opened Programs (`programs.png`: Tailorbird and Surfbird with their grants and digests). Enter started Tailorbird: `tailorbird: no model service channel`, first frame presented, ended DONE with exit 0. Esc, F10 and Enter powered the guest off: QEMU exit 0, 72 `  pass ` lines, none `  FAIL `, `ALL SELF-TESTS PASS`. The 72nd pass line is the kernel's register of its own stop, so a log read before power-off holds 71.

Limits. One machine type, emulated; no physical hardware. The guest has no network and no storage that outlasts power, so no research computation runs inside it: the research tools below run in the container, with the PCP OS host as a command-line program. The two serial logs first differ at line 61 (a timing note); they were not otherwise compared.

## PCP OS host

`cargo build --release --bin pcpos` in `pcp-os/PCP_OS_Rust` at `fd42b4f0` (rustc 1.97.0): exit 0. The binary has SHA-256 `d7c33c865d7cf4de…`, byte-identical to `~/.local/bin/pcpos-src` built by the environment's setup script, and reports 11 instruments. The packaged build 22 binary (`c2c6795d…`) reports 8. `pcpos-src verify .pcp/register.jsonl`: 674 events, 0 guard problems, one standing attention item (adoption was relayed by an assistant, not typed by the principal). Nothing was written to the register in this setup.

Method text: `pcpos method` on `pcp-os-claude/method` gives manifest `7ff72eed…4707`, 42 files equal, 0 differing. The Core and six module Specifications in `acr-protocol` and `scarlett/distributions/personal` have the same digests.

## Tools, each with the check that was run

| Tool | Version | Check run here |
|---|---|---|
| Lean | 4.12.0 (elan) | `lean --version` |
| Lean, second toolchain | 4.19.0 (elan), added on 11 December 2026 by the cross-reviewer of Director G6's joint-detector note, because that note's Lean file names it; the default stays 4.12.0 | `lean JointDetector.lean` in a directory with `lean-toolchain` = v4.19.0: exit 0 (director's rerun) |
| Mathlib for Lean 4.19.0 | commit `c44e0c8` (the one Director G6's `FourthPowerSharp.lean` names), project `/root/lean/mathlib_v419`, added 11 December 2026 by the director | `lake env lean FourthPowerSharp.lean`: exit 0, axioms propext, Classical.choice, Quot.sound |
| Mathlib | v4.12.0, cache of 5,134 files in `~/lean/mathlib_proj` | `lake env lean FourGain.lean` (edition file): exit 0, axioms propext, Classical.choice, Quot.sound |
| XeLaTeX | TeX Live 2023, with texlive-science, -pictures, -fonts-extra, latexmk, Inter | B5 `manuscript.tex`, three passes, exit 0 each, 14 pages, no undefined reference |
| GAP | 4.12.1, character tables and tables of marks | order of S5 = 120; C8 has 8 irreducible characters |
| PARI/GP | 2.15.4 | 8th cyclotomic polynomial x^4 + 1; order of 3 mod 7 = 6 |
| nauty | 2.8.8 | `nauty-geng -c 4`: 6 graphs |
| Maxima | 5.46.0 | factor(x^4 − 1) |
| z3 | binary in `/usr/local/bin`, Python z3-solver | import |
| CaDiCaL, MiniSat, PicoSAT | 1.7.4 and distribution versions | installed, on PATH |
| Kissat | 4.0.4, source `8af8e56` | `--version` |
| drat-trim | source `2e3b2dc` | a two-clause contradiction with the empty-clause proof: `s VERIFIED` |
| Python | sympy 1.14.0, scipy 1.18.1, mpmath 1.3.0, numpy 2.5.3, python-flint 0.9.0, python-sat 1.9, galois 0.4.13, gmpy2 2.3.2, networkx 3.7, numba 0.68.1, qutip 5.3.1, cvxpy 1.9.4, hypothesis 6.170, matplotlib 3.11.2, pandas 3.0.5, PyMuPDF, Pillow 13.0 | import of each |
| Graphviz, qpdf, Ghostscript, poppler | 2.43.0 and distribution versions | `dot -V`, `pdfinfo` |

## What was wrong with the environment, and the change

The cloud environment "PCP" ran its setup script, but GAP, PARI, nauty, Maxima, Graphviz and XeLaTeX were absent in this fresh container: the script called `apt-get install` without `apt-get update`. The script was replaced on 11 December 2026 (approved through the environment tool) by one that updates first and adds QEMU, OVMF, the SAT solvers, drat-trim, Kissat, PyMuPDF and the extra TeX packages. It is unproven until a fresh session starts on it.

The clone was shallow, so `edition/verify_baseline.py` failed with "predecessor digest matches no earlier MANIFEST.json". After `git fetch --unshallow` it passes: 1,842 files, 41 papers, 434 registry rows. A fresh session should unshallow before running the verifier.

## Calibration

`Director_Z/calibration/session_Z6_2026-12-11/`: retrieval 15 of 15 by the tool (answers hashed before comparison; items chosen by the participant, with the texts in its context), application NOT_MEASURED, no threshold, no claim. `core.calibration`: CONSISTENT AS DECLARED, which says the numbers agree and not that they are true.
