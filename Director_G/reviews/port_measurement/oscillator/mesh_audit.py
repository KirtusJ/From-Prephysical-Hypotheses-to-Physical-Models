"""Audit all relief samples. No rendering. Use ramp.py first to supply evolution.npy.
Optional original captures under even/odd or receipts/even, receipts/odd.
"""
from pathlib import Path as P
import numpy as np, hashlib, json
from scipy.special import eval_hermite, gammaln
from evolve import check,basis
sha=lambda data:hashlib.sha256(data).hexdigest()
def run():
    E=np.load('evolution.npy',allow_pickle=False)
    check(sha(P('evolution.npy').read_bytes())==json.loads(P('residual.json').read_bytes())['evolution'],'source')
    check(E.shape==(193,68,48),'shape')
    n=512
    q=(np.arange(n)-255.5)*11.2/n
    k=np.arange(68)[None,:]
    B=np.rint(basis(q,68).T*2**18).astype('<i4')
    X=eval_hermite(k,q[:,None])*np.exp(-.5*(q[:,None]**2+k*np.log(2.)+gammaln(k+1)))/np.pi**.25
    check(abs(B*2.**-18-X).max()<1.91e-6,'Hermite')
    weights=np.where((np.indices((68,48)).sum(0)%2)==0,1,-1)
    V=np.rint(E.view(float)*2**23).astype('<i4').reshape(193,68,48,2)
    results={};records={}
    saved=json.loads(P('mesh_receipts.json').read_bytes())
    original={j:(m,z) for name in ('even','odd') for j,m,z in saved[name]['fields']}
    stripes=dict(saved['border5']['stripes'])
    check(set(original)==set(range(193)) and set(stripes)=={10,101,192},'archive coverage')
    check(sha(B.tobytes()+V[sorted(stripes)].tobytes())==saved['border5']['meta']['data'],'regression payload')
    check(all(original[j]==(m,z) for j,m,z in saved['border5']['fields']),'border regression')
    results['stripe_test']={}
    for r,name in enumerate(('even','odd')):
        directory=P(name)
        if not directory.is_dir():directory=P('receipts')/name
        metadata=directory/'frames/native.json'
        digest=sha(B.tobytes()+V[r::2].tobytes())
        results[name]=digest
        check(saved[name]['meta']['data']==digest,'archived payload')
        if metadata.exists():
            receipt=json.loads(metadata.read_bytes())
            check(digest==receipt['data'],'guest payload')
            for line in (metadata.parent/'native.log').read_text().splitlines():
                if line.startswith('FIELD '):
                    _,j,m,z=line.split()
                    check(int(j)%2==r and int(j) not in records,'duplicate')
                    records[int(j)]=(int(m),int(z))
    check(len(records) in (0,193),'receipts incomplete')
    area=(11.2/n)**2
    def guest(v):
        # Integer dot products exact also in binary64 by the magnitude tests.
        def product(a,b):
            check(a.shape[1]*abs(a).max()*abs(b).max()+131072<2**53,'dot')
            return np.floor((a@b+131072)/262144)
        W=B.astype(float)
        mid=product(v.astype(float),W[:,:48].T)
        check(abs(mid).max()<2**31,'intermediate int')
        w=product(W,mid)
        check(abs(w).max()<2**24,'field and 128*Z')
        return w.astype(np.int64)
    worst={}
    def record(key,value):
        if key not in worst or value>worst[key][0]:worst[key]=[float(value),j]
    for j,c in enumerate(E):
        # Coordinate convention is x then y, with y increasing front to back.
        r,i=guest(V[j,...,0]),guest(V[j,...,1])
        m=r*r+i*i
        s=m+m[::-1,::-1]
        z=2*(r*r[::-1,::-1]+i*i[::-1,::-1])
        check((abs(z)<=s).all(),'spin support')
        check(int(s.max())<2**54 and float(s.astype(float).sum())<2**62,'int64 totals')
        check((int(s.sum()),int(z.sum()))==original[j],'original guest sums')
        if records:check(original[j]==records[j],'local guest sums')
        if j in stripes:
            strip=int(s[192:320,:].sum())
            transposed=int(s[:,192:320].sum())
            check(strip==stripes[j],'guest stripe')
            results['stripe_test'][j]=dict(guest=strip,transposed=transposed,
                difference=(strip-transposed)*area/2**47)
            if j==101:check(abs(strip-transposed)*area/2**47>.1,'transpose control')
        # Two independently reconstructed spin populations. No guest mirror shortcut.
        plus=abs(X@(c*(weights>0))@X[:,:48].T)**2
        minus=abs(X@(c*(weights<0))@X[:,:48].T)**2
        pos=(s+z)*2.**-48
        neg=(s-z)*2.**-48
        # TV for two unnormalized populations is half the L1 sum.
        def discrepancy(u,v):
            return area*(abs(u-plus).sum()+abs(v-minus).sum())/2
        gap=discrepancy(pos,neg)
        record('half_L1',gap)
        record('max_cell_density',max(abs(pos-plus).max(),abs(neg-minus).max()))
        record('sign_flip_mass',area*((plus+minus)*(((plus-minus)*z)<0)).sum())
        index=(s+2**28)>>29
        record('max_height_table_index',index.max())
        record('mass_below_height_rounding',area*((pos+neg)*(index==0)).sum())
        record('mass_near_row_wrap',area*((pos+neg)[[0,1,-2,-1]]).sum())
        # A transpose preserves both integrated sums, but can reverse the roles of modes.
        record('transpose_half_L1',discrepancy(pos.T,neg.T))
        if j==192:
            p=np.load('endpoint.npy',allow_pickle=False).astype(object)
            norm2=int((p*p).sum())
            signed=int(((p*p).sum(2)*weights).sum())
            results['end']={'norm2_numerator':norm2,'z_numerator':signed,'denominator':2**68,'Z':signed/2**68}
    results.update(replayed_receipts=len(original),cells=193*n*n,worst=worst)
    print(results)
    check(worst['half_L1'][0]<1e-4 and worst['transpose_half_L1'][0]>.2,'orientation')
    check(worst['max_height_table_index'][0]<100000,'saturation')
    P('mesh_audit.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':run()
