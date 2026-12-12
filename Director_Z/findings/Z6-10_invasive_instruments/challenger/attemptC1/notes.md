# notes chal_z610c_1
CONTROL: |1+i|^2 = 1^2+1^2 = 2. Matches known answer 2.
Hand derivation step 2: row u of A = (1, g) on cols (u,v).
(A rho A*)_uu = sum_ab A_ua rho_ab conj(A_ub) = rho_uu + |g|^2 rho_vv + conj(g) rho_uv + g rho_vu
 = rho_uu + rho_vv + 2 Re(g rho_vu). So the entry is rho_vu (= conj rho_uv), not rho_uv as written.
Difference = 2Re(g Delta_vu). With g in {1,i}: Re(Delta_vu)=Re Delta_uv, Re(i Delta_vu)=Im Delta_uv. Choice does not matter for existence.
Odd claim by hand: d=2 => each column 2 nonzeros; two columns overlapping in one row have inner product of a single unit term != 0, so overlaps are 0 or 2 rows; columns pair by support => n even.
Run 1: python3 chal.py (sympy 1.14.0), 3m41s, exit 0. 200 instances, 189 qualify for P3. fails: P2b 2638 (expected; convention), all else 0.
P6 used Python complex for entries in {0,+-1,+-i}: values exact in binary float, but it is a float type; P7 is pure integer.
