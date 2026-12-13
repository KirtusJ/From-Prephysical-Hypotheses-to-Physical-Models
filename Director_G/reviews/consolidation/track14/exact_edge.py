"""Inertia at the claimed exact edge over Z[sqrt(3)] with congruence pivoting."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"neon_inflow"))
from exact_pair_gap import column, add, sub, mul, div, sign, unit, root, zero

def inertia(n):
    # Columns of 8W. 16(H−sqrt(3)I/2) = 8W + 8W^T − 8sqrt(3)I.
    size = 2*n
    columns = [column(i,n) for i in range(size)]
    a = [[sub(add(columns[i][j], columns[j][i]), mul((8,0),root) if i==j else zero)
          for j in range(size)] for i in range(size)]
    signs = []
    previous = unit
    for k in range(size):
        pivot = next((i for i in range(k,size) if a[i][i]!=zero), None)
        if pivot is None:
            # A vanished diagonal alone would not establish a zero block.
            assert all(a[i][j]==zero for i in range(k,size) for j in range(k,size))
            return signs.count(1), signs.count(-1), size-k
        a[k],a[pivot] = a[pivot],a[k]
        for row in a:
            row[k],row[pivot] = row[pivot],row[k]
        d = a[k][k]
        signs.append(sign(d)*sign(previous))
        for i in range(k+1,size):
            for j in range(i,size):
                a[i][j] = a[j][i] = div(sub(mul(d,a[i][j]),mul(a[i][k],a[k][j])),previous)
        previous = d
    return signs.count(1), signs.count(-1), 0

if __name__=="__main__":
    for width in [8,12,16,20,24,32,40]:
        result = inertia(width)
        assert result == (2,width,width-2)
        print(width,*result)
