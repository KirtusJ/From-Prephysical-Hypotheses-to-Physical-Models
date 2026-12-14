"""Q8. Form finite pure product examples independently via full symplectic matrices."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
here=Path(__file__).resolve().parent
from sympy import Matrix,eye,zeros,diag,trace
def need(b,n):
    if not b:raise RuntimeError(n)
def digest(f):return sha256(f.read_bytes()).hexdigest()



def trials():
    for m in range(1,7):
        yield "size",m
        for seed in range(4):
            F=Matrix(m,m,lambda i,j:1 if i==j or (7*i+11*j+seed*5+i*j)%9<5 else -1)
            G=Matrix(m,m,lambda i,j:1 if i==j else (13*i+7*j+seed+i*j)%3-1)
            R=eye(2*m)
            for i in range(1,2*m):R[i,i-1]=1 if (i+3*m+seed)%2 else -1
            L=diag(eye(3*m),R)
            L[2*m:3*m,:2*m]=F.row_join(G)
            n=5*m
            X=L*L.T
            Y=X.inv()
            C=F.T*G
            need(Y[:m,m:2*m]==C and not C.is_zero_matrix,"bridge")
            V=zeros(n,2*m)
            V[3*m:,:]=R.inv().T
            need(V.T*X*V==eye(2*m),"gram")
            base=diag(X,Y)
            J=zeros(2*n)
            J[:n,n:]=eye(n)
            J[n:,:n]=-eye(n)
            for s in [-1,1]:
                U=zeros(n,2*m)
                U[:m,:m]=eye(m)
                U[m:2*m,m:]=eye(m)
                # Guest interleaves both triangular pieces. Here split into blocks.
                for i in range(m):
                    for j in range(m):
                        if i>=j:U[m+j,i]=s*C[i,j]
                        else:U[i,m+j]=s*C[i,j]
                W=V[:,::2].row_join(V[:,1::2])*U.T
                S=eye(2*n)
                S[n:,:n]=W+W.T
                M=S*base*S.T
                need(S*J*S.T==J and M*J*M==J,'symplectic and pure')
                A=[*range(m),*range(n,n+m)]
                D=[x+m for x in A]
                expected=diag(zeros(m),(1+s)*C)
                need(M.extract(A,D)==expected,"all cross entries")
                code=0
                for x in M:
                    code=(code*257+int(x)+1000001)%1000000007
                yield "before",sum(abs(int(x)) for x in C)
                yield "after",sum(abs(int(x)) for x in expected)
                yield "trace",int(trace(M))
                yield "matrix",code
    yield "fail",0

def decode(payload,ref):
    need(payload==ref,"matrix ledger mismatch")
    return len(ref)
def parse(d,serial,ref):
    need(d['application']=='FieldSplit' and d['qemu_reaped'] is True,'reap')
    need(d['source']==digest(here/'FieldSplit.c'),'source')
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
    rows=[t for t in s.splitlines() if t.startswith('Q8 ')]
    need(d['payload']==rows,'serial payload')
    return decode(rows,ref)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('folder',type=Path,nargs='?',default=here/'logs')
    a=ap.parse_args()
    d=json.loads((a.folder/'FieldSplit.json').read_bytes())
    s=(a.folder/'FieldSplit.serial').read_bytes()
    ref=[f'Q8 {k} {v}' for k,v in trials()]
    need(len(ref)==199 and parse(d,s,ref)==199,'total')
    for x,y in [(b'DONE: exit 0',b'DONE: exit 1'),(b'Q8 size 1',b'Q8 size 2'),
                (b'Q8 fail 0',b'Q8 fail 1'),(b'Q8 before 1',b'Q8 before -1'),
                (b'Q8 after 0',b'Q8 after 2'),(b'Q8 after 2',b'Q8 after 0'),
                (b'Q8 trace 21',b'Q8 trace 20'),(b'Q8 matrix 137092721',b'Q8 matrix 137092722'),
                (d['elf'].encode(),b'1'*64)]:
        v=s.replace(x,y,1)
        need(v!=s,'mutation fixture')
        m=dict(d,serial=sha256(v).hexdigest(),payload=[t for t in v.decode(errors='replace').splitlines() if t.startswith('Q8 ')])
        try:parse(m,v,ref)
        except RuntimeError:continue
        raise RuntimeError('missed alteration')
    print('PASS Q8 guest: 24 pure product and 24 wrong-sign controls, 9 mutations')
if __name__=='__main__':main()
