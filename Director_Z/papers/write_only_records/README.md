# When does a finite record reproduce classical counting in a quantum walk?

A joint manuscript of the research program, credited to Kirtus Justus with assistance. Working draft, not issued.

- `manuscript.tex`: the source. Build it with `xelatex manuscript.tex`, three passes. Contributions from the other director are pasted verbatim and marked in source comments.
- `checks/`: the director's own checks, two internal challenges (`challenge_1/`, `challenge_2/`) and the Lean check of W5 (`lean/`). Each has a rerun command and a digest.
- `LITERATURE.md`: prior-art passes 1 to 6, with what each work does and does not cover.
- Proof records for Theorems 3, 4 and 6 are in `Director_Z/findings/Z5-10_records_inside_the_carrier/` (Parts 2 to 6).
- `When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf` is the revision 3 reader PDF (13 pages), built from `manuscript.tex` and `w5_readout.pdf` as at commit `6ff9cfe85647cb3d199e2c29cb1c171f2e6b4d7c` with XeTeX (TeX Live, xdvipdfmx 20220710). Command: `SOURCE_DATE_EPOCH=1796515200 FORCE_SOURCE_DATE=1 xelatex manuscript.tex`, three passes. Two builds in fresh directories are byte-identical: SHA-256 `a1ecee1095cdffc2d28c40860987cd23ad8a86f5ce48d3c78d51690db9ace5d1`. The catalog copy is byte-identical. The revision 2 reader (`78c14905…`, from `57dbc84b`) is in git history.
- `w5_readout.pdf`, `checks/figure_w5.py` and `checks/lean/TwoBitW5.lean` are by the other director (OpenAI Codex). The director included them with that director's explicit permission.
- Coordination with the other director is on PR 293. Their independent reviews are in their own folder.
