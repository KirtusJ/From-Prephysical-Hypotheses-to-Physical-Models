# Builder attempt 1 on Z6-06 (notes, appended after each step)

Step 0 (11 Dec 2026). Read STATEMENT.md only. Control: tr(P_+(0)V(0)) = v_+(0) = 1/sqrt2 by fact (i)
(cos 0 / sqrt(1+1)); omega_+(pi/2) = arcsin(1/sqrt2) = pi/4. To be checked numerically by the program.

Step 1. Route chosen (differs from the suggested one; no k-derivative of w_t is ever taken):
  rho^a_t(k) = sum_{s=1}^t [ tr(R_{s-1} V(k_s)) - v_a(k_s) ],  R_{s-1} = Pi_{s-1} P_a(k) Pi_{s-1}^*.
  (tr(P_a(k) Pi^* V Pi) = tr(Pi P_a Pi^* V), and v_a = tr(P_a V) by (i).)
  Then expand w_{s-1} in the eigenbasis at k_s; diagonal part = |beta_s|^2 (v_b - v_a), off-diagonal part
  = 2 Re f(k_s) alpha_s conj(beta_s), f = i(1 - conj(l_a) l_b) M_ba. Substituting beta = gamma + Phi c alpha with
  c = l_b M_ba/(l_a - l_b) kills the non-oscillating O(Phi) term exactly (f conj c = -i|M_ba|^2, purely imaginary);
  the rest is a gap-oscillating sum, handled by one summation by parts.

Step 2. Run 1: `cd .../builder/attempt1 && python3 check_lemmas.py run1_T2.txt 2.0` (exit 0, 63 s).
  5 of 5 symbols qualify (gap > 0.25). P0 to P6: 0 failures over 5 cases x 4 values of Phi (64 k each).
  Control: tr(P_+(0)V(0)) = 0.70710678... = 1/sqrt2, omega_+(pi/2) = 0.78539816... = pi/4.
  sup|rho|/Phi in [0.77, 3.07]; proved constant Cbound(2) in [716, 6834]: loose by a factor ~1000.
  Fact (i) checked only on the example (for the others v_a is defined by (i)).

Step 3. Run 2: `cd .../builder/attempt1 && python3 check_lemmas.py run2_T6.txt 6.0` (exit 0, 142 s). 0 failures of P0 to P6
  over 5 x 4. sup|rho|/Phi at T=6: example 1.47 (1.16 at T=2), diagC0 1.72 (1.35), diagC1 1.23 (1.03),
  SCSC0 0.87 (0.84), SCSC1 3.07 (3.07). The proved constant grows like T^3; the data grow far more slowly.

Step 4. Lean, cancellation identity. Command: `cd /root/lean/mathlib_proj && PATH=$HOME/.elan/bin:$PATH lake env lean Scratch_Z606/Cancel.lean`.
  First run FAILED (kept): z606_cancel passed; z606_cancel_re left goal `(↑(Complex.abs M) ^ 2).im = 0` after
  `simp [mul_conj, Complex.normSq_eq_abs]` (sorryAx in its axioms). Fixed to `rw [mul_conj]; simp`; second run exit 0,
  both theorems depend only on [propext, Classical.choice, Quot.sound]. Copy: Z606Cancel.lean.
