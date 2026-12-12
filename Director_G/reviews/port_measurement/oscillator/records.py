"""Create integer sampling tables independently from wavefunctions. Run counter.c after this step."""
from transport import np,Path,check,basis,basis_states,json,binom
from scipy.special import ndtr
from hashlib import sha256
D=2**32
def table(w):
    check(abs(w.sum()-1)<1e-7 and np.min(w)>=0,'mass')
    return np.rint(np.cumsum(w.ravel())*D/w.sum()).astype('int64').clip(0,D)
def fmt(w):return '{'+','.join(map(str,w))+'}'
def run(n,scale):
    c=np.load('evolution.npy',allow_pickle=False)[-1]
    c=c/np.linalg.norm(c)
    g=4.5
    x=(np.arange(72*scale)+.5)/scale-36
    S=(basis(x,n)@basis(x/g,len(c)).T)@c/(scale*np.sqrt(g))
    # Momentum variable is in input units. The output electronics and vacuum
    # are integrated conditionally on this value, before binary sampling.
    p=(np.arange(32*scale)+.5)/scale-16
    F=basis(p,len(c)).T*((-1j)**np.arange(len(c)))
    u,v=basis_states(c)
    no=ndtr(-np.sqrt(.8)*p/g/np.sqrt(.1+.01))
    plus=np.rint(D*no).astype('int64')
    # An independent check by explicitly summing retained counts, then splitting.
    m=np.arange(n)
    T=binom.pmf(m[:,None],m[None,:],.8)
    click=2*.99*(.5**m-.99*(m==0))
    prob=click@T
    def read(a,b,s):
        theta=np.arctan2(3,s)/2
        r=np.cos(theta);t=np.sin(theta)
        return np.array([(abs(w)**2).sum(1) for w in [a*r+b*t,b*r-a*t]])
    cnt=[];mom=[];rows=[]
    for s in [1,-1]:
        z=read(*basis_states(S),s)
        cnt.append(fmt(table(z)))
        w=read(F@u,F@v,s)/scale
        mom.append(fmt(table(w)))
        for a,b in [(w,no),(z,1-prob)]:
            rows.append(np.column_stack((a@b,a@(1-b))).ravel().tolist())
    score=sum((1 if i!=3 else -1)*(v[0]-v[1]-v[2]+v[3]) for i,v in enumerate(rows))
    src=f'#define NGRID {len(p)}\n#define NCOUNT {n}\nstatic const unsigned long long plus[NGRID]={fmt(plus)},\n'
    src+='mom[2][2*NGRID]='+fmt(mom)+',cnt[2][2*NCOUNT]='+fmt(cnt)+';\n'
    return src,dict(S=score,probabilities=rows,squeeze_tail=float(1-np.linalg.norm(S)**2),
        output_order='++, +-, -+, --',pair_order='00 01 10 11',samples_per_pair=500000,
        number_mean=float((abs(S)**2).sum(1)@m))
if __name__=='__main__':
    _,coarse=run(384,64)
    src,r=run(576,128)
    r['grid_difference']=float(np.max(abs(np.array(coarse['probabilities'])-r['probabilities'])))
    print(r,flush=True)
    check(r['grid_difference']<1e-7,'grid check')
    bound=next(a['S'] for a in json.loads(Path('clicks.json').read_bytes()) if a['g']==4.5 and a['electronics']=='output' and a['dark']==.01)
    check(bound[0]<r['S']<bound[1] and abs(r['S']-sum(bound)/2)<3e-8,'kernel check')
    src+=Path('counter.c').read_text()
    Path('records.c').write_text(src,newline='\n')
    r['source_sha256']=sha256(Path('records.c').read_bytes()).hexdigest()
    Path('records.json').write_text(json.dumps(r,indent=2)+'\n')
