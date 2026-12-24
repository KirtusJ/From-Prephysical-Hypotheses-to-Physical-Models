"""Check the six-way readout control using the printed assignment example."""
from fractions import Fraction as F
from itertools import permutations
s=range(3)
a=((9994,72,342),(4,9592,177),(2,337,9482))
C=[[F(x,sum(row[j] for row in a)) for j,x in enumerate(r)] for r in a]
f=sum(C[i][i] for i in s)/3
avg=[[sum(C[p[i]][p[j]] for p in permutations(s))/6 for j in s] for i in s]
if not all(avg[i][j]==(f if i==j else (1-f)/2) for i in s for j in s):
    raise ValueError("permutation average")
k=(3*f-1)/2
if not 0<k<1:
    raise ValueError("degenerate detector")
print("mean diagonal",f,"TV multiplier",k,float(k))
