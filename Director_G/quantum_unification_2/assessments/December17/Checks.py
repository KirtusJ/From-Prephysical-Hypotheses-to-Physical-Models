"""Independent arithmetic for the review of the 08:03 UTC reading copies.

Use Python 3.11+ with no third-party modules. Fractions carry the inequalities.
Float outputs for exponential scales and other illustrative estimates are
diagnostics. This does not substitute for the original interval programs.
"""
from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, exp, gcd, pi, sqrt


def check(ok, why):
    if not ok:
        raise ValueError(why)


def exact_solve(b, c, a):
    """Gauss-Jordan and a separate two-difference check."""
    rows = [[b[i], c[i], Q(1), a[i]] for i in range(3)]
    for j in range(3):
        i = next(k for k in range(j, 3) if rows[k][j])
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for k in range(3):
            if k != j:
                rows[k] = [v - rows[k][j] * z for v, z in zip(rows[k], rows[j])]
    t, u, inv = (q[-1] for q in rows)
    det = (b[0]-b[1])*(c[1]-c[2]) - (b[1]-b[2])*(c[0]-c[1])
    check(t*det == (a[0]-a[1])*(c[1]-c[2])-(a[1]-a[2])*(c[0]-c[1]), "t")
    check(all(t*x+u*y+inv == z for x,y,z in zip(b,c,a)), "three equations")
    return det, t, u, inv


def coeff(parity, real=False):
    # Dynkin index sums. Above the intermediate scale, the fermion index
    # is six per factor. Complex (1,2,2) contributes one per weak factor.
    l = -Q(22,3) + 4 + (Q(1,6) if real else Q(1,3))
    rr = l + Q(20,3)
    if parity:
        l += Q(20,3)
    four = -Q(44,3) + 4 + Q(9,3)*(1+int(parity))
    return ((3*rr+2*four)/5, l, four)


def logs(b, c, a):
    det = (b[0]-b[1])*(c[1]-c[2]) - (b[1]-b[2])*(c[0]-c[1])
    t = ((a[0]-a[1])*(c[1]-c[2])-(a[1]-a[2])*(c[0]-c[1]))/det
    u = ((b[0]-b[1])*(a[1]-a[2])-(b[1]-b[2])*(a[0]-a[1]))/det
    return float(t), float(u)


def u_power(t, a3, a1, initial=Q(7,4)):
    # 287 is divisible by 7 and 41. The inputs below are positive.
    return (initial*Q(1001,1000))**287 * (a3/(a3+7*t))**164 * (a1/(a1-Q(41,10)*t))**70


def pi_band():
    # Machin identity. Alternating sums through a negative/positive term.
    def atan(z):
        parts = [Q((-1)**j, (2*j+1) * z**(2*j+1)) for j in range(19)]
        return sum(parts[:-1]), sum(parts)
    a,b = atan(5)
    d,e = atan(239)
    return 16*a-4*e, 16*b-4*d


def loss_envelope(j, b, g, dg):
    c = coeff(j)
    tin = []
    a1 = []
    a3 = []
    for signs in product([-1,1], repeat=3):
        coupl = [v+x*w for v,w,x in zip(g,dg,signs)]
        for pi_end in pi_band():
            ac = [4*pi_end/(v*v) for v in coupl]
            a1.append(ac[0])
            a3.append(ac[2])
            _,tv,uv,_ = exact_solve(b,c,ac)
            check(5 > tv > Q(11,30) and uv > 0,"scales")
            tin.append(tv)
    # D log U / dt = -4/(a3+7t) + 1/(a1-4.1t) < 0 across the range.
    t = min(tin) - Q(11,30)
    check(4*min(a1)-max(a3) > Q(117,5)*5, "derivative sign")
    z = u_power(t,max(a3),min(a1))
    n = 10**9
    lo = 0
    hi = n
    check(z < 1, "bracket")
    while lo+1 < hi:
        k = (lo+hi)//2
        if Q(k,n)**287 < z:
            lo=k
        else:
            hi=k
    check(Q(lo,n)**287 < z <= Q(hi,n)**287,"rational enclosure")
    check(z*Q(11,10)**287 < 1, "new box")
    check(hi == [894745230,834511511][j], "upper figures")
    check((z*Q(112,100)**287 > 1)==(j==0), "sensitivity change")
    print("Updated inputs F"+str(j+1), "t min/max",float(min(tin)),float(max(tin)),
          "upper-envelope interval", Q(lo,n), Q(hi,n))


def u_num(t, a3, a1, initial=1.75):
    return initial*1.001*(a3/(a3+7*t))**(4/7)*(a1/(a1-4.1*t))**(10/41)


