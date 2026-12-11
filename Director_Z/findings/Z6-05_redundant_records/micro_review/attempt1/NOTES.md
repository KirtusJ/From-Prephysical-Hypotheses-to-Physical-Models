# Micro-review attempt 1 of "The argument for every k" (Z6-05), read only ../ARGUMENT.md

## CONTROL (answered first)
k = 1, E = {1}, s_S = 1, R1 = 0, A = 0: by F3 and the u = 0 bullet, S XOR R1 = s_S = 1 with probability 1 under the square.

## Steps
1. Read ../ARGUMENT.md. Hand check of the amplitude: z_i(r_i XOR x) = z_i r_i + z_i x mod 2, so the exponent is
   sum z_i r_i + y a + x(s_S + x' + sum z_i) mod 2, as written.
2. Program check.py (exact integers, brute force over walks) written with predicates fixed before running.
3. Run: `cd /tmp && python3 <attempt1>/check.py <attempt1>/result_run1.txt`. Starts checked: k=1: 16, k=2: 64, k=3: 256
   (every E, every sharp start; P7 with extra start bit 0 and 1). Failures 0 of 7 predicate families (P1-P7).
   u >= 2 cases present: k=2 E empty, k=3 |E| <= 1.
## Verdicts
(1) OK. (2) OK, including u >= 2 ("exactly one walk" holds; F6 support right). (3) OK, also given A.
(4) OK for r_{k+1} = 0 and 1; wording GAP: "was already uniform on its reachable set and stays so" does not say the
    marginal support of (S,R1..Rk) is unchanged (it is: x', z_E free, x uniform either way).
(5) "covers every k >= 1" rests on the hand bookkeeping, as the text itself says; "120 starts" = 8+16+32+64 (E full, k=1..4), consistent.
