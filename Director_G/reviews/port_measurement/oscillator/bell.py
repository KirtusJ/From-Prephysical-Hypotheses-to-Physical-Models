"""Enclose the four-setting prediction on the exact dyadic endpoint with Arb."""
from flint import arb,acb,acb_mat,ctx
from ramp import M,N,U,check,certify,Path,hashlib,np,json
ctx.prec=256
def fourier(k):
    # F[n,m] = <n|exp(ik x)|m> by commuting a through the displacement.
    r=[arb(i).sqrt() for i in range(M+1)]
    w=acb(0,k/r[2])
    f=[[acb((-k*k/4).exp())]]
    for m in range(1,M):f[0].append(f[0][-1]*w/r[m])
    for n in range(M-1):
        f.append([(w*f[n][m]+r[m]*f[n][m-1])/r[n+1] for m in range(M)])
    return f
def kernel(p):
    def mode(k):
        v=fourier(k)
        g=(-k*k/200).exp()
        return acb_mat([[g*(a.imag if p else a.real) for a in row] for row in v])
    k=arb.pi()/10 if p else arb(10)
    if p:return -(9*mode(k)+mode(3*k))/8
    return (9*mode(k)-mode(3*k))/8
def trace(a):return sum(a[i,i] for i in range(a.nrows()))
def corr(v,p):
    def spin(s):
        return acb_mat([[acb(int(x),int(y))*((-1j)**(i%4) if p else 1)/U if (i+j)%2==s else 0
               for j,(x,y) in enumerate(row)] for i,row in enumerate(v)])
    u,d=spin(0),spin(1)
    F=kernel(p)
    cross=trace(u.conjugate().transpose()*F*d)*2
    z=trace(u.conjugate().transpose()*F*u)-trace(d.conjugate().transpose()*F*d)
    return [cross.real,cross.imag,z.real]
def run():
    v=np.load('endpoint.npy',allow_pickle=False)
    path=np.load('path.npz',allow_pickle=False)['coeff']
    exact,cert=certify(path)
    check(np.array_equal(v,exact) and v.dtype==np.int64,'endpoint provenance')
    eps=arb(cert['numerator'])/cert['denominator']
    cost=eps*(2+eps)
    x,y,zero=corr(v,True)
    z1,z2,z=corr(v,False)
    check(max(abs(zero),abs(z1),abs(z2))<arb('1e-25'),'cross terms')
    base=(3*x+z)/arb(10).sqrt()
    orth=(((x-3*z)**2)/10+y*y).sqrt()
    check(base>0 and orth>0,'rotation geometry')
    result=dict(endpoint_AB=[str(x),str(z)],perp_Y=str(y),expectation_error=str(cost),
                nominal=str(2*base),rotations={})
    for angle in [0,1,3,5,7,10,15]:
        d=arb.pi()*angle/180
        # First minimize on the approximate state. Then transfer four correlations.
        worst=2*(base*d.cos()-orth*d.sin())
        result['rotations'][angle]=[str(worst-4*cost),str(worst+4*cost)]
        if angle==5:check(worst-4*cost>2,'five degree budget')
    print(x,y,z)
    for d,row in result['rotations'].items():print(d,row[0][:14],row[1][:14])
    Path('bell.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run()
