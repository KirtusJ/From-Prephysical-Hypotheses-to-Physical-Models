"""Certificate for the quadratic crease and linear neck in the equal pair.
The trial series does not need a global radius-of-convergence estimate.
An l1 residual bound and scalar dissipation close the argument."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from threshold import coefficients,arb,ctx,need,number
from flint import arb_poly

def approx(c):
    zero=arb(0)
    y=[zero]
    sq=[zero]
    for n in range(1,len(c)):
        sq.append(sum((y[i]*y[n-i] for i in range(1,n)),zero))
        out=zero
        for k in range(n+1):
            j=n-k
            d=int(k==0)
            v=y[j] if j<n else zero
            w=y[j-1] if j else zero
            out+=(c[k]+d)*(2*j*v-(j-1)*w+sq[j])
            out-=(c[k]-d)*(v-w)+(3*d-c[k])*(2*int(j==1)-int(j==2))
        y.append(-out/(2*n*(1+c[0])+1-c[0]))
    return y

def l1(poly):
    return sum(abs(x) for x in poly.coeffs())

def certificate(n,mutate=False):
    c,tail=coefficients(n)
    v=approx(c)
    if mutate:v[n//3]+=arb('1e-7')
    d=arb_poly([0,1])
    D=d*(2-d)
    w=arb_poly(c)
    y=arb_poly(v)
    need(v[1]>sum(abs(b) for b in v[2:]),'positive polynomial on the open interval')
    need(sum(c)+tail<1,'dissipation')
    A=D*y.derivative()+y*y
    res=(1+w)*A-(1-d)*(w-1)*y-(3-w)*D
    need(res[0].is_zero(),'constant')
    err=l1(res)+tail*l1(A-(1-d)*y+D)
    m=sum(v)
    lo=(1+sum(c))**2*(m-err)/10
    hi=(1+sum(c)+tail)**2*(m+err)/10
    need(lo>0 and err>0,'accuracy')
    return lo,hi,err

def certify(n,k):
    a,b,res=certificate(n)
    denom=10**k
    x=number(a,k)
    need(arb(x)/denom<a and b<arb(x+1)/denom,'decimal enclosure')
    print(n,'derivative bracket 0.%d to 0.%d'%(x,x+1),'residual',res.str(5))
    print('axial gap coefficient',(2*(2/b).sqrt()).str(k))
    return x
if __name__=='__main__':
    ctx.prec=640
    for n,k in [(42,9),(120,31),(208,56)]:
        certify(n,k)
    a,b,res=certificate(48,True)
    need(res>arb('1e-7') and b-a>arb('1e-7'),'negative control passed')
    print('perturbed degree-16 coefficient lost the claimed accuracy')
