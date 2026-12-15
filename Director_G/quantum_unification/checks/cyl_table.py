"""Verify every printed numeric table cell, two limiting moments and the trial bound."""
from pathlib import Path
from flint import arb, ctx
import json
import re

here=Path(__file__).resolve().parent
src=here.parent/'math'


def require(p,s):
    if not p: raise RuntimeError(s)


def get(name):
    return json.loads((here/(name+'.json')).read_bytes())


def fixed(x,p):
    return f'{x//10**p}.{x%10**p:0{p}d}' if p else str(x)


def rounded(x,p):
    d=10**(12-p)
    lo=(2*x-1+d)//(2*d)
    hi=(2*x+1+d)//(2*d)
    require(lo==hi,'ambiguous double rounding')
    return fixed(lo,p)


def ref():
    s=get('cyl_spectrum')
    require(s['scales']==[0]+[12]*6+[5,5],'scales')
    require([r[0] for r in s['rows']]==[1,2,4,8,16,32,64],'scales')
    fst=[]
    for row in s['rows']:
        x=row[0]
        label=fixed(x*25,2) if x<4 else str(x//4)
        fst.append([label]+[rounded(v,p) for v,p in zip(row[1:7],(6,6,5,6,5,4),strict=True)])
    r=get('cyl_cap')
    require((r['scale'],r['bR'],r['grid'])==(10**12,2,128),'cap parameters')
    require([q[0] for q in r['rows']]==[1,2,4,8,12,16,24,32],'range')
    snd=[[fixed(v,p) for v,p in zip(q,(0,12,12,2,2),strict=True)] for q in r['rows']]
    return fst,snd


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
        old='&'.join(row)+'\\\\'
        require(tex.count(old)==1,'duplication')
        for j,x in enumerate(row):
            altered=row.copy()
            altered[j]=x[:-1]+str((int(x[-1])+1)%10)
            new='&'.join(altered)+'\\\\'
            try:table(tex.replace(old,new),expect)
            except RuntimeError:
                mutations+=1
                continue
            raise RuntimeError('altered value accepted')
    return mutations


def main():
    a,b=ref()
    one=(src/'cylcomputation.tex').read_text(encoding='utf-8')
    two=(src/'cylbounds.tex').read_text(encoding='utf-8')
    count=adversarial(one,a)+adversarial(two,b)
    require(count==89,'mutation coverage')
    limits=get('cyl_limits')
    require(limits['scale']==12,'limit scales')
    for key in ('second_mean','second_moment'):
        s=fixed(limits['values'][key],12)
        require(one.count(s)==1,'limit value '+key)
    ctx.prec=160
    d=arb.pi()*arb(6).sqrt()/(24*arb(2).log()-9*arb(3).log())
    w=(3-d)/(1+d)
    require(1<d<3 and w**(-2)<arb('1.325'),'trial bound')
    require((src/'cylreturn.tex').read_text(encoding='utf-8').count('w_0^{-2}<1.325')==1,'trial text')
    print('PASS pulse and cap tables,',count,'single-cell changes rejected, limits and trial bound')


if __name__=='__main__':
    main()
