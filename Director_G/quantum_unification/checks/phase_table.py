"""Check the printed spin and reflection tables and the limiting thresholds."""
from pathlib import Path
import json
import re

here=Path(__file__).resolve().parent
root=here.parent


def need(ok,why):
    if not ok:
        raise RuntimeError(why)


def digits(z,k):
    a,b,s=z
    need(0<=a<=b and s>0, 'invalid bounds')
    h=10**k
    m=(2*h*a+s)//(2*s)
    need((2*m-1)*s<2*h*a and 2*h*b<(2*m+1)*s,'unresolved rounding')
    return str(m//h)+'.'+str(m%h).zfill(k)


def check(txt,d,g):
    rows=d['rows']
    need([r['n'] for r in rows]==[4,8,16,32,64,128,256,512,1024],'spin index')
    c=[]
    for r in rows:
        v=[digits(z,7) for z in r['bounds']]
        need(len(v)==4 and v==r['display'],'spin row')
        c.append([str(r['n']),*v])
    samples=g['samples']
    need([s[0] for s in samples]==[4,8,16,32,64],'radii')
    need(g['spin_rows']==945 and g['lattice_rows']==27 and g['rows']==972
         and g['rejected_records']==975 and g['rejected_columns']==6,'guest counts')
    expected=[c,[list(map(str,line)) for line in samples]]
    groups=re.findall(r'\\midrule\s*\n(.*?)\\bottomrule',txt,re.S)
    need(len(groups)==2, 'table count')
    for actual,ref in zip(groups,expected):
        need(actual==''.join('&'.join(r)+'\\\\\n' for r in ref),'table values')
    pts=[digits(d[k],9) for k in ('crossing','peak')]
    need(d['critical_points']==pts and re.findall(r'\$c=([0-9]+\.[0-9]+)\$',txt)==pts,
         'critical parameters')
    for z in (945,975):
        need(txt.count('$'+str(z)+'$')==1,'comparison size')


def main():
    txt=(root/'math/phstests.tex').read_text(encoding='utf8')
    d,g=(json.loads((here/name).read_bytes()) for name in ('collective.json','spin_guest.json'))
    check(txt,d,g)
    swaps=[]
    for match in re.finditer(r'\\midrule\s*\n(.*?)\\bottomrule',txt,re.S):
        t=match[1]
        swaps += [txt.replace(t,t[:i]+str((int(a)+1)%10)+t[i+1:]) for i,a in enumerate(t) if a.isdigit()]
        swaps += [txt.replace(t,z) for z in ('','\n'.join(reversed(t.splitlines()))+'\n',t+t)]
    swaps += [txt.replace(a,'0') for a in d['critical_points']+['$945$','$975$']]
    for bad in swaps:
        try:check(bad,d,g)
        except RuntimeError:continue
        raise RuntimeError('missed changed output')
    print('PASS Q15D tables,',len(swaps),'rejected changes')


if __name__=='__main__':main()
