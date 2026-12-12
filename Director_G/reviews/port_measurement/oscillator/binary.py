"""Half-transmission binary witness. No data files, fit or stochastic search."""
import json
import math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb, ctx
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import eval_hermite, erf
from scipy.stats import binom


def check(ok, name):
    if not ok:
        raise RuntimeError(name)


def moments():
    # g(p)=exp(-p^2)/sqrt(pi). I omits the common 1/sqrt(2*pi).
    m = [F(1), F(0)]
    I = [F(0), F(1)]
    for n in range(2, 7):
        m.append((n-1)*m[n-2]/2)
        I.append(F((n-1), 2)*I[n-2] + m[n-1]/2**((n-1)//2))
    c = [3, 4, 4, 1]
    def inner(v):
        return sum(x*y*v[i+j] for i, x in enumerate(c) for j, y in enumerate(c))
    norm = inner(m)
    A = inner(I)/norm
    B = sum(x*m[i] for i, x in enumerate(c))**2/norm
    check((norm, A, B) == (F(391, 8), F(744, 391), F(200, 391)), 'moments')
    return A, B


def optical():
    # Independent number-basis propagation. Absorb momentum phases i^n
    # in both modes. Only total occupations 0..3 occur.
    a = np.diag(np.sqrt(np.arange(1, 4)), 1)
    gen = np.kron(a, a.T) - np.kron(a.T, a)
    beam = expm(math.pi/4*gen)
    vec = np.array([10*math.sqrt(2), 11, 8, math.sqrt(6)]) / math.sqrt(391)
    out = (beam @ np.kron(vec, [1, 0, 0, 0])).reshape(4, 4)
    rho = out @ out.T
    check(abs(np.trace(rho)-1) < 1e-14 and np.linalg.eigvalsh(rho).min() > -1e-14, 'state')
    check(max(abs(out[i, j]) for i, j in np.ndindex(4, 4) if i+j > 3) < 1e-14, 'support')
    B = np.trace(rho @ np.diag([1, -1, 1, -1]))
    den = np.sqrt([1, 2, 8, 48])
    def dens(p):
        h = eval_hermite(np.arange(4), p)/den
        return math.exp(-p*p)/math.sqrt(math.pi) * (h @ rho @ h)
    def mean(bias):
        return 2*quad(dens, -bias, np.inf, epsabs=1e-13, epsrel=1e-13)[0]-1
    return mean, float(B)


def run():
    ctx.prec = 160
    a, b = moments()
    pi = arb.pi()
    t = arb(3)/2
    A = arb(a.numerator)/a.denominator/(2*pi).sqrt()
    B = arb(b.numerator)/b.denominator
    W = t*A+B
    x = t/pi.sqrt()
    G = (-x*x).exp()+t*x.erf()
    Q = t/t.tanh()
    check(G < arb('1.64155') and W > arb('1.65017') and W < Q, 'gap')
    mean, parity = optical()
    check(abs(mean(0)-float(A)) < 2e-13 and abs(parity-float(B)) < 2e-13, 'optical')
    r = dict(A=A, B=B, G=G, Q=Q, W=W, gap=W-G, min_setting_distance=(W-G)/2,
             input_energy='267/391', mean_from_beam=mean(0), parity_from_beam=parity)
    # The sharp common-half extremizer, normalized in the uniform coordinate.
    L = float(Q)
    f = lambda u: math.sqrt(L**2-2.25)/(L-1.5*u)
    def E(h):
        return quad(h, -1, 1, epsabs=1e-13, epsrel=1e-13)[0]/2
    check(abs(E(lambda u:f(u)**2)-1) < 1e-13, 'extremizer norm')
    extreme = 1.5*E(lambda u:u*f(u)**2)+E(f)**2
    check(abs(extreme-L) < 1e-13, 'extremizer value')
    r['extremizer_quad'] = extreme
    # Coherent countermodel. Reversal suppresses fixed offsets. A response
    # that learns the reversal can restore the exact counterfeit.
    z = (-B.log()).sqrt()
    shift = A.erfinv()-z
    check(shift > 0 and (z+shift).erf().overlaps(A) and (-z*z).exp().overlaps(B), 'mimic')
    Aflip = ((z+shift).erf()+(z-shift).erf())/2
    check(t*Aflip+B < G and t*(z+shift).erf()+B > G, 'reversal')
    r.update(coherent_P=z, coherent_offset=shift, half_gaussian_offset_floor=shift/arb(2).sqrt(),
             mimic_after_randomization=t*Aflip+B, leaked_flag_mimic=t*(z+shift).erf()+B)
    r['reversed_cubic'] = {}
    for d in (0, .01, .05, .10, .15, .20):
        r['reversed_cubic'][str(d)] = 1.5*(mean(d)+mean(-d))/2+parity
    check(r['reversed_cubic']['0.05'] > float(G) > r['reversed_cubic']['0.2'], 'power loss')
    # A vacuum with a flag-aware detector gives a perfect 2.5.
    check(t+1 > Q, 'leaky vacuum')
    # Positive bit test. One-sided Ville threshold and fixed-horizon power.
    p0, q = arb(82831)/100000, arb(83)/100
    check((1+G/(1+t))/2 < p0 < q < (1+W/(1+t))/2, 'bit design')
    N, K = 2000000, 1658892
    def logwealth(k):
        return k*(q/p0).log() + (N-k)*((1-q)/(1-p0)).log()
    check(logwealth(K-1) < arb(1000).log() < logwealth(K), 'threshold')
    r['plan'] = dict(N=N, K=K, log_before=logwealth(K-1), log_at=logwealth(K),
                     iid_power_at_q=binom.sf(K-1, N, .83), iid_tail_at_p0=binom.sf(K-1, N, .82831))
    Path('binary.json').write_text(json.dumps(r, default=str, indent=2)+'\n', encoding='utf8')
    print('PASS', W, r['reversed_cubic'], r['plan'])


if __name__ == '__main__':
    run()
