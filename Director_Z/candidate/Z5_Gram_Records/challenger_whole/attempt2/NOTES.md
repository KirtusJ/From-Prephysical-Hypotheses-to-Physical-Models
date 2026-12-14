# NOTES (challenger, separated first pass, same model family)

## CONTROL (answered first, by hand, before reading the candidate text)
A = [[1, i],[1, -i]]. A* = [[1, 1],[-i, i]].
A*A = [[1*1+1*1, 1*i+1*(-i)],[(-i)*1+i*1, (-i)(i)+(i)(-i)]] = [[2, 0],[0, 2]] = 2I.
Each row and column has exactly 2 non-zero entries; entries 1, i, 1, -i are fourth roots of unity.
Answer: YES, A is a degree-2 class step with fourth-root gains and A*A = 2I.
(Rechecked by program as predicate P0.)
