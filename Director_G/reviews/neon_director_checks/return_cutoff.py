"""Exact positive free-return cutoff after a first-tick mark, for Z6's n=4 class."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from pathlib import Path
import re

import numpy as np

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def carriers():
    roots = (1, -1, 1j, -1j)
    # Roots of unity are used only to lay out the 2x2 blocks.
    blocks = np.array([[[a,b], [c,-c*a.conjugate()*b]]
                       for a,b,c in product(roots, repeat=3)])
    first, second = np.repeat(blocks, 64, axis=0), np.tile(blocks, (64,1,1))
    for partner in (1,2,3):
        rows = (0, partner)
        rest = sorted(set(range(4))-set(rows))
        for cols in combinations(range(4), 2):
            other = sorted(set(range(4))-set(cols))
            batch = np.zeros((4096,4,4), dtype=complex)
            for i,j in product(range(2), repeat=2):
                batch[:,rows[i],cols[j]] = first[:,i,j]
                batch[:,rest[i],other[j]] = second[:,i,j]
            yield batch.real.astype(np.int64), batch.imag.astype(np.int64)


def times():
    histogram = np.zeros(6, dtype=np.int64)
    signatures = Counter()
    for ar, ai in carriers():
        assert np.all(ar.transpose(0,2,1)@ar + ai.transpose(0,2,1)@ai == 2*np.eye(4))
        assert np.all(ar.transpose(0,2,1)@ai == ai.transpose(0,2,1)@ar)
        support = np.argsort((ar == 0) & (ai == 0), axis=1, kind='stable')
        ids, x = np.arange(len(ar))[:,None], np.arange(4)[None,:]
        a, b = support[:,0,:], support[:,1,:]
        u, v = ar[ids,a,x], ai[ids,a,x]
        w, y = ar[ids,b,x], ai[ids,b,x]
        source_re, source_im = u*w+v*y, v*w-u*y
        pr, pi = ar, ai
        old_re, old_im = np.zeros_like(u), np.zeros_like(v)
        detected = np.zeros_like(u, dtype=bool)
        signature = []
        for t in range(1,6):
            u, v = pr[ids,x,a], pi[ids,x,a]
            w, y = pr[ids,x,b], pi[ids,x,b]
            re, im = u*w+v*y, v*w-u*y
            re, im = re*source_re-im*source_im, im*source_re+re*source_im
            signature.extend((re * 2**(5-t), im * 2**(5-t)))
            # A real nonzero coefficient already forces g=1 in the unit disk.
            # Two real-linearly independent coefficients do the same.
            sufficient = ((im == 0) & (re != 0)) | (re*old_im != im*old_re)
            histogram[t] += np.count_nonzero(sufficient & ~detected)
            detected |= sufficient
            first = (old_re == 0) & (old_im == 0)
            old_re, old_im = np.where(first,re,old_re), np.where(first,im,old_im)
            pr, pi = pr@ar-pi@ai, pi@ar+pr@ai
        assert np.all(detected)
        values, counts = np.unique(np.stack(signature, axis=-1).reshape(-1,10),
                                   axis=0, return_counts=True)
        signatures.update({tuple(map(int, row)): int(n) for row,n in zip(values, counts)})
    return list(map(int,histogram)), signatures


def sensitivity(seq):
    pairs = list(zip(seq[::2],seq[1::2]))
    horizontal = [Fraction(abs(a)) for a,b in pairs if not b]
    crossing = [Fraction(abs(a*d-c*b), abs(b)+abs(d))
                for (a,b),(c,d) in combinations(pairs,2) if b and d]
    return max(horizontal+crossing+[Fraction(0)])/32


def copy_witness():
    from sympy import I, Matrix, Rational
    A = Matrix([[1,0,1,0],[1,0,-1,0],[0,I,0,1],[0,-I,0,1]])
    for t in range(6):
        p,q = (A**t)[0,0], (A**t)[0,1]
        plain = ((p+q)*(p+q).conjugate()).expand()/2**(t+1)
        copied = (p*p.conjugate()+q*q.conjugate()).expand()/2**(t+1)
        if t < 5:
            assert plain == copied
        else:
            assert (plain,copied) == (Rational(1,16), Rational(3,16))


if __name__ == '__main__':
    counts, signatures = times()
    print({t:n for t,n in enumerate(counts) if n})
    assert counts[1:] == [49152,122880,61440,36864,24576]
    assert sum(counts) == sum(signatures.values()) == 73728*4
    assert len(signatures) == 42
    table = Path(__file__).with_name("FiveTickReturn.lean").read_text(encoding="utf-8")
    weighted = set()
    for row in re.findall(r"^  \(\[(.*?)\], ⟨", table, re.MULTILINE):
        coefficients = re.findall(r"\((-?\d+), (-?\d+)\)", row)
        assert len(coefficients) == 5
        weighted.add(tuple(int(value)*2**(4-i) for i,pair in enumerate(coefficients)
                           for value in pair))
    assert weighted == set(signatures)
    sharp = min(map(sensitivity, signatures))
    copies = min(Fraction(max(map(abs,s[::2])),32) for s in signatures)
    assert sharp == Fraction(1,12)
    assert copies == Fraction(1,8)
    print("Uniform coefficient", sharp, "orthogonal-copy floor", copies)
    copy_witness()
