"""First-return renewal in integer cyclic group rings, plus cycle and rank tests."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from cmath import exp, pi
from pathlib import Path
import sys

MOD = 1000003


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def shifted(v, i):
    return v[-i:] + v[:-i]


def reduce20(coeff):
    # z^10 = -1 and z^8 = z^6-z^4+z^2-1.
    a = [coeff[j]-coeff[j+10] for j in range(10)]
    for j in (9, 8):
        for i, sign in enumerate((-1, 1, -1, 1)):
            a[j-8+2*i] += sign*a[j]
    return a[:8]


@cache
def raw():
    rows = []
    for p in (7, 11, 19, 23, 31, 43, 47, 59, 20):
        S = [0, 2, 3, 9] if p == 20 else sorted({i*i % p for i in range(1, p)})
        d = len(S)
        # u_t = sum z^(jt) / d. Keep numerator of first return f_t at scale d^t.
        F = [None]
        prob = [1] + [0]*(p-1)
        for t in range(1, p):
            modes = [(t*j) % p for j in S]
            free = [modes.count(i) for i in range(p)]
            direct = [sum(x*y for x, y in zip(free, shifted(free, i))) for i in range(p)]
            if p == 20:
                e = 5 - 5*int(t % 5 == 0) - 4*int(t % 4 == 0)
                need(reduce20(direct) == [e] + [0]*7, 'single read')
            else:
                e = (p+1)//4
                need(all(direct[0]-a == e for a in direct[1:]), 'difference set')
            f = [x*d**(t-1) for x in free]
            for k in range(1, t):
                for j in S:
                    v = shifted(F[k], (t-k)*j % p)
                    mult = d**(t-1-k)
                    f = [x-mult*y for x, y in zip(f, v)]
            F.append(f)
            prob = [d*d*x-sum(a*b for a, b in zip(f, shifted(f, i)))
                    for i, x in enumerate(prob)]
            if p == 20:
                coeff = reduce20(prob)
            else:
                need(len(set(prob[1:])) == 1, 'rational survival')
                coeff = [prob[0]-prob[1]]
            rows.append([p, d, t, e, d*d] + [a*d % MOD for a in coeff]
                        + [pow(d, 2*t+1, MOD)])
        if p == 20:
            need(coeff == [2524471146141610671875] + [0]*7, 'exact probability')
            need(19*coeff[0] < 3*d**(2*t), 'capacity')
            approx = sum(x*exp(2j*pi*k/20) for k, x in enumerate(coeff))/d**(2*t)
            need(abs(approx.imag) < 1e-12 and 0 <= approx.real <= 3/19, 'expiry')
            v = [0.5] * d
            for _ in range(t):
                v = [a*exp(2j*pi*j/p) for a,j in zip(v,S)]
                mean = sum(v)/d
                v = [a-mean for a in v]
            need(abs(sum(abs(a)**2 for a in v)-approx) < 1e-13, 'dense')
            print('19 yes outcomes', approx.real, 'exact numerator', coeff, 'over', d**(2*t))
    return rows


def lower():
    n = 0
    for k in range(1, 6):
        for cycles in combinations(range(1, 16), k):
            if sum(cycles) > 15:
                continue
            need(any(all(i % a == 0 or j % a == 0 for a in cycles)
                     for i, j in combinations_with_replacement(range(1, 20), 2)), 'two times')
            n += 1
    need(all(sum(t % j == 0 for j in (4, 5, 7)) <= 1 for t in range(1, 20)), 'mixture')
    need(9*(20-6) > 6*19, 'second Welch bound')
    print('two-time covers', n)


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('FLAG ')]
    need(rows==list(raw()) and len(rows)==251,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['FLAG '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 251 exact rows')


if __name__ == '__main__':
    lower()
    replay()
    print('PASS 251 modular rows against integer renewal, 4 corruptions rejected')
