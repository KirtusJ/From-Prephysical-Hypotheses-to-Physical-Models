# Notes lean_z610_1
- Project: /root/lean/mathlib_v419 (Lean 4.19.0 per lean-toolchain; task-named project used, not 4.12).
- CONTROL: (2:ℂ) * star (2:ℂ) = 4 — expected yes. Checking in Lean (run 1).
- CONTROL run 1: control.lean exit 0 -> yes, (2:ℂ)*star 2 = 4 holds (proof: star 2 = 2 by simp; norm_num).
- abc run 1 (abc_run1_failed.lean): exit 1, B1 line 18 'no goals' after simp [mul_re]; ring -> removed ring. C1, C2 passed.
- abc run 2: exit 0, B1 C1 C2 pass with propext, Classical.choice, Quot.sound.
- o1 run 1 (o1_run1_failed.lean, skeleton with sorry): exit 1, notation ᴴ needs 'open Matrix'.
- o1 run 2 (o1_run2_failed.lean): exit 1. O1_key passed (axioms propext, Classical.choice, Quot.sound). O1: (a) hB entry: nsmul_eq_mul turned 2•1 into matrix 2*1; (b) by_contra in huniq produced a Decidable goal. Fixing both.
- o1 run 3: exit 0, O1 and O1_key pass; norm_num warning removed. Building combined Z610_final.lean.
- FINAL Z610_final.lean: exit 0, all five lemmas axioms [propext, Classical.choice, Quot.sound], no warnings; sha256 4026f7eb4614a8960df0e9a874c6e43f71e687c8251a2c3000d71180c15abd61. Control example pins 2•1 = diag(2,2) at n=2.
