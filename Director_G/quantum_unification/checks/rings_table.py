"""Check the printed resonance inputs, table, pressure limit and plot samples."""
from pathlib import Path
from decimal import Decimal
import re, json
here=Path(__file__).resolve().parent

def need(b,n):
    if not b:raise RuntimeError(n)

def check(got,want):
    need(len(got)==len(want),'extra or missing fields')
    for j,(a,b) in enumerate(zip(got,want)):
        need(a==b,('entry',j,a,b))

def dec(v,n):return Decimal(v).scaleb(-n)

def main():
    d=json.loads((here/'rings_values.json').read_bytes())
    f=(here.parent/'math'/'rngfinitecase.tex').read_text(encoding='utf-8')
    wanted=[d['x0'],d['z0'],d['radius']]
    seen=re.findall(r'[XZ]_0&=([0-9.]+)',f)
    seen+=['1e'+t for t in re.findall(r'r_\*=10\^\{(-\d+)\}',f)]
    values=d['near_12']
    order='a z first seventh energy half inner_bound cap rate outer cone inner_slack outer_slack flip'.split()
    table=re.findall(r'& ([0-9.]+) \\\\ % ([a-z0-9_]+)',f)
    need([t[1] for t in table]==order,'table order')
    wanted.extend(dec(values[s],12) for s in order)
    seen.extend(Decimal(s) for s,_ in table)
    limits=re.findall(r'densely dotted\] \(0,([0-9.]+)\)--\(\d+,([0-9.]+)\);',f)
    need(len(limits)==2,'limit lines')
    wanted.extend([dec(values['cap'],12)]*4)
    seen.extend(Decimal(v) for p in limits for v in p)
    charts=re.findall(r'plot coordinates \{([^{}]+)\};',f)
    need(len(charts)==4,'curve count')
    points=0
    for raw,(length,i,n) in zip(charts,[(257,1,7),(257,2,10),(33,1,7),(33,2,10)]):
        for row in d['curves_7_10'][:length]:wanted.extend([row[0],dec(row[i],n)])
        data=re.findall(r'\(([0-9]+),([0-9.]+)\)',raw)
        need(len(data)==length,'point count')
        need(' '.join('('+x+','+y+')' for x,y in data)==raw,'extra coordinates')
        for x,y in data:seen.extend([int(x),Decimal(y)])
        points+=length
    check(seen,wanted)
    rejected=0
    for j in range(len(seen)):
        alt=seen.copy()
        alt[j]='!' if j<3 else alt[j]+1
        try:check(alt,wanted)
        except RuntimeError:rejected+=1
        else:raise RuntimeError('comparator failed')
    need(rejected==1181 and points==580,'field counts')
    print('PASS Q16.D',len(table),'table entries,',points,'plot pairs,',rejected,'changes')

if __name__=='__main__':main()
