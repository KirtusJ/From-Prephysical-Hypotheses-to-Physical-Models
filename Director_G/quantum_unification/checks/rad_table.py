"""Compare printed numbers with independently replayable enclosures."""
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import json
import re

here = Path(__file__).resolve().parent


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def compare(s, t, r, g):
    data = s.split(r'\midrule'+'\n')[1].split(r'\bottomrule')[0].strip()
    rows = [row.removesuffix(r'\\').replace('$','').split('&') for row in data.splitlines()]
    need(len(rows)==8 and all(len(row)==6 for row in rows), 'shape')
    for i, row in enumerate(rows):
        for k, key in ((0, 'K_xy'), (3, 'Z_beta_inverse_h')):
            x, y, z = row[k:k+3]
            need(re.fullmatch('-?[0-9]+[.][0-9]{8}', z), 'precision')
            if (key, x, y) == ('K_xy', '1', '0'):
                pair = t['K10']
            else:
                rec = [f for f in t[key] if list(map(Fraction,f['parameters'])) ==
                       [Fraction(x), Fraction(y)]]
                need(len(rec)==1, 'missing row')
                pair = rec[0]['value']
            L, U = map(Decimal,pair)
            q = Decimal(z)
            d = Decimal('0.000000005')
            need(q-d < L < U < q+d and U-L==Decimal('1e-10'), ('value',i,key))
    need(len({tuple(row[:2]) for row in rows})==8, 'duplicated K')
    need(len({tuple(row[3:5]) for row in rows})==8, 'duplicated Z')
    lo, hi = t['cutoff']
    need(lo+r'<K^{-3}<'+hi in s, 'crossover')
    need(r['shell'][-1]['ratio']==[19999999999,20000000000]
         and 'between $1.9999999999$ and $2$' in s,'peak ratio')
    for name, token in [('rows','coefficient rows'),('predictions','integer predictions'),
                        ('missing_mixed','nonzero density'),('double_cross','and reversing'),
                        ('reverse_anomaly','The verifier'),('rejected_records','record alterations'),
                        ('rejected_columns','altered columns')]:
        a = f"{g[name]:,}"
        need(re.search(r'(?<![0-9])'+re.escape(a)+r'[.,]? '+token,s),name)


def run():
    load = lambda f: json.loads((here/f).read_bytes())
    t, r, g = map(load, ['rad_thresholds.json', 'rad_samples.json', 'radiation_guest.json'])
    s = (here.parent/'math'/'radcomputation.tex').read_text(encoding='utf8')
    compare(s,t,r,g)
    vals = re.findall(r'-?[0-9]+[.][0-9]{8}',s.split(r'\midrule')[1].split(r'\bottomrule')[0])
    need(len(set(vals))==16,'table coverage')
    changes = [s.replace(x,'0.00000000') for x in vals]
    changes.extend([s.replace('1.9999999999','1.9199999999'),s.replace('2,520','2,530')])
    for text in changes:
        try:
            compare(text,t,r,g)
        except RuntimeError:
            continue
        raise RuntimeError('undetected table change')
    need(len(changes)==18,'count')
    print('PASS 16 radiation table entries, supporting counts and 18 adverse transcriptions')


if __name__=='__main__':
    run()
