"""U89 portable host calculation. Python 3.10+, standard library. No file writes."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, combinations
from math import ceil, exp, log, pi
from pathlib import Path
import json
import runpy

HERE = Path(__file__).resolve().parent
U88 = runpy.run_path(str(HERE.parent / "U88" / "verify.py"))
A0 = (59.02, 29.585, 8.475)
W = (115, -333, 218)
MZ, FLOOR, GMIN, GMAX = 91.1876, 1000, 5*10**15, 12*10**18
C = (F(17, 10), F(3, 2), F(2))
TMIN, TMAX, DMIN = log(GMIN/MZ), log(GMAX/MZ), log(FLOOR/MZ)
R = range(3)
YLIST = (0, .25, .9)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def parse(nums):
    return tuple(F(int(i), int(j)) for i, j in zip(nums[::2], nums[1::2], strict=True))


def independent(rep, weyl):
    d, h, y = rep
    cas = (F(y*y, 60), F(h*h-1, 4), {1:F(0), 3:F(4,3), 6:F(10,3), 8:F(3)}[d])
    t = tuple(cas[i]*d*h/(1,3,8)[i] for i in R)
    b = tuple(z*(2 if weyl else 1)/3 for z in t)
    m = tuple(t[i]*((2 if weyl else 4)*cas[j] +
                    F(10 if weyl else 2,3)*(0,2,3)[i]*(i == j)) for i in R for j in R)
    return b + (dot(W, b),) + m


def import_data():
    logs = HERE / "logs"
    rec = json.loads((logs / "U89_Coefficients.json").read_bytes())
    serial = (logs / "U89_Coefficients.serial").read_bytes()
    need(rec["application"] == "U89_Coefficients" and rec["qemu_reaped"] is True, "receipt")
    need(rec["source"] == sha256((HERE / "U89_Coefficients.c").read_bytes()).hexdigest()
         and rec["serial"] == sha256(serial).hexdigest(), "hash")
    payload = rec["payload"]
    need(len(payload) == 55 and payload[-2:] == ["U89 chk 0","U89 fail 0"]
         and all(row.encode() in serial for row in payload), "serial")
    one, two = (parse(row.split()[2:]) for row in payload[:2])
    need(one == (F(41,10), F(-19,6), -7) and two ==
         (F(199,50), F(27,10), F(44,5), F(9,10), F(35,6), 12, F(11,10), F(9,2), -26), "SM")
    need(dot(W, one) == sum(W) == 0, "projection")
    cat = {}
    for row in payload[5:-2]:
        shape = row.split()
        rep = tuple(map(int, shape[2:5]))
        coeff = parse(shape[5:])
        need(shape[1] in ("F", "S") and coeff == independent(rep, shape[1] == "F"), "catalogue")
        if shape[1] == "F":
            cat[rep] = coeff[:3] + coeff[4:]
    need(len(cat) == 24 and all(float(x)==y for x,y in zip(U88["REF"],A0,strict=True)), "U88")
    rows, index = {}, {}
    for idx, B, _, units, raw, w, mat in U88["states"]():
        parts = tuple(tuple(n*x for x in cat[d,h,y]) for d,h,y,n in units)
        need(all(tuple(180*x for x in p[:3]) == tuple(r) for p,r in zip(parts,raw,strict=True)), "units")
        need(all(180*sum(p[i] for p in parts) == B for i in R), "universal")
        need(tuple(1800*sum(p[i] for p in parts) for i in range(3,12)) == tuple(mat), "matrix")
        rows[idx] = parts
        index[idx] = B
    return one + two, rows, index


SM, PARTS, BVAL = import_data()


@lru_cache(None)
def segments(idx, order, y, mode="full"):
    out, data = [], SM
    for k in (None,) + order:
        if k is not None:
            data = tuple(a+b for a,b in zip(data, PARTS[idx][k], strict=True))
        b, mat = data[:3], (SM if mode == "SM" else data)[3:]
        s = tuple(-float(z)/(2*pi) for z in b)
        c = tuple(s[i] + float(C[i])*y/(32*pi**3) for i in R)
        sign = {"full":-1, "SM":-1, "reverse":1, "linear":0}[mode]
        q = tuple(sign*float(z)/(8*pi*pi) for z in mat)
        out.append((s,c,q))
    return tuple(out)


def velocity(v, c, q):
    x, y, z = 1/v[0], 1/v[1], 1/v[2]
    return (c[0]+q[0]*x+q[1]*y+q[2]*z,
            c[1]+q[3]*x+q[4]*y+q[5]*z,
            c[2]+q[6]*x+q[7]*y+q[8]*z)


def advance(a, v, h):
    return a[0]+h*v[0], a[1]+h*v[1], a[2]+h*v[2]


def rk(seg, d, step=.125, initial=A0, diagnostics=False):
    a, low, ratio, delta, slopes = initial, min(initial), 0., [0.]*3, []
    for (s,c,q), dt in zip(seg,d,strict=True):
        v = velocity(a,c,q)
        if dt <= 0:
            slopes.append(v)
            continue
        start = a
        n = ceil(dt/step)
        h = dt/n
        if diagnostics:
            ratio = max(ratio, *(abs(v[i]/s[i]-1) if s[i] else float("inf") for i in R))
        for j in range(n):
            w = velocity(advance(a,v,h/2),c,q)
            x = velocity(advance(a,w,h/2),c,q)
            z = velocity(advance(a,x,h),c,q)
            a = tuple(a[i]+h/6*(v[i]+2*w[i]+2*x[i]+z[i]) for i in R)
            low = min(low, *a)
            if low < .1:
                raise ArithmeticError("pole guard")
            v = velocity(a,c,q)
            if diagnostics:
                ratio = max(ratio, *(abs(v[i]/s[i]-1) if s[i] else float("inf") for i in R))
        slopes.append(tuple((a[i]-start[i])/dt for i in R))
        for i in R:
            delta[i] += a[i]-start[i]-s[i]*dt
    return a, low, ratio, tuple(delta), slopes


def lin_solve(mat, rhs):
    n = len(rhs)
    a = [list(v)+[b] for v,b in zip(mat,rhs,strict=True)]
    for i in range(n):
        j = max(range(i,n),key=lambda k:abs(a[k][i]))
        a[i],a[j] = a[j],a[i]
        s = a[i][i]
        if abs(s)<1e-10:
            raise ArithmeticError("singular")
        a[i] = [x/s for x in a[i]]
        for k in range(n):
            if k != i:
                a[k] = [x-a[k][i]*y for x,y in zip(a[k],a[i])]
    return tuple(r[-1] for r in a)


def res(a):
    return a[0]-a[2], a[1]-a[2]


def active(slopes, constraints):
    rows = list(zip(*(res(s) for s in slopes)))
    rhs = [-z for z in res(A0)]
    for key,value in constraints:
        if key == "G":
            rows.append([1]*len(slopes))
        elif key == "a":
            rows.append([s[0] for s in slopes])
            value -= A0[0]
        else:
            rows.append([int(j == key) for j in range(len(slopes))])
        rhs.append(value)
    return lin_solve(rows,rhs)


def fit(seg, constraints, step=.25, initial=None):
    """Solve the two differences on a specified boundary. No exclusion on failure."""
    d = initial if initial is not None else active([s[0] for s in seg], constraints)
    def f(d):
        a = rk(seg,d,step)[0]
        return res(a)+tuple((sum(d) if k=="G" else a[0] if k=="a" else d[k])-v
                            for k,v in constraints)
    for loop in range(12):
        if min(d)<-1e-7 or sum(d)>46:
            raise ArithmeticError("outside cone")
        d = tuple(max(0.,v) for v in d)
        b = f(d)
        if max(map(abs,b))<1e-11:
            return tuple(0. if z<1e-10 else z for z in d)
        jac = []
        for j in range(len(d)):
            c = f(tuple(z + (1e-5 if i == j else 0) for i,z in enumerate(d)))
            jac.append([(u-v)*1e5 for u,v in zip(c,b)])
        dx = lin_solve(list(zip(*jac)),b)
        d = tuple(u-v for u,v in zip(d,dx))
    raise ArithmeticError("Newton unresolved")


E = runpy.run_path(str(HERE/"enclose.py"),init_globals={
    k: globals()[k] for k in ("SM","PARTS","C","GMIN","GMAX","FLOOR","MZ","lin_solve","need")
})
D = E["D"]
GL, GH = GMIN//10, GMIN*10
TL, TH = log(GL/MZ), log(GH/MZ)
STATES = U88["states"]()


def hierarchy(L):
    return "narrow" if L<=log(100) else "wide"


def distance(a,b):
    return max(abs(x-y) for x,y in zip(a,b,strict=True))


@lru_cache(None)
def linear(idx,low=GMIN,floor=FLOOR):
    """Direct enumeration, without first dropping a common contribution."""
    t = log(low/MZ)
    n = len(PARTS[idx])+1
    fl = log(floor/MZ)
    cuts = [(k,fl if k==0 else 0) for k in range(n)] + [("G",t),("G",TMAX),("a",5)]
    vertices = []
    for o in permutations(range(n-1)):
        seg = segments(idx,o,0,"linear")
        for face in combinations(cuts,n-2):
            try:
                d = active([s[0] for s in seg],face)
            except ArithmeticError:
                continue
            if min(d)<-1e-9 or d[0]<fl-1e-9 or not t-1e-9<=sum(d)<=TMAX+1e-9:
                continue
            d = tuple(max(x,0.) for x in d)
            if A0[0]+dot(d,[s[0][0] for s in seg]) < 5-1e-9:
                continue
            a,mininv = rk(seg,d,.125)[:2]
            if mininv<5-1e-9:
                continue
            need(max(map(abs,res(a)))<1e-8,"linear RK")
            vertices.append((sum(d[1:-1]),sum(d),a[0],o,d))
    truth,z = U88["decision"](STATES[idx][4],lower=low,floor=U88["MZ"] if floor==MZ else floor)
    if not vertices:
        need(truth=="excluded","missed U88 solution")
        return truth,None
    best = min(vertices,key=lambda x:(round(x[0],9),x[4][-1]))
    need(truth==hierarchy(best[0]) and z is not None and
         abs(best[0]-2*pi*float(z[0]))<1e-7,"U88 width")
    rows = []
    for L,T,a,o,d in vertices:
        error = distance((L,T,a),(2*pi*float(z[0]),2*pi*float(z[1]),float(z[2])))
        mass_logs = [0]*len(o)
        for j,k in enumerate(o):
            mass_logs[k] = sum(d[j+1:])
        if max(error,distance(mass_logs,[2*pi*float(v) for v in z[3]])) < 1e-7:
            rows.append((L,T,a,o,d))
    need(rows,"U88 central representative")
    return truth,rows[0]


def cap(idx,y):
    """Minimum inverse coupling at G from the final all-active segment, if present."""
    s,c,q = segments(idx,tuple(range(len(PARTS[idx]))),y)[-1]
    return max(-sum(q[3*j:3*j+3])/(.3*abs(s[j])+c[j]-s[j]) for j in R)


def face(idx,y,low,floor):
    """Reproducible near-active faces for upper bounds. Small slack for certification."""
    g = ("G",log(low/MZ)+1e-5)
    f = (0,log(floor/MZ)+1e-5)
    a = ("a",cap(idx,y)+.002)
    if idx==0:
        return "201",(f,(2,0)),(2.4,18,0,10)
    if idx==4:
        return "102",(g,(3,0)),(2,1.9,25.43,0)
    if idx==5:
        return "021",(g,(3,0)),None
    if idx==7:
        return ("102" if low==GL else "120"),(g,f),None
    if idx==8:
        return "120",((1,0),a),None
    if idx==9:
        return "102",(g,a),None
    if idx==10:
        return "021",(g,(3,3.5)),(22,1.5,2,3.5)
    if idx in (11,12) and low==GL:
        return ("210" if idx==11 else "201"),((2,0),a),(20,2.5,0,7.3)
    if idx==11:
        return "210",(g,a),(22,.01,2.7,6.9)
    need(idx==12, "unknown face")
    return "021",(g,a),None


def refine(seg,p,seed):
    first = fit(seg,p,.16,seed)
    d = fit(seg,p,.08,first)
    out,again = (rk(seg,z,h,diagnostics=True) for z,h in ((d,.08),(first,.16)))
    def values(x,b):
        return (*x,sum(x),sum(x[1:-1]),*b[0],b[1],b[2],*b[3])
    change = distance(values(d,out),values(first,again))
    need(change<1e-6 and max(map(abs,res(out[0])))<1e-9, "step check")
    return d,out,change


@lru_cache(None)
def witness(idx,y,low,floor):
    tag,p,seed = face(idx,y,low,floor)
    o = tuple(map(int,tag))
    seg = segments(idx,o,y)
    d,out,err = refine(seg,p,seed)
    a,m,r,delta,_ = out
    free = tuple(j for j,t in enumerate(d) if t>1e-4)[:2]
    cert = E["certify"](idx,o,y,d,low,floor,free)
    limit,bound,margin,test = cert
    need(r<.30 and m>=5 and bound*10<3*D, "validity")
    upper = -(-limit*1000000//D)/1000000
    need(test<1 and m+1e-5>=margin/D, "certificate")
    return (tag,",".join(str(k) for k,v in p),d,a[0],1/m,r,delta,upper,bound/D,
            "".join(map(str,free)),test,err)


def numbers(items):
    return ",".join("%.7f"%z for z in items)


def target(idx,y,low,floor,lower):
    tag,bind,d,a,peak,r,delta,upper,bound,free,test,err = witness(idx,y,low,floor)
    result = "narrow" if upper<log(100) else ("wide" if lower>log(100) else "unresolved")
    need(result!="unresolved" and upper>lower,"bracket")
    print("%2d %4d %.2f %-6s (%.3f,%.6f] %s %s %s %.7e %.6f %.6f %.7f %s %s %.6f %.7f"%
          (idx,BVAL[idx],y,result,lower,upper,tag,bind,numbers(d),MZ*exp(sum(d)),a,peak,r,
           numbers(delta),free,test,bound))
    return err


def adverse(idx,y,mode="full",x=0):
    # Numerical only. Keep the maximal-mass interval fixed, switching order at ties.
    low = GL if idx==9 else GMIN
    _,row = linear(idx,low)
    o,d = row[3:]
    a,b,c = o
    anchors = [(o,d),((b,a,c),(d[0],0.,d[2],d[3]))]
    for order,trial in anchors:
        seg = segments(idx,order,y,mode)
        p = (("G",log(low/MZ)),(3,x))
        try:
            initial = (max(2.5,trial[0]-x),trial[1],trial[2],x)
            u,out,err = refine(seg,p,initial)
        except ArithmeticError:
            continue
        a,m,r,delta,_ = out
        need(m>5 and u[0]>=DMIN,"adverse domain")
        return order,u,a[0],1/m,r,delta,err
    raise ArithmeticError("adverse root unresolved")


# Lower cuts are rounded, deliberately weaker than the numerical best faces.
# Each is proved independently, never inferred from convergence.
CUTS = {
    GL: {0:17.75,4:26.,5:20.05,7:12.44,8:(9.400,9.397,9.35),9:14.0,
         10:3.58,11:2.30,12:2.40},
    GMIN: {7:25.26,8:(9.400,9.397,9.35),11:(2.70,2.695,2.69),12:(4.50,4.50,4.51)},
    GH: {12:10.4},
}


def checked(idx,y,cut,low,floor,refine=0,**kw):
    n,bad = E["prove"](idx,y,cut,low,floor,refine=refine,**kw)
    need(bad is None, f"unresolved i={idx},y={y},L<={cut},G>={low},floor={floor},box={bad}")
    return n


def lower_bound(idx,y,low,floor):
    r = CUTS[low][idx]
    if floor==FLOOR and idx==7:
        return 25.75 if low==GMIN else 12.78
    return r[YLIST.index(y)] if isinstance(r,tuple) else r


def gaps():
    print("Integer outer covers: checked cuts, y2=0,.25,.90 unless a continuous range is stated.")
    for idx in (0,1,2,3,4,5,6,9):
        low = 4*10**15 if idx==9 else GMIN
        n = checked(idx,(0,.9),None,low,MZ,trust=False)
        print(f"raw-empty {idx} G>={low} floor=MZ a>=5 y2=[0,.90] nodes={n}")
    for idx in (*range(7),9,10):
        low = 13*10**14 if idx==9 else GMIN
        n = checked(idx,(0,.9),None,low,MZ,minimum=3)
        print(f"trusted-empty {idx} G>={low} floor=MZ a>=3 y2=[0,.90] nodes={n}")
    n = [checked(9,y,None,105*10**13,FLOOR,5) for y in YLIST]
    print(f"trusted-empty 9 G>=1050000000000000 floor=1000 nodes={n}")
    for low,ids in ((GL,(1,2,3,6)),(GH,(7,8,11))):
        for idx in ids:
            n = checked(idx,(0,.9),None,low,MZ,refine=4)
            print(f"trusted-empty {idx} G>={low} floor=MZ y2=[0,.90] nodes={n}")
    n = sum(checked(4,y,None,GL,FLOOR,6) for y in YLIST)
    print(f"trusted-empty 4 G>={GL} floor=1000 nodes={n}")
    for low in (GMIN,GL,GH):
        for idx in CUTS[low]:
            if low==GMIN and idx==8:
                continue  # GL already includes this stronger G cut
            refine = (20 if idx==8 else 12 if low==GMIN and idx in (11,12) else 6)
            for floor in ((MZ,FLOOR) if idx==7 else (MZ,)):
                cuts = [lower_bound(idx,y,low,floor) for y in YLIST]
                nodes = [checked(idx,y,z,low,floor,refine) for y,z in zip(YLIST,cuts)]
                print(f"L>{cuts} ID={idx} G>={low} floor={floor} mesh={refine} nodes={nodes}",flush=True)
    for idx,capL in ((11,None),(12,4.606)):
        nodes = [checked(idx,y,capL,GMIN,MZ,6,permille=280) for y in YLIST]
        print(f"stress rho<=.280 empty ID={idx} L<={capL} G>={GMIN} floor=MZ nodes={nodes}")


def panel():
    maxerr = 0
    for low in (GMIN,GL,GH):
        for floor in (FLOOR,MZ):
            print(f"\nG_min {low} M_floor {floor} order=unit indices in ascending mass")
            print("ID B y2 status (L_low,L_high] order face d0,d1,d2,d3 G aG peakAlpha rho delta_a free inclusion rho_box")
            for idx in range(13):
                for y in YLIST:
                    if idx not in CUTS[low] or (low==GL and idx==4 and floor==FLOOR):
                        verdict = "raw-empty" if low>=GMIN and idx in (*range(7),9) else "trusted-empty"
                        print("%2d %4d %.2f %s -"%(idx,BVAL[idx],y,verdict))
                        continue
                    use_floor = floor if idx in (0,4,7) else FLOOR
                    gap = lower_bound(idx,y,low,floor)
                    maxerr = max(maxerr,target(idx,y,low,use_floor,gap))
    return maxerr


def seeds():
    print("One-loop direct full-space / U88 comparison. L, T, a_G, order, d")
    for i in PARTS:
        _,_,_,units,_,_,_ = STATES[i]
        print("units",i," ".join(",".join(map(str,u)) for u in units))
    for low in (GMIN,GL,GH):
        for floor in (FLOOR,MZ):
            labels = []
            for i in PARTS:
                label,row = linear(i,low,floor)
                labels.append(label[0])
                if row and low==GMIN and floor==FLOOR:
                    print(i,label,numbers(row[:3]),"".join(map(str,row[3])),numbers(row[4]))
            print("U88",low,floor,"".join(labels))


def sensitivities():
    changes = []
    print("\nNumerical controls at fixed spectra, y2=.25. Signed residuals (a1-a3,a2-a3)")
    print("ID centre full SM-B-only reverse-B endpoint-null input-plus1 common-lowering1")
    for idx in PARTS:
        k = len(PARTS[idx])
        if idx in (7,8,11,12):
            tag,_,d,*_ = witness(idx,.25,GMIN,FLOOR)
            o = tuple(map(int,tag))
            centre = "fit"
        else:
            d = (TMIN-1,)+(0.,)*(k-1)+(1.,)
            o = tuple(range(k))
            centre = "equal"
        def run(mode,initial=A0,dt=d):
            seg = segments(idx,o,.25 if mode!="linear" else 0,mode)
            u = rk(seg,dt,.08,initial)[0]
            changes.append(distance(u,rk(seg,dt,.16,initial)[0]))
            return u
        a,b,c = (run(mode) for mode in ("full","SM","reverse"))
        inp = tuple(z+1 for z in A0)
        moved = (d[0]-1,*d[1:-1],d[-1]+1)
        one = res(run("linear"))
        post = res(tuple(z+1 for z in a))
        null = distance(res(a),post)
        need(max(null,distance(one,res(run("linear",inp))),
                 distance(one,res(run("linear",dt=moved))))<1e-9,"universal shift")
        pre = res(run("full",inp))
        mass = res(run("full",dt=moved))
        if idx==12:
            need(distance(pre,res(a))>.001 and distance(mass,res(a))>.01,"lost nonlinear response")
        print(idx,centre,numbers(res(a)),numbers(res(b)),numbers(res(c)),"<1e-9",numbers(pre),numbers(mass))
    print("\nNewton from U88 faces, numerical. ID y2 mode order G=Gmin d L aG peakAlpha rho flag delta_a")
    for idx in (7,8,9,10,11,12):
        for y in YLIST:
            modes = ["full"]
            if idx!=9 and y==.25:
                modes.extend(("SM","reverse"))
            for mode in modes:
                for shift in ([0,13] if idx==10 and mode=="full" else [0]):
                    o,d,a,peak,r,delta,err = adverse(idx,y,mode,shift)
                    changes.append(err)
                    if idx==10 and shift:
                        need(sum(d[1:-1])<log(100) and r>1.4,"adverse narrow point")
                    print(idx,y,mode,"".join(map(str,o)),GL if idx==9 else GMIN,numbers(d),
                          "%.7f %.6f %.6f %.6f"%(sum(d[1:-1]),a,peak,r),
                          "untrusted" if r>.30 else "sample-pass",numbers(delta))
    print("\nSecondary certified boxes: ID y2 order d upperL upperRho")
    for idx in (11,12):
        for y in YLIST:
            tag,_,seed = face(idx,y,GMIN,FLOOR)
            o = tuple(map(int,tag))
            p = (("G",TMIN+1e-5),(1,0) if idx==11 else ("a",cap(idx,y)+.34))
            d,out,err = refine(segments(idx,o,y),p,seed)
            changes.append(err)
            l,r,m,u = E["certify"](idx,o,y,d,GMIN,FLOOR,(0,2))
            need(l<D*4.6 and (idx!=12 or r*1000<292*D),"robust margin")
            print(idx,y,tag,numbers(d),"%.6f %.6f"%(-(-l*10**6//D)/1e6,-(-r*10**6//D)/1e6))
    print("\nBeyond the U88 ceiling, G>=9.10e14. ID y2 order d upperL upperRho")
    for y in YLIST:
        o = (1,0,2)
        p = (("G",log(91*10**13/MZ)+1e-5),(3,.5))
        d,out,err = refine(segments(9,o,y),p,[4,8,16,.5])
        changes.append(err)
        l,r,m,test = E["certify"](9,o,y,d,91*10**13,FLOOR,(0,1))
        print(9,y,"102",numbers(d),"%.6f %.6f"%(-(-l*10**6//D)/1e6,-(-r*10**6//D)/1e6))
    print("\nAdverse certified boxes: ID y2 order d upperL lowerRho")
    for idx,x in ((8,0),(10,13),(11,0)):
        for y in YLIST:
            o,d,*_ = adverse(idx,y,x=x)
            u,out,err = refine(segments(idx,o,y),(("G",TMIN+1e-5),(3,x)),d)
            changes.append(err)
            l,r,m,test = E["certify"](idx,o,y,u,GMIN,FLOOR,(0,1),adverse=True)
            need(idx!=10 or l*1000<4515*D and r*100>147*D, "adverse controls")
            print(idx,y,"".join(map(str,o)),numbers(u),"%.6f %.6f"%(-(-l*10**6//D)/1e6,
                                                                   (r*10**6//D)/1e6))
    return max(changes)


def controls():
    need(dot(W,C)==132 and len(PARTS)==13,"inputs")
    contrast = tuple(sum(p[3+j]-p[9+j] for p in PARTS[9]) for j in R)
    need(contrast==(0,F(36,5),-F(936,5)),"nonlinear common direction")
    # Check the interval primitive against explicit endpoint products.
    grid = (-10**20-71,-D,-453,0,439,D,10**19+144)
    boxes = list(combinations(grid,2))+[(x,x) for x in grid]
    for x,y in boxes:
        for u,v in boxes:
            a,b = E["times"](x,y,u,v)
            values = (x*u,x*v,y*u,y*v)
            need(a==min(values)//D and b==-(-max(values)//D),"interval product")
    # Independent alternating-series bound for the pi enclosure.
    def atan(x):
        z = sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(36))
        return z,z+F(1,73*x**73)
    a,b = atan(5)
    c,d = atan(239)
    need(E["PI_LO"]<16*a-4*d<16*b-4*c<E["PI_HI"], "pi")
    # Mutate a certified centre. Even the nearby one-loop intuition must not pass by fiat.
    idx,y = 12,.25
    tag,_,d,*_ = witness(idx,y,GMIN,FLOOR)
    order = tuple(map(int,tag))
    try:
        E["certify"](idx,order,y,(d[0]+.001,*d[1:]),GMIN,FLOOR,(0,1))
    except ValueError as exc:
        need(str(exc)=="fixed point","wrong mutation detector")
    else:
        raise ValueError("perturbed root passed")
    # Every certified point must survive an independent outward contraction on its root box.
    survivors = 0
    for low in (GMIN,GL,GH):
        for idx in CUTS[low]:
            for floor in ((MZ,) if idx==4 else (FLOOR,MZ) if idx in (0,7) else (FLOOR,)):
                for y in YLIST:
                    tag,_,d,_,_,_,_,_,_,free,_,_ = witness(idx,y,low,floor)
                    order = tuple(map(int,tag))
                    v,case = E["prepare"](idx,order,y,low,floor)
                    for j,t in enumerate(d):
                        h = 10**12 if str(j) in free else 0
                        v[j] = (round(t*D)-h,round(t*D)+h)
                    need(E["tighten"](v,*case,count=6),"certificate/cover conflict")
                    survivors += 1
    print("controls Machin, 784 products, perturbed root rejected, surviving boxes",survivors)


def main():
    print("U89 host | natural logs | GeV | central a(MZ) =",A0)
    print("48 guest spin/representation rows checked against indices. 13 unit lists and matrices checked.")
    seeds()
    worst = max(panel(),sensitivities())
    need(worst<1e-6,"halving")
    print("\nstep .16 -> .08, compared observables moved by <1e-6")
    controls()
    gaps()
    print("PASS U89 host")


if __name__=="__main__":
    main()
