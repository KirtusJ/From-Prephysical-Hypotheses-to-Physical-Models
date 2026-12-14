# Notes (challenger, chal_z5_whole_4)
## CONTROL (by hand, before any program)
v_0 = 1, v_1 = w = exp(2 pi i/3). conj(v_0) v_1 = w; Re w = cos(2pi/3) = -1/2.
|v_0|^2 + |v_1|^2 = 2. K_01 = 2(-1/2)/2 = -1/2.  Exact check: program predicate P01.
## Hand arguments recorded before the run
- F6: sum K = (1/2)[u^T (C (x) I) u - n], C_ij = 2 a_i a_j/(a_i^2+a_j^2) = a_i a_j * Cauchy kernel; Cauchy kernel PSD,
  quadratic form = 2 int_0^inf ||sum_i a_i e^{-s a_i^2} u_i||^2 ds, zero iff per-norm-class sums vanish. Bound and iff HOLD by hand.
- F3: f(t) = <U^-t v|Delta|U^-t v> is an exponential sum with <= N(N-1)+1 distinct frequencies; f(-k) = <psi|sigma|psi>-1 < 0 if sigma != rho (rho pure). Holds by hand.
- F2 odd N: columns sharing one row give a single unimodular inner product != 0, so support splits into 2x2 blocks -> N even.
- F7: ratio of eigenvalues of H diag(1,e^{i pi/4})/sqrt2: zeta+1/zeta = -1 - sqrt2/2, root of x^2+2x+1/2, not an algebraic integer.
