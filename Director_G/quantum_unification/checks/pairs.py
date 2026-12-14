"""Check the three required-count examples and finite-distance correction.
This validates numerical consequences of hypotheses, never observed power.
"""
import argparse,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diamonds import interval,pi_box,expminus,display

here=Path(__file__).resolve().parent

def need(p,s):
    if not p:raise RuntimeError(s)

def verify():
    # ln(19)=2 atanh(9/10), with positive terms.
    x=F(9,10)
    l=2*sum(x**(2*j+1)/(2*j+1) for j in range(160))
    u=l+2*x**321/(321*(1-x*x))
    need(F(29444389,10**7)<l<u<F(29444390,10**7),'log 19')
    d=F(65,8)
    data=json.loads((here/'diamonds.json').read_bytes())['d=65/8']
    pi=pi_box()
    rows=[]
    for s,b in enumerate([176*10**11,140*10**18,269*10**25]):
        need(data[s]['s']==s,'field')
        lo,hi=map(F,data[s]['log_negativity'])
        need(0<lo<=hi and l>b*hi,'rounded floor')
        v,w=interval(0,s+1)
        m=1 if s==0 else 2*(2*s+1)
        ratio=lo/(2*m*expminus(2*pi[0]*v*d)[1]),hi/(2*m*expminus(2*pi[1]*w*d)[0])
        if s==2:need(5<ratio[0]<ratio[1]<6,'gravity correction')
        rows.append({'spin':s,'at_least':str((l/hi).__ceil__()),
                     'threshold_in_paper':str(b),'score_over_leading':display(ratio,6)})
    return rows

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',type=Path)
    args=parser.parse_args()
    rows=verify()
    if args.save:args.save.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q5 bounds on ideal trials:',[r['threshold_in_paper'] for r in rows])
