"""Outward-rounded checks with python-flint 0.9.0. Run with python -IBO."""
import json
from flint import arb as R, ctx


def check(q, label):
    if not q:
        raise ArithmeticError(label)


def integer_upper(x):
    return int(x.ceil().unique_fmpz())


def show(x):
    check(x.is_finite(), "finite output")
    return x.str(12)


def window(L):
    # T=Delta=1, a=b=1/2. Extra bits pay for alternating residues of size exp(L).
    ctx.prec = 192 + (3*L)//2
    unit = R(1)
    h = R.pi()**2/(2*L)
    n = integer_upper(4*R(L).log()/h)
    sigma = unit/L
    d = unit/2
    eps = (-R(L)).exp()
    # Prefix products of coth(kh/2) give all residues in linear many factors.
    prefix = [unit]
    for i in range(1,2*n):
        prefix.append(prefix[-1]/(i*h/2).tanh())
    grid = [((2*j-1)*h/2).sech() for j in range(1,n+1)]
    residues = [2*x*(-1)**(j-1)*prefix[n-j]*prefix[n+j-1]*((2*j-1)*h/2).tanh()
                for j,x in enumerate(grid,1)]
    if L<=32:
        for i,x in enumerate(grid):
            direct = 2*x
            for j,y in enumerate(grid):
                if j!=i:
                    direct *= (x+y)/(x-y)
            check(direct.overlaps(residues[i]), "prefix residue")
    S0 = sum(grid)
    ctot = sum(abs(c) for c in residues)
    check((sum(residues)-2*S0).contains(0), "zero exponent")
    check(ctot*eps < 2*S0, "coefficient amplification")

    def values(U):
        S = S0*U
        P = U*sum(c*(d*U*t).exp() for c,t in zip(residues,grid))
        check(P>2*S and P.rel_accuracy_bits()>80, "cancellation guard")
        return S,P

    S,P = values(1-sigma)
    upper = (4*S+2*eps*unit.exp()*ctot*(1-sigma))/((1-(-d*sigma).exp())*P)
    # For each v in [0,acosh(L+1)], at least m mesh points lie on each
    # side at ordered distances at most h,2h,...,mh. Thus |B|<=prefix[m]^-2.
    m = n-integer_upper(R(L+1).acosh()/h+unit/2)
    check(m>0, "mesh coverage")
    bound = 1/prefix[m]**2
    S2,P2 = values(1+sigma)
    rho = (1+d*P2)*bound
    V = ((2*S2+d*P2**2)/(2*sigma)).sqrt()
    den1 = (1+V+rho)/2
    den2 = 2*rho/eps
    # Sum of positive bounds is a safe upper bound for max. For the
    # leading term it loses at most a factor two.
    lower = 1/(den1+den2)
    check(0<lower and lower<upper, "mass bounds")
    if L>=128:
        check(upper<1, "nonvacuous upper bound")
    lead = 2*(R(L)/R.pi()).sqrt()
    return dict(L=L,n=n,precision=ctx.prec,lower=show(lower),upper=show(upper),
                minus_log_upper=show(-upper.log()),leading=show(lead),
                minus_log_lower=show(-lower.log()),mesh_tail_factor=show(bound/eps))


def strip(ell, mass_R, k=4096):
    ctx.prec = 160
    width = (k+1)*ell-2
    q = R.pi()/(2*(width+1))
    theta = (1+((R(mass_R)/ell)**2+12*q.sin()**2)/2).acosh()
    corr = (ell*theta).sinh()/((2*ell-1)*theta).sinh()
    loss = 81-(3-R(2)/k)**4
    margin = (1-2*corr)**4-loss
    ok = corr < R(1)/2 and margin > 0
    check(ok == (mass_R==2), "Gaussian calibration")
    return dict(ell=ell,mass_R=mass_R,rho=show(corr),formal_margin=show(margin),
                satisfies_condition=ok)


def su2(n):
    # Spatial size and gauge coupling both one. beta = 4 n^2.
    ctx.prec=180
    z = R(4*n*n)
    # In flint arb.bessel_i(nu) uses the receiver as the argument.
    r = z.bessel_i(2)/z.bessel_i(1)
    check(0<r and r<1,"Bessel ratio")
    energy = -n*n*r.log()
    check(energy>R(3)/8 and energy-R(3)/8 < R(1)/(n*n), "finite energies")
    return dict(n=n,physical=show(energy),wrong_single_link=show(energy/n))


if __name__ == "__main__":
    results = dict(window=[window(l) for l in [8,16,32,64,128,256,512,1024]],
                   gaussian=[strip(ell,m) for ell in [8,4096,1048576] for m in [0,2]],
                   su2=[su2(n) for n in [2,4,16,128,1024]])
    print(json.dumps(results,indent=2))
