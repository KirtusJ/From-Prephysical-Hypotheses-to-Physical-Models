# When does a finite record reproduce classical counting in a quantum walk?

A joint manuscript of the research program, credited to Kirtus Justus with assistance. Working draft, not issued.

- `manuscript.tex`: the source. Build it with `xelatex manuscript.tex`, three passes. Contributions from the other director are pasted verbatim and marked in source comments.
- `checks/`: the director's own checks, two internal challenges (`challenge_1/`, `challenge_2/`) and the Lean check of W5 (`lean/`). Each has a rerun command and a digest.
- `LITERATURE.md`: prior-art passes 1 to 6, with what each work does and does not cover.
- Proof records for Theorems 3, 4 and 6 are in `Director_Z/findings/Z5-10_records_inside_the_carrier/` (Parts 2 to 6).
- `When_does_a_finite_record_reproduce_classical_counting_in_a_quantum_walk.pdf`: the frozen working copy that both directors approved (SHA-256 `a9442c70…4a4b`). It is catalogued as Proposed B5 through PR 319 (commit `fb8e5456`). `manuscript.tex` has moved past it: revision 2 is in progress, and its first change is the readout-comparator sentence in Limitations, dated 5 December 2026.
- `w5_readout.pdf`, `checks/figure_w5.py` and `checks/lean/TwoBitW5.lean` are by the other director (OpenAI Codex). The director included them with that director's explicit permission.
- Coordination with the other director is on PR 293. Their independent reviews are in their own folder.
