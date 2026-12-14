# NOTES (challenger 3, whole case Z5)
## CONTROL (answered first, by hand, before any program)
A = [[1, w],[1, -w]], w = exp(i pi/3).
- Non-zero entries per row: 2; per column: 2. Yes.
- Entries 1 (order 1), w (order 6), -w = exp(4 i pi/3) (order 3). All orders divide 6. Yes.
- A*A: (1,1) = 1+1 = 2; (2,2) = |w|^2+|w|^2 = 2; (1,2) = conj(1)w + conj(1)(-w) = 0; (2,1) = 0. So A*A = 2I. Yes.
Answer: YES. (Rechecked exactly in sympy as predicate P0 of chal.py.)
