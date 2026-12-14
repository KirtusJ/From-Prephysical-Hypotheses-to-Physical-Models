"""Check twelve-area simulator supports. Run separately from the light replay."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from box12 import check,arb,pi,prepare,suffix,compress,coeff,dots,product,np,edges
D=6000000
# Omit one of each antipodal pair, then check both with the absolute value.
Y=np.array([y for y in product((-1,0,1),repeat=8) if y>(0,)*8],dtype=np.int64)
n=np.abs(Y).sum(axis=1)
cost=sum(abs(Y[:,i]+Y[:,j]) for i,j in edges)
check(len(Y)==3280 and len(edges)==24 and cost.max()==48 and (25*D)**2<2**63,'arithmetic bounds')
targets=Y@dots
steps=(3+D*24//1000)*n
allowance=[(D//den)*cost-steps for den in (6,24)]
def scale(x):
    r=round(float(x*D))
    check(abs(r-x*D)<1 and abs(r)<=D+1,'quantize')
    return r
def check_pair(a,b,exception=False):
    U=list(prepare(a))
    if exception:
        f=list(a);f[1]=-100
        U[5]=prepare(tuple(f))[5]
    mat=np.array([[[scale(x) for x in coeff(compress(u,m))] for u in U] for m in suffix(b)],dtype=np.int64)
    # 28 x 3280 x 4 coefficient sums
    z=Y@mat
    sq=(z[:,:,1]**2+z[:,:,2]**2+z[:,:,3]**2)
    for j in (0,1):
        diff=z[:,:,0] if j==0 else z[:,:,0]-base
        s=allowance[j]-np.abs(diff)
        check(s.min()>0 and (s*s>=sq).all(),'integer test')
    return len(Y)*2*2*28
base=(targets*np.array([D*57//100]*12+[D*45//100]*16,dtype=np.int64)).T
check(12*pi**2/20000<arb('.005922') and arb('.005922')+arb('.00219')<arb('.024'),'charge')
ends=list(product([-100,100],repeat=6))
count=0
for i,a in enumerate(ends):
    for b in ends:
        count+=check_pair(a,b)
    if (i+1)%4==0:print('completed',(i+1)*64,'signed comparisons for one sector',count,flush=True)
check(count==4096*28*2*6560,'scope')
bad=(-100,100,-100,100,-100,-100)
extra=check_pair(bad,bad,True)
print('PASS one sector',count,'both by conjugation',2*count,'and separately P6',extra,'per sector')
