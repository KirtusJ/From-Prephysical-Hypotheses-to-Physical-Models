"""Recompute the U3 comparison, Taylor enclosures and empirical controls."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import u3_bounds as bounds
import u3_taylor as balls
from evidence import formal, payload, need


def cross_coeffs():
    def rec(t,other):
        if isinstance(t,tuple):
            need(len(t)==len(other),"coefficient shape")
            for a,b in zip(t,other):
                rec(a,b)
        else:
            u=balls.q(str(t))
            need(u.overlaps(other) and (u-other).abs_upper() < balls.q("1e-28"),"coefficient")
    for k in ("SM","SS","TT"):
        rec(getattr(bounds,k),getattr(balls,k))


def comparison():
    # The fixed-point guest test is deliberately coarser than the root
    # certification. Do not use it as an analytic truncation bound.
    control=[]
    for name in (balls.REF,balls.UP,balls.DOWN):
        for y,j in ((0,0),(0,1),(1,1)):
            control.append((name,y,j,1))
    control.extend([(balls.UP,".51",1,1),(balls.UP,".52",1,1),(balls.DOWN,0,1,2)])
    need(len(balls.TESTS)==9,"tests")
    by_key={r[:3]:r[3] for r in balls.TESTS}
    need(set(by_key)=={d[:3] for d in control[:9]},"coverage")
    centers=[by_key[d[:3]] for d in control[:9]]+["4.832099990751944","4.832083308020813","4.506149682352153"]
    expected=[]
    for i,(spec,y,j,k) in enumerate(control):
        a,s,g=map(Q,spec)
        f,_,_=balls.residual(balls.low(spec,balls.q(y)**2,j),centers[i],switch=0 if k==2 else None)
        row=(a*1000,s*10**6,g*10**6,Q(y)*1000,j,k)
        expected.append((row,balls.q(centers[i]),f))
    rows=payload("U3_Crossing")
    need(len(rows)==24,"guest count")
    def ok(index,row):
        n,i,*more=map(int,row.split())
        param,x,f=expected[index%12]
        X=balls.R(more[-2])/10**9
        F=balls.R(more[-1])/10**9
        return (n==(256,1024)[index//12] and i==index%12 and tuple(more[:-2])==param
                and f*F>0 and abs(X-x)<balls.q("1e-6") and abs(f-F)<balls.q("1e-6"))
    for i,row in enumerate(rows):
        need(ok(i,row),row)
        orig=row.split()
        for j in range(len(orig)):
            fields=orig[:]
            fields[j]=str(int(fields[j])+(10000 if j>=8 else 1))
            need(not ok(i," ".join(fields)),"guest substitution")
    print("PASS 24 guest checks of inputs, crossing time and residual. 240 substitutions rejected.")


def main():
    cross_coeffs()
    bounds.constants()
    bounds.gaugebounds()
    bounds.topbounds()
    bounds.adjoint()
    balls.checks()
    comparison()
    names=formal("CrossingOrder","U3")
    need(names==["terminal","source_signs","switch_sign","trichotomy","critical"],"formal coverage")
    print("PASS U3. Five archived Lean declarations. ODE hypotheses checked separately.")


if __name__=="__main__":
    main()
