# NOTES (builder, Z5 Gram Records, F10)

## CONTROL (answered first)
A = diag(1, i) * [[1,1],[1,-1]] = [[1, 1],[i, -i]].
- entries 1, 1, i, -i: each a root of unity of order dividing 4 (fourth-root gains).
- every row and every column has exactly 2 non-zero entries: degree 2.
- A* = [[1, -i],[1, i]]; A*A = [[1*1 + (-i)(i), 1*1 + (-i)(-i)],[1 + i*i, 1 + i*(-i)]] = [[2, 1-1],[1-1, 2]] = 2I.
Answer: YES, a degree-2 class step with fourth-root gains and A*A = 2I. (Rechecked by program, predicate P0.)
