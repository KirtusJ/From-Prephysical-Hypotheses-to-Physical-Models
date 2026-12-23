"""Transcribed percentages from Chen et al., arXiv:2208.05879 Fig. 4(b).
Use the table as a stress channel only. Rows reported, columns prepared.
"""
import sys
from pathlib import Path
from itertools import permutations
from math import log
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import F, H, W, I, ONE, ZERO, roots, best, require, diff

RAW=((9994,72,342),(4,9592,177),(2,337,9482))
COLS=tuple(sum(row[j] for row in RAW) for j in I)
C=tuple(tuple(F(x,COLS[j]) for j,x in enumerate(row)) for row in RAW)

def apply(lines,order,m=C):
    return tuple(tuple(sum(m[i][j]*c[k] for c,j in zip(lines,order))
                        for k in (0,1)) for i in I)

def sign(x,err):
    require(abs(x)>err,"inconclusive interval")
    return 1 if x>0 else -1

def rounding(order,h,w):
    # All stochastic columns within 1/2 last displayed digit, including
    # conservative additional allowance for normalizing the central example.
    errs=tuple(tuple(F(1,20000)+abs(C[i][j]-F(RAW[i][j],10000))
                      for j in I) for i in I)
    dh,dw=(apply(tuple((abs(a),abs(b)) for a,b in l),order,errs) for l in (H,W))
    # A normalized central probability need not fit the last-digit display intervals.
    # Use its distance from the raw displayed value in the enclosure.
    knots=[(ZERO,ZERO),(ONE,ZERO)]
    for (a,b),(da,db) in zip(h+w,dh+dw):
        if sign(a,da)!=sign(a+b,da+db):
            require(abs(b)>db,"slope")
            z=-a/b
            dz=(da+z*db)/(abs(b)-db)
            knots.append((z,dz))
    knots.sort()
    require(len(knots)==5 and all(l+dl<r-dr for (l,dl),(r,dr) in zip(knots,knots[1:])),"bend enclosure")
    signs=[]
    for z,dz in knots:
        def err(lines,errors):
            return max(da+z*db+dz*(abs(b)+db) for (a,b),(da,db) in zip(lines,errors))
        radius=err(h,dh)+err(w,dw)
        signs.append(sign(diff(z,h,w),radius))
    return ''.join('+' if a>0 else '-' for a in signs)

def main():
    require(COLS==(10000,10001,10001),"transcription")
    # A separate feasible center with every entry strictly inside the display intervals.
    center=tuple(tuple(F(x,10000)-F(COLS[j]-10000,30000) for j,x in enumerate(row)) for row in RAW)
    require(min(min(row) for row in center)>0 and
            all(sum(row[j] for row in center)==1 for j in I),"nonempty rounding set")
    f=sum(C[i][i] for i in I)/3
    # Symmetric misassignment with the identical average diagonal.
    same=tuple(tuple(f if i==j else (ONE-f)/2 for j in I) for i in I)
    print("column sums (units .01 percent)",*COLS,"normalized mean diagonal",float(f))
    for order in permutations(I):
        h,w=(apply(x,order) for x in (H,W))
        require(all(sum(a)==0 for a in zip(*h)) and all(sum(a)==0 for a in zip(*w)),"mass")
        rt=roots(h,w)
        signs=rounding(order,h,w)
        require(len(rt)==2 and sum(a!=b for a,b in zip(signs,signs[1:]))==2,"rounding count")
        sy=roots(apply(H,order,same),apply(W,order,same))
        require(sy==roots(),"isotropic alternative")
        print(''.join(map(str,order)),signs,"times",*[f"{-log(float(z)):.9f}" for z in rt],
              "peak gaps",*[f"{float(y):+.7g}" for z,y in best(h,w)])
    print("PASS both crossings survive display rounding for every assignment. Symmetric comparison retains four.")

if __name__=="__main__":
    main()
