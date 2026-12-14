STRENGTHENED: F10. One fixed M = 6 (least possible) replaces "M a multiple of n", for every n >= 2, by a proof; the calibration hypothesis is weakened from equal strengths to a strength-ratio bound. Removing calibration entirely is false (counterexamples kept).

CONTROL: A = diag(1,i)H = [[1,1],[i,-i]]. Entries in mu_4, two per row and column, A*A = [[2,0],[0,2]]. YES (P0 PASS).

Quoted: "S3 reaches -n/2 with n-th-root arm amplitudes (exact, n = 2 to 9; the arms are class vectors only when the class's M is a multiple of n) ... Use against a rival needs F6's calibration (equal, fixed strengths)".

New statements:
T1 (PROVED; COMPUTED n=2..16). A = F3 (x) H^{(x)m} is a class step with gains in mu_6 and A*A = 3*2^m I. For odd n = 3+2k we take m = 1+ceil(log2(k+1)). Its column (1,1..1) contains arms {1, w, w^2} plus k pairs (+1,-1). For each pair, one degree-2 analyzer with gains +-1 (H on a perfect matching) gives Sum K = -n/2 exactly. Proof: each entry is a single product; each value +-w^j appears 2^{m-1} times in the column; the analyzer gives W+- = |v_i +- v_j|^2; and Sum_{i<j} Re(v_i conj v_j) = (|Sum v|^2 - n)/2. M = 6 is least: n = 3 forces 3|M, and M = 3 fails at n = 5.
T2. Hidden sign model with strengths, normalised per lambda:
(a) PROVED: equal strengths give >= -(n-1)/2 for odd n.
(b) PROVED: if every strength ratio is <= rho and c = 2rho/(1+rho^2), then Sum K >= -c(n-1)/2 - (1-c)floor(n^2/4). This separates from -n/2 iff (1-c)(n-1)^2 < 2; for n = 3, iff rho < 2+sqrt3.
(c) PROVED: n = 3 with no calibration gives Sum K >= -(4-2sqrt2) > -3/2. The bound comes from Cauchy-Schwarz on sech; the infimum is ~ -1.134884, COMPUTED by float only.
(d) PROVED, a counterexample: x = (e^L, e^-L, -1) with 0 < L < arccosh(golden ratio) gives Sum K < -1. So -(n-1)/2 needs exact equality of strengths. Exact instance: (1,-2,4) gives -96/85.
(e) PROVED, a counterexample: real hidden amplitudes whose port weights are averaged before the ratio reach -3/2 with equal mean strengths (x_i = cos(phi + 2pi i/3), phi in {0, pi/2}). F10 separates only from +-1 pair-outcome models.

Predicates (all PASS at the first run; no failures to keep):
- P0-P7: python3 prog/f10.py <dir>/run1/result.txt. The rerun is byte-identical (sha256 928c18f9...). P7 is a sample: 8000 seeded cases.
- Q1-Q4: python3 prog/f10b.py <dir>/run2/result.txt. Q2 and Q3 are decided by floats.

Unproved:
- writing the analyzer as part of ONE homogeneous step (D8);
- the exact uncalibrated infimum for n = 3;
- uncalibrated bounds for n >= 5;
- a sharp rho threshold.
Sub-agent of the same family; this is not independent review.
