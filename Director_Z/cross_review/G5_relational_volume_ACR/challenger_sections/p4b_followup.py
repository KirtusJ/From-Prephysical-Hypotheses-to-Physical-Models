"""p4b follow-up to failed D6: unitarity of W by adaptive quadrature (scipy quad) with the singular point j=0 as a breakpoint.
 D6' | int |Wg|^2 dj - int |g|^2 dk | / int|g|^2 < 1e-8 for m in {0.3,1.3,5}, g(k)=exp(-(k-0.7)^2)(1+0.3 sin 3k) (nonzero at k=0).
 D6'' <Wg1,Wg2> = <g1,g2> (real part) for a second function g2=exp(-k^2/3)cos(k) : rel err<1e-8.
Result p4b_result.txt (no overwrite)."""
import os,sys,numpy as np
from scipy.integrate import quad
out="p4b_result.txt"
if os.path.exists(out): sys.exit("refuse")
g1=lambda k: np.exp(-(k-0.7)**2)*(1+0.3*np.sin(3*k)); g2=lambda k: np.exp(-k*k/3)*np.cos(k)
L=[]
for m in (0.3,1.3,5.0):
    kj=lambda j: np.sign(j)*np.sqrt((abs(j)+m)**2-m*m)
    dk=lambda j: (abs(j)+m)/np.sqrt((abs(j)+m)**2-m*m)
    W=lambda g: (lambda j: np.sqrt(dk(j))*g(kj(j)))
    def I(f,a,b): return sum(quad(f,x,y,limit=400,epsabs=1e-13,epsrel=1e-13)[0] for x,y in ((a,0),(0,b)))
    n1=I(lambda k:g1(k)**2,-15,15); n2=I(lambda j:W(g1)(j)**2,-15,15)
    i1=I(lambda k:g1(k)*g2(k),-15,15); i2=I(lambda j:W(g1)(j)*W(g2)(j),-15,15)
    L.append(f"D6' m={m}\t{'PASS' if abs(n1-n2)/n1<1e-8 else 'FAIL'}\t{n1!r} {n2!r}")
    L.append(f"D6'' m={m}\t{'PASS' if abs(i1-i2)/abs(i1)<1e-8 else 'FAIL'}\t{i1!r} {i2!r}")
print("\n".join(L)); open(out,"x").write("\n".join(L)+"\n")
