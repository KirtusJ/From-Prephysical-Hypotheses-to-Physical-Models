"""An apparently converged inner candidate can fail badly off-grid."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stability import readstate,solve,assess,basis,initial,write,surface,np
def rejected(data,out):
    rows=[]
    for k in (32,128):
        u=readstate(data,k,512)
        for n in (32,40,48):
            base=solve(.76,n=n)[0]
            b=solve(1.,u,k,n=n,order=8,mean=.43,seed=base)[0]
            a,_,it=solve(1.,u,k,n=n,order=8,seed=b)
            th=(np.arange(n)+.5)*np.pi/(2*n)
            f,p,b=[M@a for M in basis(n,0,th)]
            insample=surface(th,f,p,b,1.,u,k,order=8)[0]
            met=assess(a,1.,u,k,order=8,nodes=151)
            rows.append(dict(inv=k,angular=n,step512=512,steps=it,mean=np.exp(a[0]),
                solver=max(abs(insample)),offlo=met[4],offhi=met[5]))
    write(out,'rejected',rows)
if __name__=='__main__':
    rejected(Path(sys.argv[1]),Path(sys.argv[2]))
