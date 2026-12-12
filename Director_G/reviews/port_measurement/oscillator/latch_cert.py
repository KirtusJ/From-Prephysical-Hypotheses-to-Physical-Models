"""Residual bound for time-homogeneous finite open dynamics, using integer coordinates."""
from latch import make,D,np,check,Path,json,diagn
from fractions import Fraction as Q
U=2**50
J=21
def grid(g,d,q,h):
    G=make(g,d,q)
    check(int(abs(G).sum(axis=1).max())<=400 and G.dtype==np.int64,'stencil')
    check(8+2*abs(d)+4*(g+q)<=2*h,'trace generator')
    a=np.zeros(2*D,dtype=np.int64);a[0]=U
    out=[]
    e=0
    for step in range(80*h+1):
        if step%h==0:
            check(abs(int(a[:D]@diagn)-U)<=e,'trace')
            out.append([step//h,int(a[D-1]),e])
        if step==80*h:break
        v=a
        b=a.copy()
        check(np.max(abs(v))<=2*U,'initial')
        for j in range(1,J+1):
            c=G@v
            # Symmetric tie rule, chosen odd so Hermiticity is exact.
            v=np.sign(c)*((abs(c)+j*h)//(2*j*h))
            check(int(abs(v).max())<=4*U,'integer range')
            b+=v
        # 26 x 26 Hermitian matrix: ||R||_1 <= sqrt(26*760) max component < 142 max.
        e+=J*71+(284*int(abs(v).max())+J)//(J+1)
        a=b
    check(e*10**7<U,'error')
    print(g,d,q,h,out[-1][1]/U,e/U,flush=True)
    return dict(g=g,d=d,q=q,h=h,table=out)
cases=[(1,0,0,16),(2,0,0,16),(8,0,0,32),(32,0,0,128),(1,6,0,32),(1,0,1,16)]
if __name__=='__main__':
    rows=[grid(*x) for x in cases]
    def lo(i,k):
        _,n,e=rows[i]['table'][k]
        return Q(n-e,U)
    def hi(i,k):
        _,n,e=rows[i]['table'][k]
        return Q(n+e,U)
    check(lo(0,56)>Q(99255,100000) and hi(0,40)<Q(986,1000),'window')
    check(hi(2,80)<Q(987,1000) and hi(3,80)<Q(735,1000),'slow capture')
    check(hi(4,80)<Q(28,1000),'detuned')
    for i in (0,1):
        k=next(t for t in range(81) if lo(i,t)*Q(202251153,10**8)>2)
        check(hi(i,k-1)*Q(202251155,10**8)<2,'crossing')
        print('first integer',i,k)
    Path('latch_cert.json').write_text(json.dumps(dict(unit=U,degree=J,rows=rows),indent=2)+'\n')
