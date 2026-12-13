"""Rebuild integer-line experiments with a bit-parallel ring and verify the serial data."""
from functools import cache
from pathlib import Path
import sys


def need(ok, message):
    if not ok:
        raise ValueError(message)


def history(k, p, q, off):
    # Generous ring. No periodic image can enter the tested spacetime window.
    c = 11*k+20
    n = 2*c+1
    mask = (1 << n)-1
    prev, curr = 0, (1 << (c+p)) | (q << (c+4*k+off))
    rows = [prev, curr]
    for _ in range(1, 6*k-1):
        l = ((curr << 1) & mask) | (curr >> (n-1))
        r = (curr >> 1) | ((curr & 1) << (n-1))
        prev, curr = curr, prev ^ curr ^ (l | r)
        rows.append(curr)
    return c, rows


def crop(v, c, n):
    return (v >> (c-n)) & ((1 << (2*n+1))-1)


def profile(k, p, q, t, i):
    x = min(i-p, 4*k-i) if q else i-p
    if q and t+2*x >= 6*k-2*p:
        return t % 2
    d = abs(x)
    if t <= d:
        return 0
    word = '111010' if not d else '100100' if d % 2 else '111100'
    return int(word[(t-d-1) % 6])


def read(a, b):
    # List stencil on two rows, discarding boundaries at each step.
    prev = [(a >> i) & 1 for i in range(21)]
    curr = [(b >> i) & 1 for i in range(19)]
    while len(curr) > 1:
        prev, curr = curr, [prev[j+1] ^ curr[j] ^ int(curr[j-1]+curr[j+1] > 0)
                            for j in range(1,len(curr)-1)]
    return curr[0]


def audit(k):
    s = 6*k-12
    cut = {}
    for p in (-3,3):
        for q in (0,1):
            c, v = history(k, p, q, 0)
            need([crop(v[t], c, 2) for t in (0,1)] == [0,0], 'initial')
            for t in range(s+2):
                # Through the entire retention interval across the receiving patch.
                need(all((v[t] >> (c+i)) & 1 == profile(k,p,q,t,i)
                         for i in range(-10,11)), 'profile')
                if 6 <= t <= s+1:
                    need(crop(v[t],c,2) == crop(v[6+(t-6)%6],c,2), 'cycle')
            pair = (crop(v[s],c,10),crop(v[s+1],c,9))
            cut[p,q] = pair
            need(read(*pair) == (v[s+10] >> c & 1) == 1-int(p==3)*q, 'output')
    for q in (0,1):
        for d in (0,1):
            r = 10-d
            mask = (1 << (r-2+d)) | (1 << (r+2-d))
            need(cut[-3,q][d] ^ cut[3,q][d] == mask, 'difference')
    for donor in (-3,3):
        for host in (-3,3):
            for donor_q in (0,1):
                for host_q in (0,1):
                    joined = []
                    for d in (0,1):
                        reg = 31 << (8-d)
                        x = cut[donor,donor_q][d]
                        y = cut[host,host_q][d]
                        need((cut[host,0][d]^cut[host,1][d]) >> (16-d) > 0, 'no query')
                        need((cut[host,0][d]^cut[host,1][d]) % (1 << (16-d)) == 0, 'early mix')
                        joined.append((x & reg) | (y & ~reg))
                    need(tuple(joined)==cut[donor,host_q], 'unreachable splice')
                    need(read(*joined) == 1-int(donor==3)*host_q, 'joint encoding')


@cache
def raw():
    data = []
    for k in [*range(8,20),24,32,64]:
        audit(k)
        s = 6*k-12
        for off in (-1,0,1):
            for p in (-3,3):
                for q in (0,1):
                    c, w = history(k,p,q,off)
                    mid = [w[t] >> c & 1 for t in range(s+9,s+12)]
                    if off:
                        need(mid[1]==1, 'unscheduled')
                    data.append([k,off,p,q,crop(w[3],c,2),crop(w[4],c,2),
                                 crop(w[s],c,10),crop(w[s+1],c,9),*mid])
    return data


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('WAKE ')]
    need(rows==list(raw()) and len(rows)==180,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['WAKE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 180 exact rows')

if __name__ == '__main__':
    replay()
    for k in (9,21,51,137,255,512):
        audit(k)
    print('PASS delay, local factorization, swaps and adverse probe timing')
