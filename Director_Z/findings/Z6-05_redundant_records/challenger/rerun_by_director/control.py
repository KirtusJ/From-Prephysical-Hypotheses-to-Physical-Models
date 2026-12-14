"""CONTROL: single-qubit carrier, one phase 'H on qubit S', period 1, start bit 0, square end law after 2 steps.
Gain -1 exactly when old b and new b are both 1. Exact integers."""
from fractions import Fraction
amp={0:1,1:0}
for t in range(2):
    new={0:0,1:0}
    for b,a in amp.items():
        for nb in (0,1):
            new[nb]+=a*(-1 if (b==1 and nb==1) else 1)
    amp=new
print({v:Fraction(a*a,2**2) for v,a in amp.items()})