def mass():
    b = Q(41,10), -Q(19,6), -Q(7)
    a = Q("59.01"), Q("29.59"), Q("8.47")
    wanted = [(Q(386,15), Q(34589,9650), Q(61043,38600), Q(5290291,115800)),
              (Q(220,3), Q(9467,2200), Q(61043,110000), Q(3397513,82500))]
    lower = [Q(".8921983309"),Q(".8323071292")]
    out = []
    for j in (0, 1):
        c = coeff(j)
        ans = exact_solve(b,c,a)
        check(ans == wanted[j], "F1 or F2")
        _,t,u,al = ans
        z = u_power(t-Q(11,30), Q(857,100), Q(5899,100))
        check(lower[j]**287 < z < (lower[j]+Q(1,10**10))**287, "ratio bound")
        check(z*Q(11,10)**287 < 1, "stipulated 10 percent")
        if not j:
            check(z*Q(112,100)**287 < 1 < (Q(".896763")*Q(112,100))**287, "budget")
        out.append((t+u, al))
        print("F"+str(j+1), "t,u,inv", t,u,al, "illustrative MU(GeV)", 91.1876*exp(2*pi*(t+u)))
    check(exact_solve(b,coeff(0,True),a)[:2] == (Q(364,15),Q(128889,36400)), "real")
    ratio = exp(8*pi*(out[0][0]-out[1][0]))*(out[0][1]/out[1][1])**2
    print("matched ratio", ratio, "relative mass multiplier", ratio**.25)
    check(abs(ratio-2806.91451) < .00001, "scaling")
    print("HZ at 10^12",1.194/1.73194, "external lifetime scale factor",800**.25)
    # Full-Standard-Model MZ inputs of Antusch, Hinze and Saad, Eq. (2.4).
    # Uncertainties treated as a rectangle for sensitivity only.
    g = (Q(".461228"),Q(".65096"),Q("1.2123"))
    dg = (Q(".000026"),Q(".00004"),Q(".0046"))
    inv = lambda v: [4*pi/float(i*i) for i in v]
    init = Q("1.630")/Q(".99378")
    oldR = Q("2.48")*Q("101.743")/(Q("57.77")*Q(".48352"))
    check(oldR == Q(78850825,8729047), "old double ratio")
    R = Q("1.54")*Q("5.85042")/(Q("3.06")*Q("2.77713"))*10
    Rmin = Q("1.52")*Q("5.84967")/(Q("3.10")*Q("2.77749"))*10
    check(R>Rmin>oldR, "double ratio ordering")
    # Independent exponential bound with exact rationals.
    term = S = Q(1)
    for i in range(1, 25):
        term *= Q(3,4*i)
        S += term
    E = S + term*Q(3,100)/(1-Q(3,104))
    check(E < Q(17,8), "exp upper bound")
    rho = Rmin/E
    check(rho > Q("4.87797") > (Q("1.37667")/Q(".62333"))**2, "shift floor")
    print("new yb/ytau Rcentral Rmin Rfloor", *map(float,(init,R,Rmin,rho)))
    print("relative correction lower limit", (sqrt(rho)-1)/(sqrt(rho)+1))
    for j in (0,1):
        c = coeff(j)
        loss_envelope(j,b,g,dg)
        ts = []
        for signs in product([-1,1], repeat=3):
            coupl = [v+x*w for v,w,x in zip(g,dg,signs)]
            t,u = logs(b,c,inv(coupl))
            ts.append(t)
        ac = inv(g)
        tc,uc = logs(b,c,ac)
        a1lo = inv([g[0]+dg[0]])[0]
        a3hi = inv([g[2]-dg[2]])[0]
        print("PDG24 input",j+1, "t0 min/central/max", min(ts),tc,max(ts),
              "t+u",tc+uc,"envelope", u_num(min(ts)-11/30,a3hi,a1lo))
    # Benchmark testing the hand estimate received during review.
    ah = inv([sqrt(5/3)*.357254,.651,1.2104])
    th,uh = logs(b,coeff(1),ah)
    print("HZ F2 change in t+u, scale ratio", th+uh-out[1][0],exp(2*pi*(th+uh-out[1][0])))


