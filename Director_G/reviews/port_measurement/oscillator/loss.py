"""Bounded observables on the full oscillator space, with exact input support.
The Fock endpoint is a certified approximate vector, not assumed normalized.
"""
from bell import fourier, arb, acb, acb_mat, ctx, trace
from ramp import M,N,U,np,json,Path,check,certify
ctx.prec=224
def state():
    last,rc=certify(np.load('path.npz',allow_pickle=False)['coeff'])
    check(np.array_equal(last,np.load('endpoint.npy',allow_pickle=False)),'wrong endpoint')
    psi=acb_mat([[acb(int(x),int(y))/U for x,y in row] for row in last])
    eps=arb(rc['numerator'])/rc['denominator']
    return psi,eps*(2+eps)
def matrix(u,v,g):
    # Matrix of Pi_x times pulled-back parity (same-parity matrix elements).
    dx=1-v+v*g*g; dp=1-v+v/(g*g)
    a=u*v*g*g/dx; b=u*v/(g*g*dp)
    p=b-a; q=a+b-1
    r=[arb(j).sqrt() for j in range(M+1)]
    F=[[arb(0) for j in range(M)] for i in range(M)]
    F[0][0]=1/(dx*dp).sqrt()
    for j in range(2,M,2):F[0][j]=p*r[j-1]*F[0][j-2]/r[j]
    for i in range(1,M):
        for j in range(i%2,M,2):
            F[i][j]=((p*r[i-1]*F[i-2][j] if i>1 else 0)
                 +(q*r[j]*F[i-1][j-1] if j else 0))/r[i]
    return acb_mat(F)
def parity(c,u,v,g):
    F=matrix(u,v,g)
    Fc=F*c
    w=[sum(c[i,j].conjugate()*Fc[i,j] for i in range(M)).real for j in range(N)]
    return [sum(t*weight**j for j,t in enumerate(w)) for weight in [2*u*v-1,arb(-1)]]
def harmonics(c):
    def spin(mask):
        return acb_mat([[c[i,j]*[1,-1j,-1,1j][i%4] if (i+j)%2==mask else 0
                         for j in range(N)] for i in range(M)])
    bra=spin(0).conjugate().transpose();ket=spin(1)
    def sin(k):
        s=acb_mat([[w.imag for w in row] for row in fourier(k)])
        return -2*trace(bra*s*ket)
    return sin(arb.pi()/10),sin(3*arb.pi()/10)
def calc(h,c,u,v,g):
    variance=arb(1)/100+(1-u)/(2*u)+g*g*(1-v)/(2*u*v)
    d=(-variance*arb.pi()**2/200).exp()
    a=(9*h[0]*d+h[1]*d**9)/8
    b,bx=parity(c,u,v,g)
    return a.real,a.imag,b,bx
def bracket(t,d=0):
    # Decimal bounds are rounded outwards using comparisons of Arb balls.
    den=10**8
    import math
    l=math.floor(float(t-d)*den)-1; r=math.ceil(float(t+d)*den)+1
    check(arb(l)/den<t-d and t+d<arb(r)/den,'rounding')
    return [l/den,r/den]
def record(results,eps):
    x,y,b,bx=results; p=(x*x+y*y).sqrt()
    def nominal(r,z):
        return 2*(r*x+z)/(arb(r*r+1).sqrt())
    def worst(angle):
        d=arb.pi()*angle/180
        return nominal(2,b)*d.cos()-2*d.sin()*(((x-2*b)**2)/5+y*y).sqrt()
    return dict(X=bracket(x,eps),Y=bracket(y,eps),Zpar=bracket(b,eps),
                Zpar_x_only=bracket(bx,eps),axes_2_1=bracket(nominal(2,b),4*eps),
                axes_1_1=bracket(nominal(1,b),4*eps),
                x_only_2_1=bracket(nominal(2,bx),4*eps),
                spin_opt=bracket(2*(p*p+b*b).sqrt(),4*eps),
                tilt5_min=bracket(worst(5),4*eps),tilt10_min=bracket(worst(10),4*eps),
                min_one_bit=max(0,bracket((nominal(2,b)-2)/2,2*eps)[0]))
def run():
    c,eps=state()
    h=harmonics(c)
    out={}
    for n in [100,95,90,85,80,75,50]:
        eta=arb(n)/100
        cases=[('bare',eta,1,1),('before2',1,eta,2),('before3',1,eta,3),('after3',eta,1,3)]
        if n==90: cases.extend([('split3',eta.sqrt(),eta.sqrt(),3),('late5',arb(19)/20,arb(18)/19,3)])
        out[n]={}
        for name,u,v,g in cases:
            row=calc(h,c,arb(u),arb(v),arb(g))
            result=record(row,eps)
            if name=='bare': control=row
            if name=='after3':check(all((a-b).contains(0) for a,b in zip(control,row)),'commuting control')
            if n==100:check(abs(row[2]-1)<eps and abs(row[0]-arb("0.990976922142"))<arb("1e-10"),'ideal parity')
            if n==50:check(result['spin_opt'][1]<2,'two-extension bound')
            out[n][name]=result
            if n==90:print(name,result['axes_2_1'],result['spin_opt'],result['x_only_2_1'],result['tilt10_min'],flush=True)
    check(out[90]['bare']['spin_opt'][1]<2 and out[90]['before3']['axes_2_1'][0]>2.2,'separation')
    Path('loss.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
