"""Shared helpers for the challenger programs (lines 29..214 of revised.tex).

Conventions taken from the paper (section Givens, paragraph Histories):
  history h=(a_1..a_t), a_0=+1, x_0=0, x_s=x_{s-1}+a_s, end vertex (x_t,a_t);
  sigma(h)=(-1)^{#{s>=1: a_{s-1}=a_s=-1}};
  visit vector n_h(y)=#{s in 0..t-1: x_s=y};
  tag: each write W(j,f) in W_s adds f(x_s,a_s) e_j  (s=0..t).
Exact arithmetic only: integers, Fractions, Laurent polynomials stored as
dict {exponent tuple: int}.
"""
import itertools
import os
import sys


def open_new(path):
    """Open an output file; refuse to overwrite."""
    if os.path.exists(path):
        sys.stderr.write("REFUSE: output file exists: %s\n" % path)
        sys.exit(2)
    return open(path, "x")


def histories(t):
    return list(itertools.product((+1, -1), repeat=t))


def xs(h):
    out = [0]
    for a in h:
        out.append(out[-1] + a)
    return out


def sigma(h):
    prev = +1
    k = 0
    for a in h:
        if prev == -1 and a == -1:
            k += 1
        prev = a
    return -1 if k % 2 else 1


def sites(t):
    return list(range(-t, t + 1))


def visit(h, t):
    x = xs(h)
    S = sites(t)
    v = [0] * len(S)
    for s in range(0, t):
        v[x[s] + t] += 1
    return tuple(v)


def end_vertex(h):
    return (sum(h), h[-1])


def tag(h, reg, b):
    """reg: list of (s, j, f) with f a dict {(x,a): 0/1} (missing -> 0).
    At s=0 the vertex is (0,+1)."""
    x = xs(h)
    aa = (+1,) + tuple(h)
    c = [0] * b
    for (s, j, f) in reg:
        c[j] ^= f.get((x[s], aa[s]), 0)
    return tuple(c)


def vsub(u, v):
    return tuple(p - q for p, q in zip(u, v))


def vneg(u):
    return tuple(-p for p in u)


def canon(d):
    """Representative of {d,-d}: the lexicographically larger of d and -d."""
    nd = vneg(d)
    return d if d >= nd else nd


def canon_other(d):
    """The other convention: the lexicographically smaller of d and -d."""
    nd = vneg(d)
    return d if d <= nd else nd


# ---- Laurent polynomials in z_y, y in sites(t): dict {exp tuple: int}
def padd(p, q, k=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + k * c
        if r[e] == 0:
            del r[e]
    return r


def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(i + j for i, j in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
    return {e: c for e, c in r.items() if c != 0}


def pconj(p):
    """z_y -> 1/z_y (complex conjugation on the torus; coefficients are integers)."""
    return {vneg(e): c for e, c in p.items()}


def simulate(t, reg, b):
    """Direct simulation of W_0,U_V,W_1,...,U_V,W_t from |0,+,0>, U_V=S H M_V.
    Returns {(x,a,c): Laurent poly}, amplitudes times 2^{t/2}."""
    n = 2 * t + 1
    zero = tuple([0] * n)
    by_s = {}
    for (s, j, f) in reg:
        by_s.setdefault(s, []).append((j, f))

    def write(state, s):
        out = {}
        for (x, a, c), p in state.items():
            cc = list(c)
            for (j, f) in by_s.get(s, []):
                cc[j] ^= f.get((x, a), 0)
            key = (x, a, tuple(cc))
            out[key] = padd(out.get(key, {}), p)
        return out

    state = {(0, +1, tuple([0] * b)): {zero: 1}}
    state = write(state, 0)
    for s in range(1, t + 1):
        new = {}
        for (x, a, c), p in state.items():
            # M_V: multiply by z_x
            q = {}
            for e, co in p.items():
                e2 = list(e)
                e2[x + t] += 1
                q[tuple(e2)] = co
            # H then S: |x,+> -> |x+1,+> + |x-1,->;  |x,-> -> |x+1,+> - |x-1,->
            for a2 in (+1, -1):
                sgn = -1 if (a == -1 and a2 == -1) else 1
                key = (x + a2, a2, c)
                new[key] = padd(new.get(key, {}), q, sgn)
        state = write({k: v for k, v in new.items() if v}, s)
    return state
