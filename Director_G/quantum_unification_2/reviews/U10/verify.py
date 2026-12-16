import hashlib
import json
import re
from math import factorial, ceil
from itertools import product
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U10_Splittings"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()



def hull(points):
    def chain(values):
        stack=[]
        for x,y in values:
            while len(stack)>1:
                (a,b),(c,d)=stack[-2:]
                if (x-a)*(d-b)<(y-b)*(c-a):
                    break
                stack.pop()
            stack.append((x,y))
        return stack[:-1]
    p=sorted(set(points))
    return chain(p)+chain(p[::-1])


def scalar():
    # Order Q, U, E, D, L, H_u. Values of 30 b_i in SU(5) units.
    betas=[(1,15,10),(8,0,5),(6,0,0),(2,0,5),(3,5,0),(3,5,0)]
    casimir=list(map(Q,("2.1","1.6","0.6","1.4","0.9","0.9")))
    vectors=[]
    for j,(p,q,r) in enumerate(betas):
        x=Q(-5*p+3*q+2*r,30)
        y=Q(-p+3*q-2*r,6)
        vectors.append((x,y))
        yield 0,j,6*p,6*q,6*r,x,y,3000*casimir[j]
    v=vectors[:5]
    need(v==[(2,4),(-1,-3),(-1,-1),(0,-2),(0,2)],"weights")
    charge=(1,-4,6,2,-3)
    need(all(sum(z*h for z,h in zip(co,charge))==0 for co in zip(*v)),"Y trace")
    points=[]
    for n,z in enumerate(product((0,1),repeat=5)):
        m=tuple(reversed(z))
        exact=len(set(m[:3]))==len(set(m[3:]))==1
        a,b=(sum(i*j for i,j in zip(m,p)) for p in zip(*v))
        need((a==b==0)==exact,"corner cancellation")
        points.append((a,b))
        yield 1,n,a,b,int(exact)
    polygon=hull(points)
    need(set(polygon)=={(s*a,s*b) for s in (1,-1)
                       for a,b in ((2,6),(2,2),(1,5),(1,-1))},"hull")
    axes={(1,0):2,(-1,1):4,(-2,1):3,(-3,1):4}
    edges=set()
    for (a,b),(c,d) in zip(polygon,polygon[1:]+polygon[:1]):
        normals=[(s,t) for (s,t),h in axes.items() if abs(s*a+t*b)==h and s*(a-c)+t*(b-d)==0]
        need(len(normals)==1,"facet normal")
        edges.add(normals[0])
    need(edges==set(axes),"all facets")
    for s in range(-5,6):
        for t in range(3):
            if not t and s!=1:
                continue
            z=[s*x+t*y for x,y in v]
            h=sum(abs(k) for k in z)/2
            count=2**z.count(0)
            need(max(s*a+t*b for a,b in polygon)==h,"support")
            sums=[sum(a*(count if k>0 else count//2 if not k else 0)
                      for a,k in zip(col,z)) for col in zip(*v)]
            yield 2,s,t,h,count,*sums


def trajectory():
    for n in range(16,37):
        T=Q(n,25)
        r=(2+1/T)/12
        q=1-r
        u=1-2*r
        p=q*q/u
        h=q**4/u**3
        f=u/q**3
        need(p>=1 and h/p**2==1/u and p**3/h==q*q,"curve")
        need(f<=Q(32,27) and (f==Q(32,27))==(T==1),"interior support")
        g=12*n
        yield 3,n,p*u*g**2,u*g**2,h*u**3*g**4,u**3*g**4,f*q**3*g**3,q**3*g**3


def exp_enclosure(x):
    # Positive series and geometric upper bound on the tail.
    n=28
    s=sum(x**i/factorial(i) for i in range(n))
    return s,s+(x**n/factorial(n))/(1-x/(n+1))


def stress():
    # Rational bounds. 3.14 < pi < 22/7.
    need(exp_enclosure(Q("2.30"))[1]<10<exp_enclosure(Q("2.31"))[0],"log 10")
    lo=23/(16*Q(22,7)**2)
    hi=Q("23.1")/(16*Q("3.14")**2)
    need(Q(".14")<lo<hi<Q(".15"),"time")
    t=Q(".15")
    need(Q(".49")/(1-6*Q(".49")*t)<1 and Q("7.8")/(16*Q("3.14")**2)<Q(".05"),"gauge")
    g=Q(".05")
    C=list(map(Q,("2.1","1.6",".6","1.4",".9",".9")))
    q,u,e,d,l,h=[8*x*t*g**2 for x in C]
    A=2*(Q(13,15)+3+Q(16,3))*g*t
    extra=q+u+h+A*A
    need(extra<Q(".033"),"forcing")
    # Trial y_t(0)^2=4 reaches the far side of both targets.
    kmax=1-1/(1+48*Q(".14"))
    need(kmax>Q(".87") and Q(".64")+u<Q(".76")*kmax,"continuity bracket")
    dm=Q(ceil((3+extra)*10**6/12),10**6)
    q0,u0=1-dm,Q(1,2)+u
    ex2=q0**2/(u0*(1+u)**2*(1+e)**3)
    ey2=q0**4/(u0**3*(1+u)**6*(1+e)**3*(1+d)**6)
    need(u0<Q(".64") and ex2>Q("1.04")**2 and ey2>Q("1.50")**2,"universal run")
    a=Q(".64")
    U=Q(".0004")
    dmin=(a-U)/2
    dmax=dmin+u/2
    need(Q(".82")<6*dmin/(2*a+1+extra)<6*dmax/(2*a+1)<Q(".85"),"kappa")
    need(exp_enclosure(Q(1))[1]<3 and exp_enclosure(Q("18.4")*t)[1]<16,"growth")
    need(1/(12*t*16)>Q(".034") and Q(16,3)*Q(".49")>6*Q(".034"),"lower barrier")
    pmin=(2*a+1)*Q(".15")-A*A
    need(pmin>Q(".32") and u/t<4*Q(".034")*Q(".32"),"decreasing stop")
    qlow=a-dmax
    hlow=1-3*dmax
    need(hlow>0 and a>q>0,"positivity")
    ex2=qlow**2/(U*(a+e)*(1+e)**2*(1+u)**2)
    need(ex2>19**2>Q(3,2)**12,"projected escape")
    # Upper bound on the matched gaugino contribution in |L/m|<=2.
    need(Q(6,5)*4+Q(18,5)*2-Q(114,5)==Q("-10.8"),"initial derivative")
    yield (4,*(i*10**6 for i in (A,extra,dm,q0,u0,dmin,dmax,pmin,qlow,hlow)))


def reference():
    for row in (*scalar(),*trajectory(),*stress()):
        need(all(int(v)==v for v in row),"integer conversion")
        yield tuple(map(int,row))


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U10 ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("U10 fail 0", "U10 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    out=list(reference())
    need(len(out)==83,"row count")
    rows=["U10 "+" ".join(map(str,r)) for r in out]+["U10 fail 0"]
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print("Normalized hull",hull((a,b) for k,m,a,b,j in (r for r in out if r[0]==1)))
    print("Running bounds in millionths",out[-1][1:])
    print(f"PASS U10 | {len(out)} numeric records | {n} mutations rejected")


if __name__=="__main__":
    main()
