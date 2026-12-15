"""Compare printed clock values and plot coordinates with an interval calculation."""
from pathlib import Path
import re
import json
from argparse import ArgumentParser
from flint import arb, ctx

src=Path(__file__).resolve().parents[1]/'math'


def require(p,info):
    if not p:
        raise ArithmeticError(info)


def six(n):
    return f'{n//10**6}.{n%10**6:06d}'


def printed(x):
    v=(x*10**6+arb(1)/2).floor().unique_fmpz()
    require(v is not None,'unresolved printing')
    return six(int(v))


def ref():
    d=json.loads(Path(__file__).with_name('drive_values.json').read_bytes())
    labels={1:'1/32',4:'1/8',16:'1/2',64:'2'}
    return [[labels[r['cost32']],str(r['theta']),*map(six,r['display'])]
            for r in d['clock']]


def plot():
    ctx.prec=210
    h=arb(1)/16
    c=1+arb(11)/256
    a=(1-h)*(1-2*h).sqrt()
    b=2*(2*h*h*(1-h)).sqrt()
    require(a>0 and b>0 and 3*c<4,'positive concave sines')
    require(-(1-c/4).log()<arb(9)/16,'three-level cost')
    lines=[[],[],[]]
    ends=[]
    for j in range(129):
        t=arb.pi()*(64+j)/256
        x=t.sin()
        y=a*(c*t).sin()+b*(c*t/2).sin()
        w=(3*x-x**3)/2
        if j in (0,128):
            ends.append(y)
        for r,v in enumerate((x,y,w)):
            lines[r].append('('+str(j)+','+printed((1+v)/2)+')')
    require(ends[1]>ends[0] and ends[0]>arb(2).sqrt()/2,'three beats two')
    return [' '.join(v) for v in lines],printed((1+ends[0])/2)


def table(tex,expect):
    body=re.findall(r'\\midrule\s*(.*?)\s*\\bottomrule',tex,re.S)
    require(len(body)==1,'table body')
    rows=body[0].splitlines()
    require(len(rows)==len(expect),'row count')
    for i,(line,want) in enumerate(zip(rows,expect,strict=True)):
        require(line.endswith('\\\\') and line[:-2].split('&')==want,('row',i))


def adversarial(tex,expect):
    table(tex,expect)
    mutations=0
    for row in expect:
        old='\n'+'&'.join(row)+'\\\\'
        require(tex.count(old)==1,'duplication')
        for j,x in enumerate(row):
            altered=row.copy()
            altered[j]=x[:-1]+str((int(x[-1])+1)%10)
            new='\n'+'&'.join(altered)+'\\\\'
            try:table(tex.replace(old,new),expect)
            except ArithmeticError:
                mutations+=1
                continue
            raise RuntimeError('altered value accepted')
    return mutations


def main():
    ap=ArgumentParser()
    ap.add_argument('--print-tex',action='store_true')
    a=ap.parse_args()
    rows=ref()
    coordinates,three=plot()
    if a.print_tex:
        print(json.dumps([rows,coordinates,three]))
        return
    text=(src/'drvdata.tex').read_text(encoding='utf-8')
    count=adversarial(text,rows)
    require(count==16*7,'mutation coverage')
    body=(src/'drvplot.tex').read_text(encoding='utf-8')
    require(re.findall(r'coordinates \{(.*?)\};',body)==coordinates,'plot values')
    require(body.count(three)==2,'three-level minimum and endpoint')
    require(body.count('0.541098')==1,'cost')
    d=json.loads(Path(__file__).with_name('drive_values.json').read_bytes())
    require(d['band_display']==[707107,883883,541098],'band summary')
    require(body.count('0.853553')>=1 and body.count('0.941942')>=1,'other levels')
    print('PASS',count,'mutations;',len(coordinates)*129,'coordinates; minimum',three)


if __name__=='__main__':
    main()
