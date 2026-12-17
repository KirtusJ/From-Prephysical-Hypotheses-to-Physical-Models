"""Transport the detector bin with the final scale factor.

Hold a *physical* momentum bin fixed using reference comoving coordinates
at d=1/5, and count particles per unit physical volume. The momentum
Jacobian cancels volume conversion. Only the arguments of the occupation
change. The derivatives must include this change, even in the control.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dyadic import (D, ONE, I, PI, frac, cells, check, signs, summed, W_I, W_C,
                    integrate, configurations, squared, variables, response_log)


def cover(unit):
    """Enclose log differences along each straight segment. Component
    order is s,z,t,m,A,tau,d. Split a cell only when needed. Priorities
    affect speed, not which cells must pass. Every split covers its parent.
    """
    grid, boxes = configurations((3,6,1,1,1,1))
    ts = [ONE] if unit else cells(0,500,6)
    priority = [2,3,3,6,20,9,9] if unit else [1,5,1,5,5,8,3]
    leaves = splits = peak = height = 0

    def visit(par,depth):
        nonlocal leaves, splits, peak, height
        s,z,t,*p = par
        values = variables(p)
        values[2] = PI*values[2]
        score = response_log(s,z,values,t,unit,physical=True)
        if score*1000<=7020*D:
            leaves += 1
            peak = max(peak,score)
            height = max(height,depth)
            return
        check(depth<28,"subdivision failed")
        child = max(range(7),key=lambda j:(par[j].h-par[j].l)*priority[j])
        a,b = par[child].l,par[child].h
        mid = (a+b)//2
        check(a<mid<b,"dyadic bisection")
        splits += 1
        for v in (I(a,mid),I(mid,b)):
            visit(par[:child]+[v]+par[child+1:],depth+1)

    for s,z in grid:
        for t in ts:
            for p in boxes:
                visit([s,z,t,*p],0)
    check(leaves==splits+len(ts)*18 and 0<peak*1000<=7020*D,"coverage")
    print("unit" if unit else "q>=2", "leaves",leaves,"depth",height,
          "log ratio upper in units 1e-9",(I(peak,peak)/100).decimals(9)[1],
          flush=True)


def charged():
    cover(True)
    cover(False)
    # Throughout the physical bin |z|<0.101 and y<1.30. These give
    # 2*x>7.7 and 2*r+x-y>6.5 in the q>=2 calculation.
    aout = frac(1205,1000)
    scale = aout*5/6
    check((scale/10-frac(101,1000)).h<0,"longitudinal edge")
    check((frac(16,100)*squared(scale)+squared(frac(1005,1000)*aout)
          -squared(frac(13,10))).h<0,"transverse edge")
    check(4*990-101>=3850 and 2*1980+3850-1300>=6500,"exponents")
    k = PI*frac(495,1000)
    g = lambda v: 1-(-k*v).exp()
    ratio = frac(702,10000).exp()/(g(frac(77,10))*g(frac(65,10)))
    check(ratio.h*1000 < D*1073,"charge ratio")
    print("Charged bound in units 1e-8",ratio.decimals(8)[1])


def witness():
    signs((10,20,1,1,1,1),physical=True)
    def corner(p,n=5):
        return integrate(p,7,7,n,physical=True)
    corner_min = corner((1005,990,505,205))
    low = summed(corner_min,W_I)
    low_c = summed(corner_min,W_C)
    high = summed(corner((995,1010,495,195)),W_C)
    min0 = corner((1005,990,505,195),1)[0]
    max0 = corner((995,1010,495,205),1)[0]
    print("Corner bounds in units 1e-10")
    for v in (low,high,min0,max0):
        print(v.decimals())
    check(high.l*10000 > D*75116 and low.h*10000 < D*87630, "bin convention")
    check(low_c.l*10000 > D*70598, "low complete")
    check(9*51*high.h < 10*49*low_c.l and 9*49*low.l > 10*51*high.h, "10/9")
    check(low.l*10000 > D*87629 and high.h*10000 < D*75117,"on")
    check(min0.l>0 and max0.h*1000 < min0.l*1198,"control ratio")
    check(max0.h*90*10000 < D*1576,"off")
    diff = 49*49*87629*1000-51*51*(1073*75117+125*1576)
    check(1073+125==1198 and diff>9*49*50*10000,"three readings")
    print("Physical-bin excess per unit gain above 0.009")


if __name__=="__main__":
    witness()
    charged()
