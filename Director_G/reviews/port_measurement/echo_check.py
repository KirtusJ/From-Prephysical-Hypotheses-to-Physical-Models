"""P81. Enclosed propagators using python-flint 0.9.0, independent of guest."""
from pathlib import Path
from itertools import product
import sys
from flint import acb, acb_mat, arb, ctx
ctx.prec = 160
Q = acb_mat([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]])
H = acb_mat([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
X = acb_mat([[0,1],[1,0]])
Z = acb_mat([[1,0],[0,-1]])
pi = arb.pi()
J = acb(0,-1)
arms = [(559,1750,2941,4059,5250,6441),
        (700,1748,2798,4202,5252,6300),
        (921,1892,2721,4279,5108,6079)]
polarity = [-1,1,1,1,1,-1]


def need(condition,name):
    if not condition:
        raise ValueError(name)


def word(h,q,centres,width,signs):
    a = 0
    u = (h*0).exp()
    for t,s in zip(centres,signs,strict=True):
        end = t-width//2
        need(end>a,"overlap")
        u = (h*(J*(end-a)/1000)).exp()*u
        u = (h*(J*width/1000)+q*(J*s*pi/2)).exp()*u
        a = t+width//2
    return (h*(J*(7000-a)/1000)).exp()*u


def four(j,d,s):
    v = acb_mat([[1,0],[s,0],[0,1],[0,s]])
    a = (v.transpose()*word(H,Q,arms[j],d,polarity)*v)/2
    m = a.conjugate().transpose()*a
    x,y,z = m[0,0].real,m[1,1].real,m[0,1]
    centre = (x+y)/2
    if d:
        radius = (((x-y)/2)**2+abs(z)**2).sqrt()
    else:
        radius = abs((x-y)/2)+abs(z)
    lo,hi = centre-radius,centre+radius
    lower,upper = {0:[('0.9999998','1.0000001'),('.5010','.5012'),('0','.0000015')],
                    20:[('.99982','.99986'),('.5008','.5023'),('0','.00105')]}[d][j]
    need(lo>arb(lower) and hi<arb(upper),"compression bound")
    print("spectrum",j,d,s,lo.str(10),hi.str(10))
    return [x,y,z.real,z.imag]


def spinor(w,centres,signs):
    # Top row of SU(2) throughout. Apply ideal free precession between
    # the edges of finite square pulses, retaining drift in each pulse.
    v = w/50
    angle = ((pi/2)**2+v**2).sqrt()
    s,c = angle.sin_cos()
    f = acb(c,-s*v/angle)
    g = acb(0,-s*pi/(2*angle))
    a,b = acb(1),acb(0)
    first = 0
    for t,p in zip(centres,signs,strict=True):
        z = (J*w*(t-10-first)/1000).exp()
        a,b = z*a,z*b
        a,b = f*a-p*g*b.conjugate(),f*b+p*g*a.conjugate()
        first = t+10
    z = (J*w*(7000-first)/1000).exp()
    return z*a,z*b


def contrast(i,signs=polarity):
    w = arb(i)/1000
    a,b = spinor(w,arms[0],signs)
    f,g = spinor(w,arms[2],signs)
    x,y = abs(a-f),abs(b-g)
    return x*x+y*y


def attacks():
    # An unbounded detuning invalidates the finite-pulse estimate.
    w = arb(89302)/1000
    v = acb_mat([[1],[1]])
    high = []
    for centre in arms:
        a = word(Z*w,X,centre,20,polarity)
        high.append(abs((v.transpose()*a*v)[0,0]/2)**2)
    need(high[0]-high[2]>arb(".983"),"high frequency")
    print("outside band",*[a.str(11) for a in high])
    # Three field intervals, one global start trigger. No choice dependence.
    for j,centre in enumerate(arms):
        signs = []
        ops = [(t,J*q*pi/2*X) for t,q in zip(centre,polarity)]
        for t,h in zip((200,620,750),(2,1,1)):
            need(min(abs(t-c) for c in centre)>10,"kick overlap")
            signs.append((-1)**sum(c<t for c in centre))
            ops.append((t,J*h*pi/8*Z))
        u = (Z*0).exp()
        for _,op in sorted(ops):
            u = op.exp()*u
        p = abs((v.transpose()*u*v)[0,0]/2)**2
        need(abs(p-(1-arb(j)/2))<arb("1e-30"),"timed rival")
        yield ["FIELD",j,*signs,2*signs[0]+signs[1]+signs[2]]


def peer():
    # Independent five-pulse suggestion. Exact x^2-2y^2 = -1
    for x,y in [(7,5),(41,29),(239,169),(1393,985)]:
        need(x*x-2*y*y==-1,"Pell")
        eps = x*arb(2).sqrt()-2*y
        need(eps<0,"Pell sign")
        t = pi*x/4
        e = (H*(J*t)).exp()
        a = e*Q*e*e*Q*e
        u = a*Q*a
        bound = (2*pi*eps)**2
        for s in (-1,1):
            v = acb_mat([[1,0],[s,0],[0,1],[0,s]])
            m = v.transpose()*u*v/2
            value = sum(abs(z)**2 for z in m.entries())/2
            need(value<bound,"Pell return")
        print("Pell",x,y,value.str(9),bound.str(9))

def compare_sources():
    import csv
    import re
    here = Path(__file__).resolve().parent
    header,*schedule = csv.reader((here/"echo_schedule.csv").read_text(encoding="utf8").splitlines())
    need(len(schedule)==3 and header[-1]=="total_ticks","table length")
    c = (here/"echo.c").read_text(encoding="utf8")
    lean = (here/"Echo.lean").read_text(encoding="utf8")
    need("sign[6]={-1,1,1,1,1,-1}" in c,"polarity")
    for j,row in enumerate(schedule):
        arm,d,s,*centres,total = row
        need(arm=="RMF"[j] and d=="20" and total=="7000" and
             s=="-++++-" and tuple(map(int,centres))==arms[j],"table timing")
        w = [0]+list(arms[j])+[7000]
        z = [b-a for a,b in zip(w,w[1:])]
        need(sum(z[::2])==sum(z[1::2])==3500 and z==z[::-1],"balance")
        need("{"+",".join(map(str,z))+"}" in c,"C schedule")
        need("seq u q "+" ".join(map(str,z[:4]))+" = 1" in lean,"Lean schedule")
    need(not re.search(r"\b(sorry|admit|axiom|native_decide)\b",lean),"Lean placeholder")


def run():
    compare_sources()
    rows = []
    for j,d,s in product(range(3),(0,20),(-1,1)):
        rows.append(["GRAM",j,d,s,*four(j,d,s)])
    vals = [contrast(i) for i in range(2001)]
    for i in (0,1,773,1191,2000):
        for j in (0,2):
            w = arb(i)/1000
            direct = word(Z*w,X,arms[j],20,polarity)
            a,b = spinor(w,arms[j],polarity)
            need(abs(a-direct[0,0])+abs(b-direct[0,1])<arb("1e-30"),"spinor")
    mx = max(range(len(vals)),key=lambda i:float(vals[i]))
    need(all(v<arb(".023")**2 for v in vals),"spin mesh")
    need(contrast(2000,[1]*6)>arb(".125")**2,"phase control")
    print("mesh peak",mx,vals[mx].sqrt().str(11))
    rows.extend(["SPIN",i,vals[i]] for i in range(0,2001,100))
    peak = max(range(0,2001,10),key=lambda i:float(vals[i]))
    need(all(i==peak or vals[peak]>vals[i] for i in range(0,2001,10)),"grid ambiguity")
    rows.append(["SCAN",201,peak,vals[peak]])
    rows.extend(attacks())
    peer()
    for m in (185,160):
        p = (-2*256*(arb(m)/1000)**2).exp()
        need(p<arb('2.46e-8' if m==185 else '2.04e-6'), 'tail')
        print("one-sided bound",m,p.str(9))
    if len(sys.argv)>1:
        text = Path(sys.argv[1]).read_text(encoding="utf8",errors="replace").splitlines()
        need(sum("Research ended DONE: exit 0 " in s for s in text)==1 and
             not any(s.startswith(("FAIL ","Research ended FAILED","Research ended FAULT",
                                   "KERNEL STOPPED:")) for s in text),"guest status")
        data = [s.split() for s in text if s.startswith(("GRAM ","SPIN ","SCAN ","FIELD "))]
        need(len(data)==len(rows)==37,"row count")
        diff = 0.0
        for line,expected in zip(data,rows,strict=True):
            for a,b in zip(line,expected,strict=True):
                if isinstance(b,arb):
                    error = abs(int(a)-b*1000000)
                    need(error<2,"guest precision")
                    diff = max(diff,float(error))
                else:
                    need(a==str(b),"guest labels")
        print("PASS 37 guest rows, maximum difference in ppm",round(diff,6))
    print("PASS spin mesh, both signs, finite pulses, adverse fields and outside-band rival")


if __name__=="__main__":
    run()
