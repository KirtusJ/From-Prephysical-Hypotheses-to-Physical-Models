"""Enclose each Re/Im phase with interval arithmetic before embedding its fixed-point value."""
from pathlib import Path
from mpmath import iv
iv.dps=75
scale=10**9
values=((iv.sqrt(5)-1)/2,iv.mpf(3)/5,iv.mpf(5)/8)
data=[]
def nearest(enclosure):
    candidate=int(float(enclosure.mid)+.5) if float(enclosure.mid)>=0 else -int(-float(enclosure.mid)+.5)
    assert enclosure.a>candidate-iv.mpf(1)/2 and enclosure.b<candidate+iv.mpf(1)/2
    return candidate
for f in values:
    row=[]
    for x in range(61):
        theta=2*iv.pi*f*x
        pair=[nearest(fun(theta)*scale) for fun in (iv.cos,iv.sin)]
        row.append("{%d,%d}"%tuple(pair))
    data.append("{"+",".join(row)+"}")
Path(__file__).with_name("phase_table.h").write_text("static const Complex phase_table[3][61]={\n"+",\n".join(data)+"\n};\n")
