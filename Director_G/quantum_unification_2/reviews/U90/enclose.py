"""U90 outer covers. Integer products and coefficient boxes are shared with U89."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, combinations

for name in ("add","neg","divide","along","inverse","times","tensor","lower","upper","magnitude",
             "logbox","fracbox","model","PI_LO","PI_HI","rates","contract","duration_cuts","prepare",
             "DD","A","weighted","taylor","tangent","padded","restricted_averages"):
    globals()[name] = E[name]
I = range(3)
ZERO = (0,0)
ALL = (5*D,100*D)
LOG = logbox(2,1)


def shiftbox(k):
    return [ZERO,LOG,neg(LOG)][k]


def intersect(a,b):
    return max(a[0],b[0]),min(a[1],b[1])


def negate_row(r):
    return [neg(z) for z in r]


def trace(v,k):
    """Effective lengths e, offsets e-d, and displacements r at the ordered mass steps."""
    z = shiftbox(k)
    e, offsets = [], []
    r = [ZERO]
    for j in (1,2,3):
        r.append(tuple(min(z[i],sum(v[l][i] for l in range(j,4))) for i in (0,1)))
    r.append(ZERO)
    for j in range(4):
        diff = add(r[j+1],neg(r[j]))
        if k==1 and j:
            diff = max(diff[0],-v[j][1]),min(0,diff[1])
        duration = add(v[j],diff)
        e.append((max(0,duration[0]),duration[1]))
        offsets.append(diff)
    return e,offsets,r[1:]


@lru_cache(None)
def case(idx,o,y,kind,mode="full"):
    data,duals = model(idx,o,y,mode)
    # kind = (G0,0), (G1,percent), (G2,b_star). G2 includes the b*=0 control.
    rule,z = kind
    floor = F(str(z))/(2*PI_LO) if rule=="G2" else F(0)
    den = upper(floor*F(3,10))
    blocks = [(c,q,top,tuple(max(den,b) if rule=="G2" else 10*D for b in cut))
              for c,q,top,cut in data]
    slopes = [[add(x,neg(t)) for x,t in zip(c,top)] for c,q,top,cut in blocks]
    steps = [[add(x,neg(t)) for x,t in zip(slopes[k+1],slopes[k])] for k in I]
    cap = 5*D
    if rule=="G2":
        c,q,top,cut = blocks[-1]
        for i in I:
            cap = max(cap,(-sum(b for a,b in q[i]))*D//(cut[i]+top[i][1]))
    return blocks,slopes,steps,directions(blocks,slopes),cap


def envelope(x,y,t,r):
    """Hull of two endpoints, enlarged where a velocity can change sign."""
    out = []
    for (a,b),(c,d),(l,h) in zip(x,y,r):
        pad = -(-max(0,min(-l,h))*t[1]//D)
        out.append((max(ALL[0],min(a,c)-pad),min(ALL[1],max(b,d)+pad)))
    return out


def mean_bounds(x,y,t,whole,r):
    # Jensen lower bound. Upper bound by convex secant on the full range.
    out = []
    for (l,h),(u,v),(a,b),s in zip(x,y,whole,r):
        dl,dh = tensor(t,s)
        vmin = max(2*a,2*l+dl,2*u-dh)
        vmax = min(2*b,2*h+dh,2*v-dl)
        if vmin>vmax:
            return None
        out.append((2*DD//vmax,-(-DD*(2*(a+b)-vmin)//(2*a*b))))
    return out


def physical_path(v,obj,k,knots,count):
    blocks,slopes,steps,dirs,cap = obj
    lengths,offsets,r = trace(v,k)
    if lengths[-1][0]>0:
        v[-1] = intersect(v[-1],(cap,100*D))
        if v[-1][0]>v[-1][1]:
            return None
    jumps = [[tensor(z,w) for z in row] for row,w in zip(steps,r)]+[[ZERO]*3]
    knots[-1] = [v[-1]]*3
    above = [None]*4
    for j in (0,1,2,3,3,2,1,0):
        x = knots[j]
        y = [intersect(ALL,add(a,neg(b))) for a,b in zip(knots[j+1],jumps[j])]
        t = lengths[j]
        if any(l>h for l,h in y):
            return None
        if not t[1]:
            speed = [ZERO]*3
        else:
            block = blocks[j]
            speed = rates(block,inverse([ALL]*3),True)
            if speed is not None:
                speed = rates(block,inverse(envelope(x,y,t,speed)),True)
            if speed is not None and t[0] and (rates(block,inverse(x),True) is None
                                               or rates(block,inverse(y),True) is None):
                return None
            if speed is None:
                if t[0]:
                    return None
                speed = [ZERO]*3
                lengths[j] = ZERO
                offsets[j] = neg(v[j])
        for i,s in enumerate(speed):
            dr = tensor(t,s)
            y[i] = intersect(y[i],add(x[i],dr))
            x[i] = intersect(x[i],add(y[i],neg(dr)))
            if x[i][0]>x[i][1] or y[i][0]>y[i][1]:
                return None
            knots[j+1][i] = intersect(knots[j+1][i],add(y[i],jumps[j][i]))
        above[j] = y
    l,h = max(a for a,b in knots[-1]),min(b for a,b in knots[-1])
    if l>h:
        return None
    v[-1] = l,h
    av = []
    for j,(t,bl) in enumerate(zip(lengths,blocks)):
        if t[1]==0:
            av.append([ZERO]*3)
            continue
        x,y = knots[j],above[j]
        speed = rates(bl,inverse([ALL]*3),True)
        whole = envelope(x,y,t,speed)
        speed = rates(bl,inverse(whole),True)
        if speed is None or rates(bl,inverse(x),True) is None or rates(bl,inverse(y),True) is None:
            if t[0]:
                return None
            av.append([ZERO]*3)
            offsets[j] = neg(v[j])
            continue
        whole = envelope(x,y,t,speed)
        avg = mean_bounds(x,y,t,whole,speed)
        if avg is None:
            return None
        if count and all(l*h>=0 for l,h in speed):
            avg = restricted_averages(bl,x,y,speed,t,count,avg)
            if avg is None or any(l>h for l,h in avg):
                if t[0]:
                    return None
                avg = [ZERO]*3
                offsets[j] = neg(v[j])
        av.append(avg)
    return av,offsets

def directions(segments,slopes):
    # Any integer weights are valid. Binary64 supplies only directions to try.
    n = len(segments)
    mid = lambda v: (v[0]+v[1])/(2*D)
    mat = [tuple(mid(c[i])+sum(mid(z) for z in q[i])/30 for i in I)
            +(-1,-int(0<j<n-1)) for j,(c,q,_,_) in enumerate(segments)]
    mat.extend(((0,0,0,1,0),(0,0,0,0,1),(-1,-1,-1,0,0)))
    directions = set()
    for indices in combinations(range(n+3),4):
        for k in range(5):
            try:
                w = lin_solve([mat[j] for j in indices]+[tuple(int(j==k) for j in range(5))],
                              (0,0,0,0,1))
            except ArithmeticError:
                continue
            scale = D/max(map(abs,w))
            directions.add(tuple(round(z*scale) for z in w))
            break
    out = []
    for w in sorted(directions):
        offset = sum(u*v for u,v in zip(w,A))
        parts = []
        for j,(c,q,_,_) in enumerate(segments):
            l,h = weighted(w,c)
            e = w[3]+w[4]*int(0<j<n-1)
            lin = weighted(w,slopes[j])
            parts.append(((l-e,h-e),tuple(weighted(w,r) for r in zip(*q)),(l-lin[1],h-lin[0])))
        out.append((offset,parts,[(z,z) for z in (*w[3:],-sum(w[:3]))]))
    return out



def tighten(v,obj,kind,shift,count=0,npass=7):
    blocks,slopes,steps,dirs,cap = obj
    knots = [[(a,a) for a in A]]+[[ALL]*3 for j in range(4)]
    for it in range(npass):
        old = sum(h-l for l,h in v)
        if not duration_cuts(v,4):
            return False
        info = physical_path(v,obj,shift,knots,count)
        if info is None:
            return False
        av,offsets = info
        if kind[0]=="G1":
            eps = kind[1]*D//100
            lengths = trace(v,shift)[0]
            for i in I:
                linear = [u[i] for u in slopes]+[ZERO,ZERO,(-D-eps,-D+eps)]
                if not contract(v,A[i]*D,linear):
                    return False
                f = [along(bl[2][i],bl[1][i],z) for bl,z in zip(blocks,av)]
                l,h = along(ZERO,f,lengths)
                if eps:
                    v[-1] = intersect(v[-1],(max(l,-h)*D//eps,100*D))
                    if v[-1][0]>v[-1][1]:
                        return False
        for off,terms,tail in dirs:
            extra = ZERO
            coeff = []
            for (c,q,top),z,delta in zip(terms,av,offsets):
                ds = along(ZERO,q,z)
                coeff.append(add(c,ds))
                if delta!=ZERO:
                    extra = add(extra,tensor(add(ds,top),delta))
            v.append((D,D))
            if not contract(v,off,coeff+tail+[extra]):
                return False
            v.pop()
        if it>=2 and sum(h-l for l,h in v)>=old*.999:
            break
    return True


def cover(idx,y,kind,shift,cut=None,mesh=0,limit=150,max_d3=None,force=None,mode="full"):
    nodes = 0
    for o in permutations(I):
        v,_ = prepare(idx,o,y,cap=cut,mode=mode)
        if max_d3 is not None:
            v[3] = 0,max_d3
        obj = case(idx,o,y,kind,mode)
        queue = [v]
        while queue:
            v = queue.pop()
            nodes += 1
            if not tighten(v,obj,kind,shift):
                continue
            if any(v[j][1]==0 and o[j-1]>o[j] for j in (1,2)):
                continue
            if mesh and not tighten(v,obj,kind,shift,mesh,5):
                continue
            if force and force(v,obj,kind,shift):
                continue
            j = max(range(4),key=lambda i:v[i][1]-v[i][0])
            a,b = v[j]
            if b-a<=1 or nodes>=limit:
                return nodes,(o,v)
            d = (a+b)//2
            u = v.copy()
            u[j] = a,d
            v[j] = d,b
            queue.extend((u,v))
    return nodes,None



def transport(col,q,t,box):
    """Peano-Baker enclosure for one variational column without commuting the generators."""
    inv = inverse(box)
    mat = [[neg(tensor(t,tensor(row[j],tensor(inv[j],inv[j])))) for j in I] for row in q]
    r = max(sum(map(magnitude,row)) for row in mat)
    if r>=2*D:
        return None
    u = col
    out = list(u)
    b = max(map(magnitude,col))
    for j in range(1,11):
        b = -(-(b*r)//(D*j))
        u = [divide(along(ZERO,row,u),j) for row in mat]
        out = [add(x,y) for x,y in zip(out,u)]
    # ratio <= 2/11 < 1/4 past term ten. The first dropped term is <= 2/11*b.
    return padded(out,-(-b//3))


def propagate(col,q,t,whole,speed,x,y,n):
    if n==1:
        return transport(col,q,t,whole)
    h = divide(t,n)
    for k in range(n):
        from_left = k*h[0],(k+1)*h[1]
        from_right = (n-k-1)*h[0],(n-k)*h[1]
        piece = [intersect(w,intersect(add(u,tensor(from_left,r)),
                                       add(v,neg(tensor(from_right,r)))))
                 for w,u,v,r in zip(whole,x,y,speed)]
        if any(l>r for l,r in piece):
            return None
        col = transport(col,q,h,piece)
        if col is None:
            return None
    return col


def slack_impossible(v,obj,kind,k):
    """At fixed T, an open physical face with full rank allows a decrease of L."""
    blocks,slopes,steps,dirs,cap = obj
    if (v[0][0]<=logbox(FLOOR)[1] or min(v[1][0],v[2][0])<=0 or
            v[3][0]<=max(0,shiftbox(k)[1])):
        return False
    box = v.copy()
    knots = [[(a,a) for a in A]]+[[ALL]*3 for _ in range(4)]
    for _ in range(3):
        if physical_path(box,obj,k,knots,0) is None:
            return True
    ts,_,r = trace(box,k)
    jumps = [[tensor(z,w) for z in row] for row,w in zip(steps,r)]+[[ZERO]*3]
    c12,c30 = None,None
    for j,(t,bl) in enumerate(zip(ts,blocks)):
        x = knots[j]
        y = [intersect(ALL,add(a,neg(b))) for a,b in zip(knots[j+1],jumps[j])]
        if any(l>h for l,h in y):
            return True
        c,q,_,_ = bl
        speed = rates(bl,inverse([ALL]*3),False)
        whole = envelope(x,y,t,speed)
        for _ in range(2):
            speed = rates(bl,inverse(whole),False)
            whole = envelope(x,y,t,speed)
        if min(z[0] for z in whole)<=501*D//100:
            return False
        velocity = rates(bl,inverse(y),False)
        count = 8 if j==3 and (kind[1]>=20 or kind[0]=="G2") else 1
        if j in (2,3):
            c12 = propagate(c12,q,t,whole,speed,x,y,count)
            if c12 is None:
                return False
        if j:
            c30 = propagate(c30,q,t,whole,speed,x,y,count)
            if c30 is None:
                return False
        if j==0:
            c30 = negate_row(velocity)
        if j==1:
            c12 = velocity
        if j==2:
            c12 = [add(a,neg(b)) for a,b in zip(c12,velocity)]
        if j==3:
            c30 = [add(a,b) for a,b in zip(c30,velocity)]
    a,b = [add(x,neg(c12[2])) for x in c12[:2]]
    c,d = [add(x,neg(c30[2])) for x in c30[:2]]
    lo,hi = add(tensor(a,d),neg(tensor(b,c)))
    return lo*hi>0


def validated_step(x,dt,block):
    # U89 Taylor order eight with ninth-order remainder. A near-stationary component
    # needs a whole-interval enclosure instead of the endpoint hull.
    try:
        return taylor(x,dt,block)
    except ValueError as exc:
        if str(exc)!="velocity sign":
            raise
    c,q,_,_ = block
    def field(a):
        inv = inverse(a)
        return [along(c[i],q[i],inv) for i in I]
    coarse = padded(x,2*D)
    whole = [add(z,tensor(w,(0,dt[1]))) for z,w in zip(x,field(coarse))]
    out = E["jet"](whole,block,9)[-1]
    for term in reversed(E["jet"](x,block,8)):
        out = [add(z,tensor(dt,t)) for z,t in zip(term,out)]
    tube = padded(whole,D//10000)
    need(all(magnitude(p)<6*D for p in field(tube)),"Taylor bootstrap")
    return out,tube


def fixed_point(x,cols,radius):
    f = [add(x[i],neg(x[2])) for i in range(2)]
    jac = [[add(col[i],neg(col[2])) for col in cols] for i in range(2)]
    mids = [[(a+b)/(2*D) for a,b in row] for row in jac]
    inv = [lin_solve(list(zip(*mids)),v) for v in ((1,0),(0,1))]
    H = [[(round(z*D),)*2 for z in row] for row in inv]
    need(H[0][0][0]*H[1][1][0]!=H[0][1][0]*H[1][0][0],"preconditioning")
    distances = []
    for i,row in enumerate(H):
        l = sum(magnitude(add((D*(i==j),)*2,neg(along(ZERO,row,col))))
                for j,col in enumerate(zip(*jac)))
        distances.append(magnitude(along(ZERO,row,f))+(l*radius+D-1)//D)
    need(max(distances)<radius,"displaced or unresolved centre")
    return max(distances)/radius


def certify(idx,o,y,shift,d,mode="full"):
    """An interior physical cube, or a fixed simultaneous pair. No capped witnesses."""
    radius = 10**12
    free = (0,2) if d[1]==0 else (0,1)
    central = [round(x*D) for x in d]
    v = [(a-radius,a+radius) if i in free else (a,a) for i,a in enumerate(central)]
    need(all(l>=0 for l,h in v) and v[0][0]>=logbox(FLOOR)[1] and
         v[3][0]>max(0,shiftbox(shift)[1]) and sum(central)-2*radius>=logbox(GMIN)[1] and
         sum(central)+2*radius<=logbox(GMAX)[0],"physical cuts")
    blocks,slopes,steps,_,_ = case(idx,o,y,("G0",0),mode)
    ts,_,rs = trace([(a,a) for a in central],shift)
    jumps = [[tensor(z,w) for z in row] for row,w in zip(steps,rs)]+[[ZERO]*3]
    x = linear = [(a,a) for a in A]
    cols = {}
    min_a,eta,rho = min(A),0,[0]*4
    floors = [lower(F(b)/(2*PI_HI)) for b in (0,F(1,2),1,2)]
    for j,(duration,block) in enumerate(zip(ts,blocks)):
        c,q,top,_ = block
        n = -(-4*duration[1]//D)
        for _ in range(n):
            dt = divide(duration,n)
            dh = divide(padded([duration],radius)[0],n) if j in free else dt
            before,linear0 = x,linear
            x,tube = validated_step(x,dt,block)
            linear = [add(z,tensor(dt,w)) for z,w in zip(linear,slopes[j])]
            inv = inverse(tube)
            min_a = min(min_a,*(a for a,b in tube))
            for i in I:
                corr = along(top[i],q[i],inv)
                base = min(map(abs,slopes[j][i]))
                for k,f in enumerate(floors):
                    rho[k] = max(rho[k],-(-magnitude(corr)*D//max(base,f)))
                # Bound |a-a_1| at both ends with 2*40 and 2*6 variation margins.
                worst = max(magnitude(add(p[i],neg(w[i]))) for p,w in
                            ((x,linear),(before,linear0))) + 92*radius
                # The difference has derivative corr. Only a sign change needs padding.
                if corr[0]<0<corr[1]:
                    worst += -(-magnitude(corr)*dh[1]//D)
                eta = max(eta,-(-worst*D//tube[i][0]))
            for k,col in cols.items():
                cols[k] = tangent(col,q,tube,dh)
        if j in free:
            inv = inverse(padded(x,D//10000))
            cols[j] = [along(c[i],q[i],inv) for i in I]
        x = [add(p,r) for p,r in zip(x,jumps[j])]
        linear = [add(p,r) for p,r in zip(linear,jumps[j])]
        # At a tie a zero-duration intermediate gauge theory is not sampled.
        if j==3 or ts[j+1][1]>0:
            min_a = min(min_a,*(a-80*radius for a,b in x))
    need(min_a>=5*D,"G0 cut")
    contraction = fixed_point(x,[cols[k] for k in free],radius)
    return sum(v[j][1] for j in (1,2)),min_a,eta,tuple(rho),contraction,v
