"""Independent, bit-parallel replay. Python 3.10+. Read guest or -DHOST output."""
import sys
from pathlib import Path

def rotate(z, m):
    return z * 2 % ((1 << m) - 1) if z != (1 << m) - 1 else z

def outputs(m, x, y, num):
    # Direct source rows from the prescribed snapshot at m. Work backwards
    # only for the input, forwards only for the required answer.
    wave = x & 1
    u, v = x, y
    for _ in range(m):
        u, v = v, u ^ rotate(v, m)
        wave = (wave << 1) | (u & 1)
    truth = []
    for i in range(num):
        if i:
            wave |= (x & 1) << (m + i)
        truth.append(1 + (y & ~x).bit_count() if x.bit_count() == m-1 else 0)
        x, y = rotate(x, m) ^ y, x
    return wave, truth

def signals(m, seed, wave):
    # Assemble each entire time column at once. Low three lanes are
    # times -3,-2,-1. Old summaries and echoes are read only as needed.
    z, cols = [], []
    for k in range(m):
        seed = (1664525 * seed + 1013904223) % 2**32
        q = seed >> 20
        z.append(q)
        bits = (wave << 3) if not k else (((cols[-1] << 1) ^ (cols[-1] << 3)) & ~7)
        cols.append(bits | int(f'{q & 7:03b}'[::-1], 2))
    reports = []
    for t in range(5*m):
        # Unroll only the required diagonal of the reduction tree.
        dark = []
        for k in reversed(range(m)):
            u = t - 1 - 2*(m-1-k)
            if u < 0:
                initial = (z[k] >> (3 if u == -1 else 5)) & 3
                if initial:
                    dark.append(initial)
                break
            pair = (cols[k] >> (u + 2)) & 3
            if pair < 2:
                dark.append(1 + pair)
                if len(dark) >= 2:
                    break
        reports.append(dark[0] if len(dark) == 1 and dark[0] < 3 else 0)
    return reports, [(q >> 7) % 3 for q in reversed(z)] + reports

def cases(m):
    all_lit = (1 << m) - 1
    if m <= 7:
        for y in range(1 << m):
            for x in range(1 << m):
                yield x, y
    else:
        for k in range(m):
            mask = 1 << k
            yield all_lit - mask, 0
            yield all_lit - mask, mask
            yield all_lit - mask - rotate(mask, m), 0
            yield all_lit, mask

def replay(m):
    h = 1
    at = 3*m-1
    count = [0,0,0]
    windows = set()
    for j, (x,y) in enumerate(cases(m)):
        wave, truth = outputs(m,x,y,4*m+1)
        key = wave % (1 << (2*m))
        if key in windows:
            raise ValueError(('collision',m,x,y))
        windows.add(key)
        sig, lag = signals(m, j+17*m, wave)
        if sig[at:] != truth[:2*m+1]:
            raise ValueError(('source',m,j))
        count[truth[0]] += 1
        a = (2 + sum(sig[:at])) % 3
        b = (1 + sum(lag[:at])) % 3
        for now, prev in zip(truth,lag[at:5*m]):
            a,b = (a+now)%3,(b+prev)%3
            h = (h*131 + now + 3*prev + 9*a + 27*b) % 65521
    expected = m << (m-1) if m <= 7 else m
    if count[1:] != [expected]*2:
        raise ValueError(('distribution',m))
    return m, sum(count), expected, expected, h

def main(log):
    rows = [tuple(map(int,l.split()[1:])) for l in Path(log).read_text().splitlines()
            if l.split()[:1] == ['RELAY']]
    expect = [replay(m) for m in range(3,30)]
    if rows != expect:
        raise ValueError(('guest/host',rows[:2],expect[:2]))
    print('PASS', len(rows), 'rows,', sum(r[1] for r in rows), 'cases')

if __name__ == '__main__':
    main(sys.argv[1])
