"""Check the typeset table, interval endpoints and selected reported counts."""
from decimal import Decimal
import json
from pathlib import Path
import re

base = Path(__file__).resolve().parent


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def body(s):
    a, b = "\\midrule\n", "\\bottomrule"
    need(s.count(a)==1 and s.count(b)==1, 'ambiguous bounds')
    return s.split(a)[1].split(b)[0]


def compare(s, t, g):
    numbers=body(s)
    cols=['reference','S','F2','F0','log10_error']
    need([x["k"] for x in t["rows"]]==list(range(2,15,2)), 'grid')
    need(len(numbers.splitlines())==7,'rows')
    seen=0
    for line, rec in zip(numbers.splitlines(), t["rows"]):
        need(line.endswith(r'\\'), 'missing row end')
        vals=line[:-2].split('&')
        need(len(vals)==6 and vals[0]==str(rec["k"]),'row label or width')
        for text, name in zip(vals[1:],cols):
            need(re.fullmatch(r'\$-?[0-9]+[.][0-9]{6}\$',text), 'format')
            q=Decimal(text[1:-1])
            lo,hi=map(Decimal,rec[name])
            need(hi-lo==Decimal('1e-10') and q-Decimal('5e-7')<lo<hi<q+Decimal('5e-7'),
                 (rec['k'],name,text))
            seen+=1
    need(seen==35,'cell count')
    for key,symbol in [('support','L'),('edge_upper_expression',r'2\ee^{1+4/3}L'),
                       ('unstable_scalar','z_*'),('exterior_mass2','R')]:
        a,b=t['roots'][key]
        need(a+'<'+symbol+'<'+b in s and Decimal(b)-Decimal(a)==Decimal('1e-10'), key)
    need(t["precision"]==220 and '220-bit ball arithmetic' in s, 'precision')
    for count,hint in [(t['bands'],'choices'),(t['plateau'],'instances'),
                       (g['rational_coefficients'],'rational coefficients'),
                       (g['residues'],'matches'),(g['moment_pivots'],'positive elimination'),
                       (g['exchanged_channel_disagreements'],'modular rows'),
                       (g['rejected_records'],'changes to the archived records')]:
        need(re.search('(?<![0-9])'+str(count)+' '+hint,s),hint)
    need(g['rejected_columns']==7 and 'seven altered columns' in s,'columns')


def run():
    load=lambda path:json.loads((base/path).read_bytes())
    t,g=map(load,['spectral_values.json','bands_guest.json'])
    s=(base.parent/'math'/'spcchecks.tex').read_text(encoding='utf-8')
    compare(s,t,g)
    raw=body(s)
    changes=[]
    # Exercise every digit in every row, including identical rounded cells.
    for j,c in enumerate(raw):
        if c.isdigit():
            changes.append(s.replace(raw,raw[:j]+str((int(c)+1)%10)+raw[j+1:]))
    for a,b in zip(t['rows'],t['rows'][1:]):
        x,y=str(a['k'])+'&',str(b['k'])+'&'
        swapped='\n'.join((y+line[len(x):] if line.startswith(x) else
                           x+line[len(y):] if line.startswith(y) else line)
                          for line in raw.splitlines())+'\n'
        changes.append(s.replace(raw,swapped))
    for a,b in t['roots'].values():
        changes.extend([s.replace(a,b),s.replace(b,a)])
    changes.extend([s.replace(x,'0') for x in ('303 changes','900 matches','220-bit')])
    for bad in changes:
        need(bad!=s, 'vacuous mutation')
        try:
            compare(bad,t,g)
        except RuntimeError:
            continue
        raise RuntimeError('undetected transcription')
    need(len(changes)>255, 'insufficient coverage')
    print('PASS 35 table values, 4 brackets, supporting counts and',len(changes),'alterations')


if __name__=='__main__':
    run()
