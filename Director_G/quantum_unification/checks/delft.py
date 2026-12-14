"""Reconstruct the two public Delft archives, then compute retrospective reference
tails under explicit historywise caps. Reads only CSV members. No vendor code
is imported. Uses standard library integer arithmetic. See the manuscript for
selection and conditioning limits.
"""
from pathlib import Path
from fractions import Fraction as Q
from zipfile import ZipFile
from collections import Counter
from math import comb, isqrt
import sys,csv,io,hashlib,json

sha=['c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0',
     '876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176']
start={'bell_open_data.txt':(5426350,5425700),
       'bell_open_data_2_old_detector.txt':(5426000,5425100),
       'bell_open_data_2_new_detector.txt':(5425300,5425100)}
def need(x,s):
    if not x:raise RuntimeError(s)

def decode(path,run):
    blob=path.read_bytes()
    need(hashlib.sha256(blob).hexdigest()==sha[run-1],'changed input')
    track=Counter()
    wins=Counter()
    contexts=Counter()
    with ZipFile(io.BytesIO(blob)) as z:
        need(z.testzip() is None,'bad zip')
        files=[n for n in z.namelist() if n.endswith('.txt')]
        need(set(files)=={n for n in start if ('data_2' in n)==(run==2)},'file list')
        for f in files:
            events=csv.reader(io.TextIOWrapper(z.open(f),encoding='ascii',newline=''))
            base=start[f]
            time=52450 if run==1 else 50000
            for row in events:
                need(len(row)==17,'column count')
                rec=list(map(int,row[1:]))
                u,c,v,e=rec[2:6]; a,b=rec[6:8]; L,R=rec[10:12]
                need(all(x in (0,1) for x in (c,e,a,b)),'binary fields')
                track['deposited']+=1
                same=int(c==e)
                if run==1 and same:continue
                tau=(4000,2500)[e] if same else time
                if u not in range(base[c],base[c]+time):continue
                if v-250000 not in range(base[e],base[e]+tau):continue
                track['herald_window']+=1
                if any(0<z<=250 for z in rec[-2:]):continue
                track['valid_markers']+=1
                if rec[12:14]!=[0,0]:continue
                track['accepted']+=1
                x=int(L in range(10621,14321));y=int(R in range(10621,14321))
                sign=(2*x-1)*(2*y-1)
                win=sign*(-1)**(a*(b+same))==1
                wins['games'+str(same)]+=1
                wins['wins'+str(same)]+=win
                contexts[f'{same},{a},{b},{x},{y}']+=1
                track['wins']+=win
                track['wrong_tag_wins']+=sign*(-1)**(a*b)==1
                track['any_zero_reading']+=not (x and y)
    N=track['accepted']
    score=Q(0)
    for h in range(run):
        subtotal=Q(0)
        for a,b in [(0,0),(0,1),(1,0),(1,1)]:
            bins=[contexts[f'{h},{a},{b},{x},{y}'] for x,y in [(0,0),(0,1),(1,0),(1,1)]]
            subtotal+=(-1)**(a*(b+h))*Q(bins[0]+bins[3]-bins[1]-bins[2],sum(bins))
        score+=wins['games'+str(h)]*subtotal/N
    need((N,track['wins'])==[(245,196),(300,237)][run-1],'mismatch to record')
    if run==2:need(wins=={'games0':228,'wins0':179,'games1':72,'wins1':58} and
                   track['wrong_tag_wins']!=track['wins'],'herald control')
    return dict(selection=track,by_type=wins,counts=contexts,S=str(score),S_display=float(score))

def tail(n,k,q):
    """Exact probability a binomial variable is at least k."""
    need(0<=q<=1 and isinstance(q,Q),'cap')
    if k<=0:return Q(1)
    if k>n or q==0:return Q(0)
    a=q.numerator;d=q.denominator;b=d-a
    term=a**n
    s=term
    for i in range(n,k,-1):
        term,r=divmod(term*i*b,(n-i+1)*a)
        need(r==0,'exact divide')
        s+=term
    return Q(s,d**n)
def self_check():
    for n in range(8):
        for k in range(n+2):
            for q in (Q(0),Q(2,5),Q(3,4),Q(1)):
                need(tail(n,k,q)==sum(comb(n,j)*q**j*(1-q)**(n-j) for j in range(k,n+1)),'tail')
    # The parity game must give at most 3/4 for every deterministic local table.
    alternatives=[]
    for a0 in [0,1]:
        for a1 in [0,1]:
            for b0 in [0,1]:
                for b1 in [0,1]:
                    alternatives.append(sum((x^y)==i*j for i,x in enumerate((a0,a1))
                                             for j,y in enumerate((b0,b1))))
    need(Counter(alternatives)==Counter({1:8,3:8}),'classical control')
scale=10**16
r=isqrt(2*scale**2)
need(r*r<2*scale**2<(r+1)**2,'sqrt')
# Upward bound on wQ - 3/4
gain=Q(r+1-scale,4*scale)
alpha=Q(1,20)
tol=10**7
def approx(x):
    return [x.numerator*10**12//x.denominator,(x.numerator*10**12//x.denominator)+1]
def reference(n,k,slack):
    p0=Q(3,4)+slack
    q0=tail(n,k,p0)
    g=lambda i:tail(n,k,p0+gain*Q(i,tol))
    if q0>=alpha:
        cutoff=0
    else:
        l,h=0,tol
        need(g(h)>alpha,'search domain')
        while l+1<h:
            m=(l+h)//2
            if g(m)<alpha:l=m
            else:h=m
        need(g(l)<alpha<=g(h),'straddle')
        cutoff=l
    return {'slack':str(slack),'tail_times_1e12_bracket':approx(q0),
            'largest_rejected_grid_times_1e7':cutoff if q0<alpha else None,
            'whole_record_count_ref_times_1e12':approx((1-alpha)/(1-q0)) if q0<alpha else None}
def main():
    self_check()
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'work/delft-empirical'
    tau=Q(108,10**7)
    runs=[decode(folder/f'run{r}.zip',r) for r in [1,2]]
    pairs=[(r['selection']['accepted'],r['selection']['wins']) for r in runs]
    pairs.append(tuple(map(sum,zip(*pairs))))
    out={'sha256':sha,'records':runs,'conditional':{}}
    for j,(n,k) in enumerate(pairs):
        rows=[]
        for eps in [Q(0),3*(tau+tau*tau),Q(1,200)]:
            e=reference(n,k,eps)
            rows.append(e)
            print('run' if j<2 else 'pooled-if-eligible',j+1,n,k,str(eps),e['tail_times_1e12_bracket'],
                  e['largest_rejected_grid_times_1e7'],e['whole_record_count_ref_times_1e12'],flush=True)
        out['conditional'][str(j+1)]=rows
    for v in runs:print(v['selection'],v['by_type'],'S',v['S_display'])
    if '--save' in sys.argv:
        Path(sys.argv[sys.argv.index('--save')+1]).write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS fixed releases, two scoring controls, exact tails and sensitivity checks')
if __name__=='__main__':main()
