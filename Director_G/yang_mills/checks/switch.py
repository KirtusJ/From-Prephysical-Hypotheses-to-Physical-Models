"""Compute the switching bound without differencing gradients or dividing by a rare weight."""
import json
import math
from scipy.integrate import quad
from scipy.special import expit, logsumexp
import numpy as np


def require(ok, name):
    if not ok:
        raise RuntimeError(name)


def component(gamma, coords):
    x = np.array(coords, dtype=float)
    # symmetric conjugation by the stationary distribution is unnecessary for
    # 2 or 3 states. Work from the row-stochastic matrix in log coordinates.
    base = np.where(x == 1, 0., -float(gamma))
    logT = base[None,:] - gamma * (x[None,:] - x[:,None])**2
    row = logsumexp(logT, axis=1)
    K = np.exp(logT - row[:,None])
    require(np.max(abs(K.sum(axis=1)-1)) < 3e-12, "row mass")
    logpi = base+row
    p = math.exp(logpi[0] - logsumexp(logpi))
    eig = np.linalg.eigvals(K)
    require(max(abs(eig.imag)) < 5e-11 and abs(max(eig.real)-1)<3e-12, "spectrum")
    r = sorted(eig.real)[-2]
    mid = (K[0,0]-p)/(1-p)

    def F(u):
        # Draw Z | X=0,Y=j. Evaluate the independent formula using log odds.
        scale = math.sqrt(u*(1-u)/(2*gamma))
        ans = 0.
        for j, mass in zip(x,K[0]):
            def integrand(v):
                z = u*j + scale*v
                a = gamma*(1 + (2*z-1)/u)
                if len(coords) == 3:
                    a = np.logaddexp(a, gamma*(z-.25)/u)
                return expit(-a)*math.exp(-v*v/2)/math.sqrt(2*math.pi)
            peaks = [0., ((1-u)/2-u*j)/scale, (.25-u*j)/scale]
            val, err = quad(integrand,-12,12,points=[c for c in peaks if -12<c<12],
                            epsabs=2e-13,epsrel=2e-13,limit=180)
            require(err<1e-10, "quadrature estimate")
            ans += mass*val
        return (ans-p)/(1-p)

    star = F(7/24)
    require(1 + 1e-11 >= star >= mid-1e-11 > 0, "monotonicity")
    require(abs(mid-F(.5)) < 2e-11, "midpoint posterior vs transition")
    return float(r), mid, star


def row(gamma):
    r1, m1, a = component(gamma,[0,1])
    r2, m2, b = component(gamma,[0,.5,1])
    rate = -math.log(max(r1,r2))
    switch = -math.log(a)+math.log(b/m2)
    require(-1e-11<switch, "lower endpoint")
    return dict(gamma=gamma, **{k:float(format(x,".9g")) for k,x in
          [("rate",rate),("switched_upper",switch),("A_star",a),("B_star",b),
           ("A_mid",m1),("B_mid",m2)]})


if __name__ == '__main__':
    table = [row(g) for g in (8,32,128,256,512,768,1024)]
    require(table[-1]['rate']>.69 and table[-1]['switched_upper']<.001, "effect size")
    print(json.dumps(table,indent=2))
