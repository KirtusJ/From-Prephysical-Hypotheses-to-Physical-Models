"""Enclose the limiting phase guard and four-/five-tick slopes directly from paths."""
from fractions import Fraction as Q
from flint import arb, arb_series, ctx
from exponent_band import ball, point, profiles

if not __debug__:
    raise RuntimeError("Enable assertions")


def leading(x):
    return x[0] if isinstance(x, arb_series) else x


def square_log(x):
    """x^2 log|x| extended at zero, also on intervals crossing it."""
    if leading(x) > 0:
        return x*x*x.log()
    if leading(x) < 0:
        return x*x*(-x).log()
    assert isinstance(x, arb)
    h = abs(x).upper()
    if h == 0:
        return arb(0)
    if h <= 1:
        return (-h).union(arb(0))  # t |log t| <= 1/e
    return arb(-1).union(h*h*h.log())


def phase(v):
    k = v*v
    return 2*k*(k-1)*v.log()-4*k*arb(2).log()-square_log(1-k)


def slope(v, ticks, reciprocal):
    k, logv = v*v, v.log()
    d = phase(v)
    total = 0
    for l, a, b, c in profiles(ticks, reciprocal):
        q = a-b*k+c*k*k
        incoherent = a+b*k*k+c*k**4
        geom = a*b+b*c*k*k-4*a*c*k
        rate = l*(q*q-incoherent)-2*b*k*k-4*c*k**4
        total += k**l*(square_log(q)+geom*d+rate*logv)
    return total/(1+k)**ticks


def cover(lo, hi, test):
    pending = [(lo, hi, 0)]
    leaves = 0
    while pending:
        a, b, depth = pending.pop()
        if test(ball(a, b)):
            leaves += 1
            continue
        if depth >= 55:
            raise ArithmeticError((a,b))
        mid = (a+b)/2
        pending.extend(((a,mid,depth+1),(mid,b,depth+1)))
    return leaves


def sign(x):
    return 1 if x > 0 else -1 if x < 0 else 0


def one_root(function, lo, hi):
    lo, hi = Q(lo), Q(hi)
    s = sign(function(point(lo)))
    assert s and sign(function(point(hi))) == -s
    linear = arb_series([ball(lo,hi), 1], prec=2)
    assert sign(function(linear)[1]) == -s
    for _ in range(50):
        mid = (lo+hi)/2
        sm = sign(function(point(mid)))
        assert sm
        if sm == s:
            lo = mid
        else:
            hi = mid
    return ball(lo,hi)


def close(actual, center, radius):
    expected, tolerance = point(Q(center)), point(Q(radius))
    assert abs(actual-expected) < tolerance, (actual, center)


def direct_walk_replay():
    """Numerical representation check from both sharp starts, outside the proof."""
    from mpmath import mp
    with mp.workdps(65):
        for side, hint, target in [(1, ".3182", ".11916657"), (-1, "1.4264", ".26889576")]:
            eps = side*mp.mpf("1e-8")
            p = 2+eps

            def terminal(u, ticks, start):
                s, k = u**p, u*u
                base = 1+s*(s-(2**p-2))
                cosine = (base**(2/p)-1-k*k)/(2*k)
                assert -1 < cosine < 1
                phase = mp.mpc(cosine,mp.sqrt(1-cosine**2))
                scale = (1+s)**(-1/p)
                coin = ((scale*u,scale),(scale,scale*u*phase))
                state = {(0,start):1}
                for _ in range(ticks):
                    later = {}
                    for (site,rail), amplitude in state.items():
                        for out,step in enumerate((1,-1)):
                            key = (site+step,out)
                            later[key] = later.get(key,0)+coin[out][rail]*amplitude
                    state = later
                return sum(abs(a)**p for a in state.values())

            initial = mp.mpf(hint)
            root = mp.findroot(lambda u: (terminal(u,4,0)-1)/eps,
                               (initial, initial+mp.mpf("0.00001")))
            for start in (0,1):
                assert abs(terminal(root,4,start)-1) < mp.mpf("1e-53")
                value = (terminal(root,5,start)-1)/abs(eps)
                assert abs(value-mp.mpf(target)) < mp.mpf("1e-7")
            print("Physical walk, both starts, p =",mp.nstr(p,12),"scaled excess",mp.nstr(value,14))


def run():
    cutoff = Q(1,32)
    for reciprocal, left, right, u0, d0, fifth0 in [
        (False, ".31819", ".31822", ".318204370570", ".01389981", ".11916657"),
        (True, ".70107", ".70111", "1.426370904913", "-4.18229678", "-.26889576"),
    ]:
        def fourth(v):
            return slope(v,4,reciprocal)
        lo, hi = Q(left), Q(right)
        k_box = ball(lo, hi)**2
        bases = [(1-k_box)**2]
        for ticks in (4,5):
            bases.extend((a-b*k_box+c*k_box**2)**2 for _,a,b,c in profiles(ticks, reciprocal))
        assert all(base > 0 for base in bases)
        print("Positive phase and bin bases on closed bracket", left, right,
              "lower bound", min(base.lower() for base in bases))
        boxes = cover(cutoff,lo,lambda v: sign(fourth(v))) + cover(hi,Q(1),lambda v: sign(fourth(v)))
        v = one_root(fourth,lo,hi)
        u = 1/v if reciprocal else v
        d, fifth = phase(u), slope(v,5,reciprocal)
        close(u,u0,"0.000000000001")
        close(d,d0,"0.00000001")
        close(fifth,fifth0,"0.00000001")
        print("reciprocal",reciprocal,"compact leaves",boxes,"u",u,"D",d,"G5",fifth)
    lo, hi = Q(".33566"), Q(".33569")
    assert cover(cutoff,lo,lambda v: phase(v)>0)
    assert cover(hi,Q(1),lambda v: phase(v)<0)
    r = one_root(phase,lo,hi)
    print("D roots",r,1/r)
    # At each exact D-root the first derivative is zero. Check the next term.
    p = arb_series([2,1],prec=3)
    for u,center in [(r,"0.1231183181"),(1/r,"9.6975855218")]:
        s = (p*u.log()).exp()
        base = (1+s)**2-(p*arb(2).log()).exp()*s
        delta = (2*base.log()/p).exp()-(1-u*u)**2
        close(delta[2],center,"1e-9")
        print("Phase opening at D-zero, eps^2 coefficient",delta[2])
    return r

if __name__ == "__main__":
    ctx.prec = 160
    run()
    direct_walk_replay()
