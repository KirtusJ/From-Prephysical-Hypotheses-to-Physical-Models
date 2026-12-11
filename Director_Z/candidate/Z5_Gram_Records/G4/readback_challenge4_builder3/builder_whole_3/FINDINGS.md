# FINDINGS (builder on Z5 "Gram Records" F10; input: text/ only)

Target (FORM.md, F10, quoted): "S3 reaches −n/2 with n-th-root arm amplitudes (exact, n = 2 to 9; the arms
are class vectors only when the class's M is a multiple of n) ... Use against a rival needs F6's
calibration (equal, fixed strengths)".

Programs: prog/f10.py (run1/result.txt, rerun1 byte-identical, sha256 928c18f9...), prog/f10b.py
(run2/result.txt, 9771119f...). Commands:
  python3 prog/f10.py /tmp/claude-0/s/848288062034/scratchpad/build_z5_whole_3/run1/result.txt
  python3 prog/f10b.py /tmp/claude-0/s/848288062034/scratchpad/build_z5_whole_3/run2/result.txt
Predicates P0-P7, Q1-Q4: all PASS on first run. None failed; nothing to keep as failed.

Conventions. Arm amplitudes are scalars v_i = <a_i|A|s> of one column of one class step A.
K_ij = (W+ - W-)/(W+ + W-), W+- = |v_i +- v_j|^2 (F6's definition). Hidden-sign model with strengths:
lambda fixes real x_i(lambda) != 0; port probabilities normalised per lambda, so
K_ij = E_lambda[2 x_i x_j/(x_i^2 + x_j^2)]. Equal fixed strengths = |x_i| constant: K_ij = E[s_i s_j].

## Theorem 1 (PROVED; COMPUTED n = 2..16). One fixed M = 6 suffices for every n >= 2; M = 6 is the least M that works for every odd n >= 3.
Statement. Let n = 3 + 2k (k >= 0) or n = 2k (k >= 1), m = 1 + ceil(log2(k+1)) (odd) / 1 + ceil(log2 k) (even, m>=1).
A = F3 (x) H^{(x)m} is a class step, gains in mu_6, degree 3*2^m, A*A = 3*2^m I. Its column
s = (1, 1...1) contains n vertices whose amplitudes, under one degree-2 analyzer per pair (gains +-1),
give Sum_{i<j} K_ij = -n/2 exactly.
Proof. (i) Kronecker products of class steps of full support: each entry is one product
w^{jk}(-1)^{<x,y>} in mu_3 mu_2 = mu_6; (A1(x)A2)*(A1(x)A2) = A1*A1 (x) A2*A2 = 3I (x) 2^m I.
(ii) Column s: entry at row (j,y) is w^j (-1)^{|y|}, w = e^{2 pi i/3}. For m >= 1 half of the y have
even weight, so each of the six values +-w^j appears 2^{m-1} times. Odd n: take rows (0,0),(1,0),(2,0)
(amplitudes 1, w, w^2) and k rows (0,y) with |y| even, y != 0 (amplitude +1; need k <= 2^{m-1} - 1)
and k rows (0,y) with |y| odd (amplitude -1; need k <= 2^{m-1}). m = 1 + ceil(log2(k+1)) gives
2^{m-1} >= k+1. Even n: k copies of (+1,-1), same count. All |v_i| = 1 and Sum v_i = 0.
(iii) Analyzer: |V| = 3*2^m is even; take any perfect matching containing {a_i, a_j} and put
H = [[1,1],[1,-1]] on each matched pair, a_i first. Entries +-1, two per row and column, P*P = 2I:
a class step of degree 2. (P A e_s)_{a_i} = v_i + v_j, (P A e_s)_{a_j} = v_i - v_j (only a_i, a_j feed
these two vertices). So W+- = |v_i +- v_j|^2, K_ij = 2 Re(v_i conj v_j)/(|v_i|^2+|v_j|^2) = Re(v_i conj v_j).
(iv) Sum_{i<j} Re(v_i conj v_j) = (|Sum v_i|^2 - Sum |v_i|^2)/2 = (0 - n)/2 = -n/2.
Least M. For unit scalars, (iv) shows Sum K = -n/2 iff Sum v_i = 0. n = 3: v1+v2+v3 = 0 with unit
moduli forces v2/v1 a primitive cube root; v2/v1 in mu_M, so 3 | M. n = 5 with M = 3:
a + b w + c w^2 = (a-c) + (b-c) w = 0 forces a = b = c (1, w independent over Q), so 5 = 3a: impossible.
So the least M that works for all odd n >= 3 is a multiple of 3 other than 3; M = 6 works. (Any M with
6 | M works.) This replaces F10's "M a multiple of n".
Scope / NOT proved: the analyzer is a second tick with a different step (A then P_ij), selected per pair.
Writing it as ONE homogeneous step with a clock and a setting (D8/D8') is not done here.

## Theorem 2 (hidden side; parts PROVED as marked)
(a) PROVED. Equal fixed strengths: Sum_{i<j} s_i s_j = ((Sum s)^2 - n)/2 >= (1-n)/2 for odd n (Sum s odd),
    -n/2 for even n; mixtures by linearity. COMPUTED exhaustively n = 2..15 (P4).
(b) PROVED (weakens the calibration hypothesis to a ratio bound). If at every lambda all |x_i|/|x_j| lie in
    [1/rho, rho], c = 2rho/(1+rho^2), odd n:  Sum K >= -c(n-1)/2 - (1-c) floor(n^2/4).
    Proof: c_ij = 2r_i r_j/(r_i^2+r_j^2) = g(r_i/r_j), g(t) = 2t/(1+t^2) decreasing on t >= 1, so c_ij in [c,1].
    Sum s_i s_j c_ij = c Sum s_i s_j + Sum s_i s_j (c_ij - c); first >= -c(n-1)/2 by (a); in the second,
    same-sign terms are >= 0 and each of the at most floor(n^2/4) opposite-sign terms is >= -(1-c).
    Average over lambda. This exceeds -n/2 iff (1-c)(n-1)^2 < 2; n = 3: iff rho < 2 + sqrt(3).
    Sampled check P7 (8000 rational cases, n = 3,5,7,9): 0 violations.
(c) PROVED (n = 3, no calibration at all, per-lambda model): Sum K >= -(4 - 2 sqrt 2) = -1.1716 > -3/2.
    Proof: up to global sign, sigma = (+,+,+) gives >= 0; otherwise Sum = c12 - c13 - c23. With
    u = log r1 - log r3, v = log r2 - log r3: sech(u-v) - sech u - sech v. Put a = sech u, b = sech v.
    cosh(u-v) <= cosh u cosh v + |sinh u sinh v| = (1 + sqrt((1-a^2)(1-b^2)))/(ab) <= (2 - ab)/(ab)
    (Cauchy-Schwarz: ab + sqrt((1-a^2)(1-b^2)) <= 1). So the sum >= -(a + b - ab/(2-ab)).
    With p = ab, a + b <= 1 + p ((1-a)(1-b) >= 0), so a + b - ab/(2-ab) <= h(p) = 1 + p - p/(2-p),
    whose maximum on [0,1] is 4 - 2 sqrt 2 at p = 2 - sqrt 2 (Q1, sympy exact).
    COMPUTED (float, not proof): infimum ~ -1.134884 (scipy; sample of 2e5 never below, Q2, Q3).
(d) PROVED (negative; exact equality of strengths is needed for -(n-1)/2). n = 3, x = (e^L, e^-L, -1),
    0 < L < arccosh(golden ratio): Sum K = sech 2L - 2 sech L < -1. Proof: c = cosh L > 1, cosh 2L = 2c^2-1;
    1/(2c^2-1) - 2/c + 1 < 0 iff 2c^3 - 4c^2 + 2 < 0 iff (c-1)(c^2-c-1) < 0 iff c < (1+sqrt5)/2.
    Strength ratio e^{2L} can be any value in (1, e^{2 arccosh phi}) ~ (1, 8.35) [first written as 4.24, a slip, corrected after computing]. Exact instance
    x = (1,-2,4): -96/85 < -1 (P5).
(e) PROVED (negative; a different hidden model). If the port weights are averaged over lambda before the
    ratio (K_ij = 2E[x_i x_j]/(E x_i^2 + E x_j^2)), real hidden amplitudes reach -3/2 at n = 3 with EQUAL
    mean strengths: x_i = cos(phi + 2 pi i/3), phi in {0, pi/2} equiprobable, E[x_i x_j] = cos(2pi(i-j)/3)/2,
    so every K_ij = -1/2 (P6, exact). This is F6 with real vectors in R^2. Hence F10's separation holds
    for joint +-1 pair outcomes, not for hidden real waves read by summed weights.
