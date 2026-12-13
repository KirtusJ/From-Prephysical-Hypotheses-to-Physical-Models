"""Finite source coding, directed large-case bounds and optional PCP-OS comparison.
Run with Python 3.10+ (standard library). All probabilities are dimensionless.
"""
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys


def need(ok, message):
    if not ok:
        raise ValueError(message)


def rows():
    for k in range(1, 6):
        d = 1 << k
        blank = [2] * d
        iid = [2 * 19**(k - g.bit_count()) for g in range(d)]
        examples = [(blank, blank), (iid, iid), (blank, [2*d] + [0]*(d-1))]
        if k >= 2:
            examples.append((blank, [4 * (g.bit_count() % 2 == 0) for g in range(d)]))
        for model, (raw, exposed) in enumerate(examples):
            ranked = sorted(exposed, reverse=True)
            best = [sum(ranked[:1 << b]) for b in range(k+1)]
            for stage, data in enumerate((raw, exposed, best)):
                yield [k, model, stage] + data


def verify(lines):
    payload = [[int(i) for i in line.split()[1:]] for line in lines
               if line.startswith('COST ')]
    expected = list(rows())
    need(len(payload) == len(expected) == 57, 'row count')
    for j, (x, y) in enumerate(zip(payload, expected)):
        need(x == y, ('unexpected row', j, x, y))


def adverse():
    lines = ['COST ' + ' '.join(map(str, row)) for row in rows()]
    verify(lines)
    for bad in [lines[:-1], lines + lines[:1], list(reversed(lines)),
                lines[:-1] + [lines[-1] + ' 1'], lines[:-3] + lines[:3]]:
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('accepted corrupted fixture')


def exact(n, mass):
    """Exchangeable inputs specified by total weight for each error count."""
    need(sum(mass.values(), F(0)) == 1, 'normalization')
    buckets = sorted(((p/comb(n, j), comb(n, j), j) for j, p in mass.items()
                      if p > 0), reverse=True)
    total, size = F(0), 0
    for unit, count, j in buckets:
        deficit = F(99, 100) - total
        if unit*count >= deficit:
            x = deficit/unit
            size += -(-x.numerator // x.denominator)
            return (size - 1).bit_length(), j, size
        total += unit*count
        size += count
    raise ArithmeticError('unreachable')


def power(x, n, ctx):
    z = D(1)
    while n:
        if n & 1:
            z = ctx.multiply(z, x)
        n >>= 1
        x = ctx.multiply(x, x)
    return z


def directed(n, digits):
    """Bracket the fractional number of strings for 99%. Every positive
    operation rounds outwards, including the initial per-string probability.
    """
    low = Context(prec=digits, rounding=ROUND_FLOOR, Emin=-3000000, Emax=3000000)
    high = low.copy()
    high.rounding = ROUND_CEILING
    states = [[D(0), D(0), D(1), power(D('0.95'), n, c)] for c in (low, high)]
    target = D('0.99')
    for j in range(n+1):
        s, u = states
        if low.add(s[0], low.multiply(s[2], s[3])) >= target:
            need(u[0] < target, 'threshold overlap')
            lower = low.add(s[1], low.divide(low.subtract(target, u[0]), u[3]))
            upper = high.add(u[1], high.divide(high.subtract(target, s[0]), s[3]))
            b = (int(upper.to_integral_value(rounding=ROUND_CEILING)) - 1).bit_length()
            need(D(1 << (b-1)) < lower <= upper <= D(1 << b), 'bit ambiguity')
            return b, j
        need(high.add(u[0], high.multiply(u[2], u[3])) < target, 'increase precision')
        for v, c in zip(states, (low, high)):
            total, size, count, unit = v
            v[0] = c.add(total, c.multiply(count, unit))
            v[1] = c.add(size, count)
            v[2] = c.divide(c.multiply(count, D(n-j)), D(j+1))
            v[3] = c.divide(unit, D(19))
    raise ArithmeticError('unreachable')


def main():
    adverse()
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('57/57 native rows match')
    need(len(sys.argv) <= 2, 'optional serial.log only')
    for n in (26, 1000, 1000000):
        a = directed(n, 46)
        need(a == directed(n, 75), 'precision')
        if n <= 1000:
            r = exact(n, {j: F(comb(n,j)*19**(n-j), 20**n) for j in range(n+1)})
            need(r[:2] == a, 'rational comparison')
            if n == 26:
                print('iid minimum number of strings at 26', r[2])
        print('iid n, bits, final error count', n, *a)
    for masses in ({1:149, 5:7, 6:4}, {0:97, 2:117, 3:26}):
        law = {j:F(v, sum(masses.values())) for j, v in masses.items()}
        need(sum(j*p for j, p in law.items()) == F(26,20), 'mean')
        need(sum(j*(j-1)*p for j, p in law.items()) == F(26*25,400), 'pair')
        print('correlated bits, last bucket, strings', *exact(26, law))
    print('PASS directed and exact bounds, paired moments, five adverse fixtures')


if __name__ == '__main__':
    main()
