"""Finite history tests. Python 3.10+, no modules outside the standard library."""
import sys
from pathlib import Path
from functools import lru_cache


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def primitive(d, mask):
    # x^d = 1 + sum tap_i x^(d-1-i). Test x in the quotient
    # independently of the state walk. Maximal order exhausts nonzero residues.
    poly = 1 + (1 << d) + sum(1 << (d - i - 1) for i in range(d-1) if mask >> i & 1)
    q = 1
    for k in range(1, 1 << d):
        q <<= 1
        if q >> d:
            q ^= poly
        if q == 1:
            return k == (1 << d)-1
    return False


def cycles(d, f):
    n = 1 << d
    trans = [2*y + bit for y, bit in enumerate(f)]
    trans += [z ^ 1 for z in trans]
    left = set(range(n))
    while left:
        x = x0 = min(left)
        orbit = []
        while x in left:
            left.remove(x)
            orbit.append(x)
            x = trans[x]
        need(x == x0, 'permutation')
        yield orbit


def missing(s):
    points = set(s)
    return sum((x ^ 1) not in points for x in points)


def check_tap(d, mask):
    n = 1 << d
    f = [(mask & y).bit_count() % 2 for y in range(n//2)]
    zero, a = cycles(d, f)
    need(zero == [0] and len(a) == n-1 and missing(a) == 1, 'nonzero')
    for width in range(1, d+1):
        cells = 1 << width
        hist = [0]*cells
        for x in a:
            hist[x % cells] += 1
        need(sum(abs(cells*c-(n-1)) for c in hist) == 2*(cells-1), 'TV')
    f[0] ^= 1
    b, = cycles(d, f)
    need(b == [0] + a and missing(b) == 0, 'splice')
    if (d, mask) == (3, 2):
        need(b == [0, 1, 2, 5, 3, 7, 6, 4], 'R8 low factor')
    return [1, d, mask, len(a), missing(a), len(b), missing(b)]


@lru_cache(None)
def test_rows():
    rows = []
    for d in range(3, 13):
        for mask in range(1 << (d-1)):
            if primitive(d, mask):
                rows.append(check_tap(d, mask))
    need([1, 3, 2, 7, 1, 8, 0] in rows, 'low factor row')
    for d in (3, 4, 5):
        n = 2**d
        h = n//2
        total = exact = near = longest_proper = 0
        for table in range(1 << h):
            f = [table >> i & 1 for i in range(h)]
            for s in cycles(d, f):
                fail = missing(s)
                need((fail == 0) == (len(s) == n), 'closure')
                if not fail:
                    need(sum(f) % 2 == 1, 'degree')
                total += 1
                exact += not fail
                near += fail == 1
                longest_proper += len(s) == n-1
        rows.append([2, d, 1 << h, total, exact, near, longest_proper])
    return rows


def raw():
    return iter(test_rows())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('STREAM ')]
    need(rows==list(raw()) and len(rows)==481,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['STREAM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 481 exact rows')

if __name__ == '__main__':
    replay()
    print('PASS 478 primitive taps + 3 complete censuses', test_rows()[-3:])
