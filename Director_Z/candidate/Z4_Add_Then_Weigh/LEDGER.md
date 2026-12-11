# Z4 "Add-then-Weigh": Ledger (STIPULATED CANDIDATE, NOT AN ONTOLOGY)

Each row is an attack, its target, who made it, its files and its verdict:
- **KILL**: ends the candidate.
- **WOUND**: recorded against the candidate.
- **HELD**: the attack was carried out and failed.
- **DISCARDED AT CONSTRUCTION**: a proposed stipulation broken before it entered a draft.

| Row | Date | Target | Attack | By | Files | Verdict |
|---|---|---|---|---|---|---|
| 1 | 11 Dec 2026 | proposed G-a: gravity is a linear gain, the same for every walker | Universality of free fall. Two coins (θ = π/4, π/3) from rest give x(50) = 11.60 and 6.93, differing by 40 per cent. The gain shifts quasi-momentum universally (like charge), not acceleration | director | `attacks/D1_free_fall/free_fall.py`, `run1/` (F1) | DISCARDED AT CONSTRUCTION |
| 2 | 11 Dec 2026 | proposed G-b: gravity is a lapse on quasi-energy, any two-band step | The lapse works in the valley where the zero is set: fall ratio 0.9992 and 0.9967 for θ = 0.05, 0.1. The doubler valley falls the wrong way, 60 and 30 times harder. Quasi-energy is defined only modulo 2π, and the non-lazy steps scanned (0 of 32,761) have no single light valley | director | `free_fall_followup.py` (FF2 to FF4), `one_valley_scan.py` | DISCARDED AT CONSTRUCTION |
| 3 | 11 Dec 2026 | proposed G-c (A10 + A12): lazy step with one light valley | Existence: 864 of 32,761 lazy pairs. Universality: P = 0.9632 and 0.9567, ray ratios 0.99999. Heavy states fall up (P ≈ −7) | director | `lazy_valley_scan.py`, `lazy_free_fall.py` | HELD at ray level. The prediction "heavy states fall up" is a consequence that could be refuted |
| 4 | 11 Dec 2026 | run 1 of `free_fall.py`, F3 | My second band was the first band reflected in k | director | `run1/FAILURE_NOTE.txt` | failed predicate kept; the follow-up corrects it |
| 5 | 11 Dec 2026 | proposed "three dimensions" for A9 | No lazy single-valley step has been constructed or checked in three dimensions. Stipulating one would repeat Z3's empty stipulation | director | none: a decision not to stipulate | DISCARDED AT CONSTRUCTION; draft 0 is one-dimensional |
| 6 | 11 Dec 2026 | F1 on the recorded world | A register written per tick breaks the strong connectivity that G10 Theorem 5.26 needs. F1's restriction does not cover the recorded world, and A3 is purely stipulated there | director | FORM.md "Not claimed" | WOUND, accepted in draft 0's own text |

All five programs of `attacks/D1_free_fall/` were rerun in fresh directories with byte-identical results (sha256 prefixes 19b66dbf, 0727a69a, de9c2733, 5580d0f7, 1a00895b).
