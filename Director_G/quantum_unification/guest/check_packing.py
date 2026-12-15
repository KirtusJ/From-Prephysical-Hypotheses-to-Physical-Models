"""Reconstruct the guest's finite canonical matrices by a different route.

Compute positions by block covariance and momenta by exact inversion,
without propagating the guest momentum rows. Covariances are doubled.
The shell modes are contrasts about a centroid, so their exterior
correlations must vanish even when the centroid retains a constant.
"""
import argparse, json, re
from pathlib import Path
from hashlib import sha256
from sympy import Matrix, eye, zeros, diag

here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(f):return sha256(f.read_bytes()).hexdigest()

def parse(d,serial,ref):
    need(d['application']=='Q13B_Shell' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'Q13B_Shell.c'),'source')
    need(d['loader']==digest(here/'run.py'),'runner')
    need(d['serial']==sha256(serial).hexdigest(),'serial hash')
    s=serial.decode(errors='replace')
    need('UEFI v' in s and 'display: Bochs, 1920x1080' in s,'configuration')
    need(d['kernel']=='52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550' and
         d['kernel']+' (measured; equal' in s,'kernel')
    need(re.fullmatch('[a-f0-9]{64}',d['elf']) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+d['elf']+r"\)",s),'program')
    need(s.count('Research ended')==1 and re.search(r'Research ended DONE: exit 0 ',s) and
         'ended FAULT' not in s and 'KERNEL STOPPED:' not in s,'status')
    rows=[t for t in s.splitlines() if t.startswith('Q13B ')]
    need(d['payload']==rows,'serial payload')
    need(rows==ref,'exact host comparison')

def matrices(a,b,u,v,w,sign):
    # Closed form of the initial position rows.
    T=Matrix([[1,0,0,a,1,0,0],[0,1,0,b,1,0,0],[u,0,1,u*a,1,0,0],
              [0,0,0,1,1,0,v],[0,0,0,0,1,0,0],[0,0,0,0,sign,1,0],
              [0,w,0,w*b,0,0,1]])
    Q=T*T.T
    P=Q.inv()
    need(T.det()==1 and Q*P==eye(7),'base')
    need(Q[0,3]!=Q[1,3] and (P[0,3]!=0 or P[1,3]!=0),'no change needed')
    # Work in the original order, then move the original contrast last.
    U=Matrix([[0,0],[1,0],[v,w],[a-b,u],[0,0],[0,0],[0,0]])
    V=zeros(7,2)
    V[:2,:]=eye(2)
    V[3:5,:]=-P[3:5,:2]
    V[2,:]=-sum((V[i,:] for i in [0,1,3,4]),zeros(1,2))
    zero=zeros(1,2)
    need(U[5,:]==V[5,:]==(P*U)[5,:]==(Q*V)[5,:]==zero,'old exterior')
    need(V.T*U!=zeros(2,2),'no interaction')
    def position(V,omit=False):
        # q and alpha first. Then append gamma - V^t q'.
        start=diag(Q,eye(2))
        start[:7,:7]+=U*U.T
        start[:7,7:]=U
        start[7:,:7]=U.T
        k=start[:,:7] * V
        R=eye(2)+V.T*start[:7,:7]*V
        if omit:
            k=Matrix.vstack(Q*V,zeros(2,2))
            R=eye(2)+V.T*Q*V
        return Matrix.vstack(Matrix.hstack(start,-k),Matrix.hstack(-k.T,R))
    def barrier(A,B):
        return all(A[0,i]==A[1,i] and B[0,i]==B[1,i]==0 for i in (3,4,5))
    def prior(A,B):
        return (A[0,5]==sign and all(A[i,5]==(sign if i<4 else 0) and B[i,5]==0
                                    for i in range(11) if i not in (4,5)))
    pos=position(V)
    mom=pos.inv()
    need(pos*mom==eye(11) and mom[:7,:7]==P+V*V.T,'inversion')
    need(barrier(pos,mom) and prior(pos,mom),'persistence')
    # Wrong input in the second shear leaves the field marginal intact.
    wrong=position(V,True)
    need(prior(wrong,mom) and barrier(wrong,mom) and
         wrong[:7,:7]==pos[:7,:7] and wrong*mom!=eye(11),'stale input')
    # A change in the centroid coefficient retains purity but exposes the old exterior.
    W=V.copy()
    W[2,0]+=1
    bad=position(W)
    inv=bad.inv()
    need(bad*inv==eye(11) and barrier(bad,inv) and not prior(bad,inv),'old exterior exposed')
    order=[0,1,2,3,4,5,7,8,9,10,6]
    vals=[M[order[i],order[j]] for M in [pos,mom] for i in range(11) for j in range(i+1)]
    need(all(v.is_Integer for v in vals),'integer output')
    return list(map(int,vals))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    d=json.loads((args.folder/'Q13B_Shell.json').read_bytes())
    serial=(args.folder/'Q13B_Shell.serial').read_bytes()
    ref=[]
    peak=0
    for a in [-2,-1,1,2]:
        for b in [-2,-1,1,2]:
            if a==b:continue
            for j in range(16):
                bits=[1 if j&(1<<i) else -1 for i in range(4)]
                row=matrices(a,b,*bits)
                need(len(row)==132,'width')
                peak=max(peak,max(map(abs,row)))
                ref.append('Q13B '+' '.join(map(str,[len(ref),*row])))
    need(len(ref)==192,'count')
    ref+=['Q13B 192 25344','Q13B fail 0']
    parse(d,serial,ref)
    changes=[(b'DONE: exit 0',b'DONE: exit 1'),(d['elf'].encode(),b'1'*64)]
    for line in ref:
        x=line.encode()+b'\n'
        if x not in serial:x=line.encode()+b'\r\n'
        changes.append((x,x.replace(b'Q13B ',b'Q13B 1 ',1)))
    for x,y in changes:
        v=serial.replace(x,y,1)
        need(v!=serial,('missing mutation fixture',x[:35]))
        sub=dict(d,serial=sha256(v).hexdigest(),
                 payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q13B ')])
        try:parse(sub,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    result=dict(cases=192,symmetric_entries=25344,peak=peak,
        stale_inputs=192,exposed_prior_barriers=192,rejected=len(changes),
        first=ref[0],last=ref[-3])
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q13B shell 25344 entries, 384 adverse examples,',len(changes),'mutations')
if __name__=='__main__':main()