def pulse():
    Y = (-Q(1,3),)*3+(Q(1,2),)*2
    T = (0,0,0,Q(1,2),-Q(1,2))
    L = (Q(1,3),Q(1,3),-Q(2,3),0,0)
    x1 = tuple(-3*(y+t) for y,t in zip(Y,T))
    x2 = tuple(l-2*y-4*t for l,y,t in zip(L,Y,T))
    check(x1 == (1,1,1,-3,0) and x2 == (1,1,0,-3,1), "directions")
    check(len(set(x1[:3]))==1 and len(set(x2[:3]))>1, "color")
    check(max(map(abs,L))==Q(2,3), "color response to isolated scale")
    dz = Q(1,10000)
    for j,X in enumerate([x1,x2]):
        blocks = X[:3], X[3:]
        check(max(abs(sum(z)/len(z)) for z in blocks)==[Q(3,2),Q(1)][j], "central")
    print("isolated fractional scale error budgets. color, common center", 3*dz/2,2*dz/3)
    complete = [22,24,24,8,12]
    alternative = [2,54,12,10,12]
    diff = [a-b for a,b in zip(alternative,complete)]
    for counts in [complete, alternative]:
        check([sum(x*m**k for m,x in enumerate(counts)) for k in (0,2,4)]==[90,384,4128], 'table moments')
    check([sum(x*m**k for x,m in zip(diff,[0,1,2,3,4])) for k in (0,2,4,6)] == [0,0,0,720], "charge moments")


def line():
    for p in range(1,33):
        for b in range(-p,p+1):
            g = gcd(b,p)
            h = p//g
            # Keep k modulo p. The reduction of u is modulo h.
            fibres = [set() for _ in range(h)]
            for k in range(p):
                for m in [-1,0,1]:
                    u = h*m - (b//g)*k
                    check((u+b//g*k)%h == 0, "Chern reduction")
                    fibres[u%h].add(k)
            check(all(len(z)==g for z in fibres), "residual lifts")
            # Section of the character. U(1) part has exponent 1/h.
            k = next(k for k in range(p) if (1 + b//g*k)%h == 0)
            m = (1 + b//g*k)//h
            check(Q(m) - Q(b*k,p) == Q(1,h), "section endpoints")
            check(next(t for t in range(1,p+1) if (b*t)%p==0)==h,"integrality")
            check(next(t for t in range(1,h*h+1) if (b*b*t)%(p*p)==0)==h*h,"graph period")
    crit = [(k,m) for k,m in product(range(4),range(2)) if 2*m-k==0]
    check(crit==[(0,0),(2,1)],"no unique lift")
    print("period and residue tests passed, p <= 32. Equal u for",crit)


def counts():
    # Table bounds L,U,V_0 are spin-summed. Round them outwards.
    rows = [("8.76901542856","7.50707963793","0.15664506011","1.063859","0.119520"),
            ("8.76295324651","7.51160896776","0.15756699533","1.064633","0.132798")]
    eps=Q(1,10**11)
    for j,row in enumerate(rows):
        L,U,V,a,b=map(Q,row)
        A,B=Q(51,49)*a,Q(51,49)*b
        lo=Q(49,50)*(L-eps)
        hi=Q(51,50)*(A*(U+eps)+B*(V+eps))
        d=lo/(lo+hi)-Q(1,2)
        check(lo-hi > [Q(".095"), Q(".075")][j] and d>0,"power margin")
        n=ceil(6/(d*d))
        check((n-1)*d*d < 6 <= n*d*d,"simple bound")
        check(n == [775958,1231449][j],"count convention")
        print(("comoving","physical")[j],"A B margin probability n",
              float(A),float(B),float(lo-hi),float(Q(1,2)+d),n)
    # The conditional reduction can be checked by expanding three channels.
    for x,y,z in [(2,3,5),(7,5,2),(1,1,0),(0,1,3)]:
        den = x+y+z
        for n in range(1,14):
            total = 0
            for i in range(n+1):
                num = sum(comb(n,i)*comb(n-i,j)*x**i*y**j*z**(n-i-j)
                          for j in range(n-i+1))
                check(num == comb(n,i)*x**i*(y+z)**(n-i), "pooled counts")
                total += num
            check(total == den**n, "normalization")
    # Unconditional means alone do not give conditional calibration.
    # Joint law of pooled counts (+, -): half (8,0), half (0,8).
    law = [(8,0,Q(1,2)),(0,8,Q(1,2))]
    check(sum((x-y)*p for x,y,p in law)==0,"mean null")
    wrong_size=sum(p for x,y,p in law if y==0 and Q(1,2**x)<Q(1,20))
    check(wrong_size==Q(1,2)>Q(1,20),"dependence")
    # A strict mean null can fail the purported 5 percent cutoff as well.
    check(Q(2,5)*8 < Q(3,5)*8 and Q(2,5)>Q(1,20), "strict mean null")


if __name__=="__main__":
    mass()
    pulse()
    line()
    counts()
