"""U51. Rational reconstruction of finite spin channels and gravity subtraction. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt, lcm
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U51_Unitary"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "4378509943cbd7485c080af562a20a481dad50b3cd739c95f6ddfdf1e6357324",
    "source": "880d644dc565114839da8650f8ce5eaa47210602b22bf0f5bdbb122fe5d2bd82",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def row(label,*terms):
    return " ".join(["U51",label]+[str(t) for t in terms])


def shells(limit,strict=False):
    for a in range(1,limit+1):
        for p in range(int(strict),a+1-int(strict)):
            m=isqrt(a*a-p*p)
            if a*a==m*m+p*p:
                yield a,p,m


def current():
    ch=vec=n=0
    for a,p,m in shells(32):
        E=2*a
        beta=F(p,a)
        x=F(m*m,E*E)
        scalar=2*beta**5
        fermion=(3+8*x)*beta**3
        need(scalar+fermion==5*beta**3, "threshold")
        # Gamma-traceless direction P_33 = 2/3 and both spin densities sum to E.
        ch+=18*F(2,3)*2*p*p*E
        if m==0:
            vec+=72*E**3
        n+=1
    return row("gamma",n,ch,vec)


def psd_nullity(H):
    while len(H):
        need(all(H[i][i]>=0 for i in range(len(H))), "negative diagonal")
        j=next((j for j,r in enumerate(H) if r[j]),None)
        if j is None:
            need(all(not any(r) for r in H), "off-diagonal residual")
            return len(H)
        # Fraction-free Schur complement with positive pivot
        H=[[H[j][j]*r[i]-H[j][i]*r[j] for i in range(len(H)) if i!=j]
           for k,r in enumerate(H) if k!=j]
    return 0


def completion(n):
    cases=balanced=strict=gap=weight=0
    for v in product(range(1,5),repeat=n):
        w=[a*a for a in v]
        W,m=sum(w),max(w)
        L=W**2-max(0,2*m-W)**2
        cuts={0}
        for t in w:
            cuts|={x+t for x in cuts}
        diff=min((W-2*t)**2 for t in cuts)-max(0,2*m-W)**2
        need(diff>=0 and (2*m<=W or diff==0), "cut")
        # Square the rank-one completion analytically and verify the kernel dimension.
        diag=[W if 2*m<=W else 2*(m if t==m else W-m) for t in w]
        H=[[(L-diag[i]**2)*(i==j)+2*a*b*(diag[i]+diag[j]-2*W)
            for j,b in enumerate(v)] for i,a in enumerate(v)]
        need(psd_nullity(H)==(n if 2*m<=W else 2),"minimum norm")
        cases+=1
        balanced+=2*m<=W
        strict+=diff>0
        gap+=diff
        weight+=L
    return row("blocks",n,cases*(2**n-1),balanced,strict,gap,weight)


def state(a,p,m,l,r,h,sign):
    """Dirac vector-spinor for a y-axis rotation with real numerator.
    Overall scale sqrt(6(a+m))*m*h^3. The y component carries a factor i.
    """
    C,S=l*l-r*r,2*l*r
    psi=[[0]*4 for _ in range(4)]
    for vector,spin in [((2*p*h*h,2*a*S,0,2*a*C),sign),
                        ((0,-sign*m*C,-m*h*h,sign*m*S),-sign)]:
        q,t=(l,r) if spin>0 else (-r,l)
        spinor=[(a+m)*q,(a+m)*t,spin*p*q,spin*p*t]
        for j,b in enumerate(vector):
            for k,f in enumerate(spinor):
                psi[j][k]+=b*f
    t,x,y,z=psi
    need(all(a*t[k]==p*(S*x[k]+C*z[k])//(h*h)
             and p*(S*x[k]+C*z[k])%(h*h)==0 for k in range(4)), "p trace")
    gamma=[t[0]-x[3]-y[3]-z[2],t[1]-x[2]+y[2]+z[3],
           -t[2]+x[1]+y[1]+z[0],-t[3]+x[0]-y[0]-z[1]]
    need(not any(gamma),"gamma trace")
    return psi


def bilinear(left,right,a,m,pseudo):
    value=sum((1 if i==0 else -1)*(1 if k<2 else -1)*left[i][k]*right[i][k^pseudo]
              for i in range(4) for k in range(4))
    return F(value,2*(a+m))


def massive():
    plus=flip=odd=total=transpose_errors=0
    for a,p,m in shells(17,True):
        ref={s:state(a,p,m,1,0,1,s) for s in [-1,1]}
        for l,r in product(range(-13,14),repeat=2):
            h=isqrt(l*l+r*r)
            if not (h and h<=13 and l*l+r*r==h*h):
                continue
            for s,t in product([-1,1],repeat=2):
                new=state(a,p,m,l,r,h,t)
                sc=bilinear(new,ref[s],a,m,0)
                ps=bilinear(new,ref[s],a,m,2)
                if t==s:
                    need(sc==2*l*m*((8*a*a+m*m)*r*r-3*m*m*h*h) and ps==0,"same helicity")
                    transpose_errors+=sc!=-2*m**3*l*(3*h*h-r*r)
                    plus+=sc*l
                else:
                    need(sc==2*a*s*r*(6*m*m*h*h-(4*a*a+5*m*m)*r*r),"flip scalar")
                    need(ps==-2*p*r*((4*a*a-m*m)*r*r-2*m*m*h*h),"flip odd")
                    flip+=sc*r*s
                    odd+=ps*r
                total+=1
    need(transpose_errors>0,"wrong spin rotation")
    return row("massive",total,plus,flip,odd)


def jac(n,b):
    # Derivatives of v^(n+b) (v-1)^n in Rodrigues' formula
    return [(-1)**(n-k)*comb(n,k)*comb(n+k+b,n) for k in range(n+1)]


def multiply(A,B):
    H=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):
            H[i+j]+=x*y
    return H


def moment(A,n):
    return sum(F(x,i+1+n) for i,x in enumerate(A) if x)


def angular():
    p=jac(6,1)
    D=multiply([0,1,-1],p)
    waves=[[0]+jac(j-1,2) for j in range(1,9)]
    coefs=[(2*j+1)*moment(multiply(D,f),0) for j,f in enumerate(waves,1)]
    need(sum(coefs)==0 and sum(map(abs,coefs))==F(32,65),"unitarity budget")
    need(coefs[:4]==[0]*4,"lower waves")
    need(all(sum(c*f[i] for c,f in zip(coefs,waves) if len(f)>i)==D[i]
             for i in range(len(D))),"wave identity")
    need(all(moment(D,i)==0 for i in range(5)),"polynomial contact")
    need(all(moment(p,j)==0 for j in range(1,7)),"graviton pole")
    need(moment(D,-1)!=0 and moment(D,5)!=0 and moment(p,7)!=0,"adverse moments")
    L=lcm(*range(1,18))
    yield row("waves",*(1820*a for a in coefs[4:]),1820*sum(map(abs,coefs)))
    yield row("moment",L*moment(D,-1),L*moment(D,5),L*moment(p,7))


def residue():
    vals=[]
    for k,t in product(range(1,13),range(1,17)):
        for z,f,g in ((-k,[-6,t+9],(t+9)*k+6),(-k,[-2,t+3],(t+3)*k+2),
                      (k+1,[2*t+6,-2*t-9],3+(2*t+9)*k)):
            num=multiply([0,1,-1],multiply(f,f))
            r=sum(x*z**i for i,x in enumerate(num))
            need(r==-k*(k+1)*g*g,"residue sign")
            vals.append(r)
    return row("residue",len(vals),vals.count(0),sum(vals))


def integrate(num,z,n,reverse):
    """Integral of num divided by u^n where u=z+v or z+1-v.
    Returns exact coefficients of 1 and log(1+1/z)."""
    a,b=((1+z,-1) if reverse else (-z,1))
    constant=log=0
    for k in range(len(num)):
        term=sum(num[i]*comb(i,k)*a**(i-k)*b**k for i in range(k,len(num)))
        r=k-n+1
        if r:
            constant+=term*((1+z)**r-z**r)/r
        else:
            log+=term
    return constant,log


def integrals():
    D=multiply([0,1,-1],jac(6,1))
    kernel=[0]*7+[(-1)**k*comb(6,k) for k in range(7)]
    need(moment(kernel,0)==F(1,24024) and moment(kernel,1)*24024==F(8,15),
         "beta density")
    count=0
    for z,rho in product([F(1,4),F(1),F(4)],[F(1,1000),F(1,8)]):
        x=1/(1+2*z)
        L=2*sum(x**(2*i+1)/(2*i+1) for i in range(160))
        err=2*x**321/(321*(1-x*x))
        for rev,u in ((False,[-6*rho,1+9*rho]),(False,[-2*rho,1+3*rho]),
                      (True,[2+6*rho,-2-9*rho])):
            direct=integrate(multiply([0]+D,multiply(u,u)),z,1,rev)
            a,b=integrate(kernel,z,7,rev)
            root=1+z if rev else -z
            rem=-z*(1+z)*(u[0]+root*u[1])**2
            need(direct==(rem*a,rem*b),"exact scalar integral")
            need(a+b*L-abs(b)*err>0,"positive transform")
            if not rev:
                need(a+b*L-abs(b)*err>1/(24024*(z+F(8,15))**7),"strict Jensen")
            count+=1
    need(count==18,"integral checks")


def pi_bounds():
    def atan(q):
        a=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(20))
        return a,a+F(1,41*q**41)
    a,b=atan(5)
    c,d=atan(239)
    return 16*a-4*d,16*b-4*c


def interval(x,lo,hi):
    need(F(lo)<x<F(hi),(lo,hi))


def numerical():
    pi_lo,pi_hi=pi_bounds()
    M,m=2435*10**15,10**6
    F2=3*m*m*M*M
    S=F(M*M,103)
    for pi in [pi_lo,pi_hi]:
        c=1/(192*103*pi)
        need(62128<1/c<62129 and 6266080<1/(4*154*c*c)<6266081,
             "integer budget")
        interval(77*c,"0.00123937","0.00123938")
        interval(154*c,"0.00247874","0.00247875")
        need(F("0.00054630")**2<48*24*c**2<F("0.00054631")**2,"protected")
        need(F("0.00072018")**2<154*13*c**2<F("0.00072019")**2,"hidden")
        need(5468**4*10**36<16*pi*F2<5469**4*10**36,"low-energy pole control")
    need(23992**2*10**26<S<23993**2*10**26,"cut")
    ell=F(1,250000)
    for z in [F(1,4),F(251,250)]:
        need(z**3*(1+z)>ell*24024*(z+F(8,15))**7,"shell endpoint")
    # Witness for failure of pointwise angular positivity.
    D=multiply([0,1,-1],jac(6,1))
    need(any(sum(x*F(k,10)**i for i,x in enumerate(D))<0 for k in range(1,10)),
         "signed projection")
    total=0
    for j in range(12):
        s=S/4**j
        d=s-4*m*m
        rho=m*m/d
        need(0<rho<F(1,1000),"relativistic")
        # 1/beta=sqrt(1+4*rho) <= 1+2*rho
        scale=16*pi_hi*F2*(1+2*rho)/d**2
        bound=(F(16,65)*scale+5*rho/2)/ell
        total+=bound
        need(m*m*rho/(pi_lo*M*M)<F(1,10**40),"light pair")
        if j==0:
            interval(bound,"1.6614e-14","1.6615e-14")
        if j==7:
            interval(bound,"4.4571e-6","4.4572e-6")
            need(s/4<10**30<s and (ell-5*rho/2)>55227*scale,"shifted pair")
        if j==10:
            interval(total,"0.01947","0.01948")
        if j==11:
            interval(total,"0.3115","0.3116")
    need(S/4**11<(11716*10**10)**2 and S/4**12<(5858*10**10)**2,"bins")
    alpha=F(10**18-2,3)
    need((2+3*alpha)*m*m==10**30 and 4217**2*10**12<M*M/alpha<4218**2*10**12,
         "quartic deformation")
    print("Weight bounds at j=0, j=7 and summed j=0..11 are below 1.662e-14, 4.458e-6 and 0.3116.")


def expected():
    integrals()
    numerical()
    return [current(),*(completion(n) for n in range(2,5)),massive(),
            *angular(),residue(),row("fail",0)]


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    payload = check_receipt(meta,raw)
    trials = [("qemu_reaped", False),("elf","0"*64),("source","0"*64),
              ("kernel","0"*64),("serial","0"*64),("payload",payload[::-1])]
    for key,value in trials:
        try:
            check_receipt({**meta,key:value},raw)
        except ValueError:
            continue
        raise ValueError("damaged receipt accepted")
    return payload


def check_receipt(meta, raw):
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (13352 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U51 ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} payload and 6 receipt mutations.")
    print("PASS U51. Block completions, massive spinors and 18 exact angular integrals.")


if __name__=="__main__":
    main()
