"""Two on/off detectors and a sign. Exact pulled-back kernels on the dyadic input."""
from loss import arb,acb,acb_mat,ctx,parity,trace,M,N,U,Path,json,check,bracket
from tight import audit
ctx.prec=224

def sign(c,var):
    # Kernel of erf(x/sqrt(2 var)). Differentiate exp(tz) erf((t+z)/(2 sqrt(D))).
    D=var+arb(1)/2
    p=-1/(2*D);q=1+p
    rt=[arb(i).sqrt() for i in range(M+1)]
    T=[[arb(0) for _ in range(M)] for _ in range(M)]
    T[0][0]=1/(arb.pi()*D).sqrt()
    for j in range(2,M,2):T[0][j]=p*rt[j-1]*T[0][j-2]/rt[j]
    for i in range(1,M):
        for j in range(i%2,M,2):
            T[i][j]=((p*rt[i-1]*T[i-2][j] if i>1 else 0)
                     +(q*rt[j]*T[i-1][j-1] if j else 0))/rt[i]
    K=[[arb(0) for _ in range(M)] for _ in range(M)]
    for j in range(1,M,2): K[0][j]=T[0][j-1]/rt[j]
    for i in range(1,M):
        for j in range(1-i%2,M,2):
            K[i][j]=(T[i-1][j]+(rt[j]*K[i-1][j-1] if j else 0))/rt[i]
    check(all((K[i][j]-K[j][i]).contains(0) for i in range(M) for j in range(M)),'symmetric')
    def amp(s):
        return acb_mat([[c[i,j]*((-1j)**(i%4)) if (i+j)%2==s else 0 for j in range(N)] for i in range(M)])
    return -2*trace(amp(0).conjugate().transpose()*acb_mat(K)*amp(1)).real

def run():
    last,out=audit()
    c=acb_mat([[acb(int(x),int(y))/U for x,y in row] for row in last])
    eps=arb(out['cost'])/out['denominator']
    cost=eps*(2+eps)
    Z=sum((-1)**(i+j)*abs(c[i,j])**2 for i in range(M) for j in range(N))
    results=[]
    for g in [arb(1),arb(4),arb(9)/2,arb(5)]:
        eta=arb(4)/5
        # Pi after fictitious loss v measures (1-2v)^N on the squeezed state.
        one=parity(c,arb(1),eta/4,g)[1]
        both=parity(c,arb(1),eta/2,g)[1]
        for lab in ['input','output']:
            var=(1-eta)*g*g/(2*eta)+(1 if lab=='input' else g*g/eta)/100
            A=sign(c,var)
            for d in [0,1,5]:
                f=1-arb(d)/100
                B=Z-4*f*(one-f*both)
                S=2*(3*A+B)/arb(10).sqrt()
                row=dict(g=float(g),electronics=lab,dark=d/100,A=bracket(A,cost),
                         B=bracket(B,cost),S=bracket(S,4*cost))
                results.append(row)
                if float(g)==4.5:
                    print(row,flush=True)
                    if d<=1:check(S-4*cost>2,'two-click witness')
    Path('clicks.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':run()
