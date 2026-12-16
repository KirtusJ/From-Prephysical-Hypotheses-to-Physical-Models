"""Integer outward enclosures for U89. Loaded by host.py. Log cuts in natural units."""
from decimal import Decimal, localcontext
from functools import lru_cache
from itertools import combinations, permutations
from fractions import Fraction as F

D = 10**18
DD = D*D
PI_LO = F("3.1415926535897932384626433832795028841971")
PI_HI = PI_LO+F(1,10**40)
I = range(3)
A = (5902*D//100, 29585*D//1000, 8475*D//1000)


def lower(x):
    return int((D*x)//1)


def upper(x):
    return -lower(-x)


def logbox(scale, denom="91.1876"):
    # Decimal.ln is correctly rounded. Input quotient also carries far less than 1 grid ulp.
    with localcontext() as ctx:
        ctx.prec = 48
        r = int(D*(Decimal(str(scale))/Decimal(denom)).ln())
        return (r-2, r+2)


def times(a,b,c,d):
    if a >= 0:
        return (a*c if c>=0 else b*c)//D, -(-(b*d if d>=0 else a*d)//D)
    if b <= 0:
        return (a*d if d>=0 else b*d)//D, -(-(b*c if c>=0 else a*c)//D)
    return min(a*d,b*c)//D, -(-max(b*d,a*c)//D)


def along(c,q,x):
    lo, hi = c
    for (a,b),(u,v) in zip(q,x):
        l,h = times(a,b,u,v)
        lo += l
        hi += h
    return lo,hi


def inverse(x):
    return [(DD//v, -(-DD//u)) for u,v in x]


def fracbox(x,y):
    return lower(min(x,y)), upper(max(x,y))


def segment_box(data,y,mode):
    s = tuple(fracbox(-b/(2*PI_LO),-b/(2*PI_HI)) for b in data[:3])
    ylo,yhi = y if isinstance(y,tuple) else (y,y)
    top = tuple(fracbox(z*ylo/(32*PI_HI**3), z*yhi/(32*PI_LO**3)) for z in C)
    c = tuple((l+u,h+v) for (l,h),(u,v) in zip(s,top))
    sign = {"reverse":1,"linear":0,"SM":-1,"full":-1}[mode]
    mat = (SM if mode=="SM" else data)[3:]
    q = [fracbox(sign*b/(8*PI_HI**2),sign*b/(8*PI_LO**2)) for b in mat]
    q = tuple(q[j:j+3] for j in range(0,9,3))
    # Componentwise cut on the two-loop contribution, inclusive.
    cut = tuple(-(-(3*max(abs(a),abs(b)))//10) for a,b in s)
    return c,q,top,cut


def weighted(w,r):
    a = sum(x*(l if x>=0 else h) for x,(l,h) in zip(w,r))
    b = sum(x*(h if x>=0 else l) for x,(l,h) in zip(w,r))
    return a//D,-(-b//D)


def duals(segments):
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
        slopes = []
        for j,(c,q,_,_) in enumerate(segments):
            l,h = weighted(w,c)
            e = w[3]+w[4]*int(0<j<n-1)
            slopes.append(((l-e,h-e),tuple(weighted(w,r) for r in zip(*q))))
        out.append((offset,slopes,[(z,z) for z in (*w[3:],-sum(w[:3]))]))
    return out


@lru_cache(None)
def model(idx, order, y, mode):
    blocks, data = [], SM
    for k in (None,)+order:
        if k is not None:
            data = tuple(x+z for x,z in zip(data,PARTS[idx][k]))
        arg = tuple(F(str(t)) for t in y) if isinstance(y,tuple) else F(str(y))
        blocks.append(segment_box(data,arg,mode))
    return blocks,duals(blocks)


def contract(v,offset,coeff):
    # 0 = offset / D**2 + sum_j coeff_j * v_j. All quantities except offset scale by D.
    products = [times(a,b,x,y) for (a,b),(x,y) in zip(coeff,v)]
    lo = (-offset)//D-sum(p[1] for p in products)
    hi = -(offset//D)-sum(p[0] for p in products)
    if lo>0 or hi<0:
        return False
    for i,(l,h) in enumerate(coeff):
        if l<=0<=h:
            continue
        low,high = (lo+products[i][1])*D,(hi+products[i][0])*D
        if h<0:
            l,h,low,high = -h,-l,-high,-low
        # All variables are nonnegative.
        left = max(v[i][0],low//h)
        right = min(v[i][1],-(-high//l))
        if left>right:
            return False
        v[i] = left,right
    return True


def duration_cuts(v,n):
    for ids,slot in ((range(n),n),(range(1,n-1),n+1)):
        l = sum(v[j][0] for j in ids)
        h = sum(v[j][1] for j in ids)
        a,b = max(v[slot][0],l),min(v[slot][1],h)
        if a>b:
            return False
        v[slot] = a,b
        for j in ids:
            x,y = v[j]
            v[j] = max(x,a-h+y), min(y,b-l+x)
    return True


def rates(block,inv,trust):
    c,q,top,cut = block
    r = []
    for j in I:
        l,h = along(c[j],q[j],inv)
        if trust:
            l = max(l,c[j][0]-top[j][1]-cut[j])
            h = min(h,c[j][1]-top[j][0]+cut[j])
            if l>h:
                return None
        r.append((l,h))
    return r


def restricted_averages(block, start, end, rates0, width, count, known):
    """Normalized-time Picard bounds, with reciprocal trapezoids plus a curvature bound."""
    lows,highs = list(zip(*start))
    A0 = list(lows)
    B0 = list(highs)
    A1,B1 = zip(*end)
    dl,dh = width
    ordinates = [None]*(count+1)
    ordinates[0] = list(start)
    ordinates[-1] = list(end)
    left,right = zip(*(times(*r,dl,dh) for r in rates0))
    for j in range(1,count):
        ordinates[j] = [(max(A0[i]+j*left[i]//count,A1[i]+(j-count)*right[i]//count),
                         min(B0[i]-(-j*right[i]//count),B1[i]-((count-j)*left[i]//count)))
                        for i in I]
    c,q,top,cut = block
    for it in range(3):
        if any(a>b for row in ordinates for a,b in row):
            return None
        inv = [inverse(row) for row in ordinates]
        totals = [[0,0] for _ in I]
        increments = []
        for j in range(count):
            peak = [max(x[1],y[1]) for x,y in zip(inv[j],inv[j+1])]
            co = [(min(u,a),max(v,b)) for (u,v),(a,b) in zip(inv[j],inv[j+1])]
            r = rates(block,co,True)
            if r is None:
                return None
            speed = [max(-a,b) for a,b in r]
            # h^2/12 * max |(1/a)''|. One final upward rounding, using integer products.
            mean = []
            for i in I:
                second = sum(max(-x,y)*p*p*z for (x,y),p,z in zip(q[i],peak,speed))
                err = -(-(dh*dh*peak[i]**2*(2*speed[i]**2*peak[i]*D+second))//
                        (12*count**2*D**7))
                low,high = max(co[i][0],(inv[j][i][0]+inv[j+1][i][0])//2-err), min(
                    peak[i],(inv[j][i][1]+inv[j+1][i][1]+1)//2+err)
                mean.append((low,high))
                totals[i][0] += low
                totals[i][1] += high
            rates_j = rates(block,mean,True)
            if rates_j is None:
                return None
            increments.append([times(*r,dl,dh) for r in rates_j])
        if it==2:
            return [(max(x,l//count),min(y,-(-h//count))) for (x,y),(l,h) in zip(known,totals)]
        for j in list(range(count))+list(reversed(range(count))):
            for i,(l,h) in enumerate(increments[j]):
                x,y = ordinates[j][i]
                a,b = ordinates[j+1][i]
                a,b = max(a,x+l//count),min(b,y-(-h//count))
                if a>b:
                    return None
                ordinates[j][i] = max(x,a+(-h)//count), min(y,b-l//count)
                ordinates[j+1][i] = a,b


def contract_path(v,blocks,trust,knots,m,count):
    n = len(blocks)
    knots[-1] = [v[-1]]*3
    for j in list(range(n))+list(reversed(range(n))):
        if v[j][1]==0:
            rates_j = [(0,0)]*3
        else:
            both = [(min(x,u),max(y,w)) for (x,y),(u,w) in zip(knots[j],knots[j+1])]
            if not trust:
                both = [(m,100*D)]*3
            rates_j = rates(blocks[j],inverse(both),trust)
            if trust and any(rates(blocks[j],inverse(knots[k]),True) is None for k in (j,j+1)):
                rates_j = None
            if rates_j is None:
                if v[j][0]>0:
                    return None
                v[j] = 0,0
                rates_j = [(0,0)]*3
        for i,(a,b) in enumerate(rates_j):
            dl,dh = times(a,b,*v[j])
            l,h = knots[j][i]
            x,y = knots[j+1][i]
            x,y = max(x,l+dl),min(y,h+dh)
            if x>y:
                return None
            knots[j][i] = max(l,x-dh),min(h,y-dl)
            knots[j+1][i] = x,y
    l,h = max(z[0] for z in knots[-1]),min(z[1] for z in knots[-1])
    if l>h:
        return None
    v[-1] = l,h
    av = []
    for j in range(n):
        kn = knots[j]
        end = knots[j+1]
        whole = [(min(x,u),max(y,w)) for (x,y),(u,w) in zip(kn,end)]
        if not trust:
            whole = [(m,100*D)]*3
        inv = inverse(whole)
        r = rates(blocks[j],inv,trust)
        if v[j][1]==0 or r is None:
            av.append(inv)
            continue
        for i,((l,h),(x,y)) in enumerate(zip(kn,end)):
            # Endpoint interpolation using global derivative bounds per interval.
            dl,dh = times(*r[i], *v[j])
            # Upper envelope min(h+u dh, y-(1-u)dl) is concave: Jensen.
            upper_mid = min(2*h+dh,2*y-dl,2*whole[i][1])
            lo = max(inv[i][0], 2*DD//max(1,upper_mid))
            # 1/max(l+u dl,x-(1-u)dh,lower) integrated by eight conservative bins.
            hi = 0
            for k in range(8):
                least = max(8*l+(k+(dl<0))*dl,8*x-(8-k-(dh<0))*dh,8*whole[i][0])
                hi -= -DD//least
            av_j = lo,min(hi,inv[i][1])
            if av_j[0]>av_j[1]:
                return None
            inv[i] = av_j
        if count and trust:
            inv = restricted_averages(blocks[j],kn,end,r,v[j],count,inv)
            if inv is None or any(l>h for l,h in inv):
                if v[j][0] > 0:
                    return None
                v[j] = 0,0
                inv = inverse(whole)
        av.append(inv)
    return av


def tighten(v,blocks,dirs,trust=True,minimum=5,iterations=8,count=0):
    n = len(blocks)
    m = minimum*D
    # With trust, b never decreases and the velocity has sign -b. Hence no minima
    # except endpoints, and growth never exceeds 1.3 times the SM positive velocity.
    maxima = (60,56,66) if trust else (100,100,100)
    knots = [[(z,z) for z in A]]+[[(m,t*D) for t in maxima] for _ in range(n)]
    for j in range(iterations):
        old = sum(h-l for l,h in v)
        if not duration_cuts(v,n):
            return False
        av = contract_path(v,blocks,trust,knots,m,count)
        if av is None:
            return False
        for offset,slopes,tail in dirs:
            coeff = [along(x,t,z) for (x,t),z in zip(slopes,av)]+tail
            if not contract(v,offset,coeff):
                return False
        if sum(h-l for l,h in v)>=old*0.999 and j>=2:
            break
    return True


def prepare(idx, order, y, low=GMIN, floor=FLOOR, mode="full", minimum=5, cap=None):
    n = len(order)+1
    ceiling = logbox(GMAX)[1]
    v = [(0,ceiling)]*n
    v[0] = max(0,logbox(floor)[0]),ceiling
    v.extend(((logbox(low)[0],ceiling),(0,ceiling if cap is None else upper(F(str(cap)))),
              (minimum*D,60*D)))
    return v,model(idx,order,y,mode)


def prove(idx,y,cap=None,low=GMIN,floor=FLOOR,minimum=5,mode="full",limit=400,trust=True,refine=0,
          permille=300):
    """Cover every ordered cone including its tied faces. Return first unresolved box if any."""
    count = 0
    for order in permutations(range(len(PARTS[idx]))):
        start,case = prepare(idx,order,y,low,floor,mode,minimum,cap)
        if not 0<permille<=300:
            raise ValueError("unsupported trust cut")
        if permille!=300:
            case = ([(c,q,t,tuple(-(-b*permille//300) for b in r)) for c,q,t,r in case[0]],case[1])
        stack = [start]
        while stack:
            v = stack.pop()
            count += 1
            if not tighten(v,*case,trust,minimum):
                continue
            # Keep a single sorted representative at an exactly simultaneous threshold.
            if any(v[k][1]==0 and order[k-1]>order[k] for k in range(1,len(order))):
                continue
            if refine and not tighten(v,*case,trust,minimum,iterations=6,count=refine):
                continue
            j = max(range(len(v)-3),key=lambda k:v[k][1]-v[k][0])
            a,b = v[j]
            if b-a<10 or count>=limit:
                return count, (order,v)
            mid = (a+b)//2
            u = v.copy()
            v[j],u[j] = (a,mid),(mid,b)
            stack.extend((v,u))
    return count, None


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def divide(a,k):
    return a[0]//k,-(-a[1]//k)


def tensor(x,y):
    return times(*x,*y)


def magnitude(a):
    return max(-a[0],a[1])


def padded(x,margin):
    return [(l-margin,h+margin) for l,h in x]


def jet(x,block,order=9):
    """Taylor coefficients including 1/n!, at a point or on a whole state box."""
    c,q,_,_ = block
    u = [x]
    rec = [inverse(x)]
    for k in range(order):
        if k:
            # Series inversion, a(t) * r(t) == 1.
            rec.append([tensor(rec[0][i],neg(along((0,0),[u[j][i] for j in range(1,k+1)],
                        [rec[k-j][i] for j in range(1,k+1)]))) for i in I])
        u.append([divide(along((0,0) if k else c[i],q[i],rec[k]),k+1) for i in I])
    return u


def taylor(x,dt,block):
    c,q,_,_ = block
    field = lambda z: [along(c[i],q[i],inverse(z)) for i in I]
    coarse = padded(x,2*D)
    need(min(l for l,h in coarse)>0 and
         all(magnitude(tensor(z,dt))<2*D for z in field(coarse)), "Taylor range")
    f = field(coarse)
    whole = [add(z,tensor(w,(0,dt[1]))) for z,w in zip(x,f)]
    s = jet(x,block,8)
    out = jet(whole,block,9)[-1]
    for term in reversed(s):
        out = [add(z,tensor(dt,t)) for z,t in zip(term,out)]
    need(all(a>0 for a,b in out), "Taylor positivity")
    tube = padded(whole,D//10000)
    need(all(abs(l)<6*D and abs(h)<6*D and l*h>0 for l,h in field(tube)), "velocity sign")
    return out, padded([(min(a,c0),max(b,d)) for (a,b),(c0,d) in zip(x,out)],D//10000)


def tangent(column,q,box,h):
    # Enclose one variational column on a short step via a Picard inclusion.
    inv = inverse(box)
    jac = [[neg(tensor(row[j],tensor(inv[j],inv[j]))) for j in I] for row in q]
    guess = padded(column, D)
    for k in range(4):
        rhs = [along((0,0),row,guess) for row in jac]
        nxt = [add(x,tensor((0,h[1]),r)) for x,r in zip(column,rhs)]
        need(all(a<=u<=v<=b for (a,b),(u,v) in zip(guess,nxt)) and
             all(magnitude(p)<40*D for p in nxt), "variational range")
        guess = nxt
    return [add(x,tensor(h,r)) for x,r in zip(column,rhs)]


def certify(idx,order,y,d,low,floor,free,mode="full",radius=10**12,adverse=False):
    """Existence on a two-duration box by a preconditioned fixed point test."""
    blocks,_ = model(idx,order,y,mode)
    z = [round(t*D) for t in d]
    need(z[0] >= (logbox(floor)[1] if floor!=MZ else 0)+(0 in free)*radius and
         sum(z)-2*radius >= logbox(low)[1] and sum(z)+2*radius <= logbox(GMAX)[0] and
         all(z[j] >= (j in free)*radius for j in range(len(z))),"cuts")
    x = [(a,a) for a in A]
    cols = {}
    maxratio = 0
    badratio = 0
    min_a = min(A)
    for j,(length,block) in enumerate(zip(z,blocks)):
        if not length:
            continue
        c,q,top,cut = block
        n = -(-length*4//D)
        dt = divide((length,length),n)
        dh = divide((length-radius,length+radius),n) if j in free else dt
        for _ in range(n):
            x,tube = taylor(x,dt,block)
            min_a = min(min_a,*(l for l,h in tube))
            inv = inverse(tube)
            for i in I:
                corr = along(top[i],q[i],inv)
                s = add(c[i],neg(top[i]))
                denom = min(abs(s[0]),abs(s[1]))
                need(s[0]*s[1]>0 and (adverse or 10*magnitude(corr)<3*denom), "trust")
                badratio = max(badratio,D*max(0,corr[0],-corr[1])//magnitude(s))
                maxratio = max(maxratio, -(-D*magnitude(corr)//denom))
            for k,col in cols.items():
                cols[k] = tangent(col,q,tube,dh)
        if j in free:
            inv = inverse(padded(x,D//10000))
            cols[j] = [along(c[i],q[i],inv) for i in I]
    need(min_a>=5*D and radius<=10**12, "inverse floor or bootstrap")
    f = [add(x[i],neg(x[2])) for i in range(2)]
    jac = [[add(cols[k][i],neg(cols[k][2])) for k in free] for i in range(2)]
    mids = [[(l+h)/(2*D) for l,h in row] for row in jac]
    inv = [lin_solve(list(zip(*mids)),v) for v in ((1,0),(0,1))]
    H = [[(round(z*D),)*2 for z in row] for row in inv]
    need(H[0][0][0]*H[1][1][0] != H[0][1][0]*H[1][0][0],"preconditioner")
    distances = []
    for i,row in enumerate(H):
        linear = sum(magnitude(add((D*(i==j),)*2,neg(along((0,0),row,col))))
                     for j,col in enumerate(zip(*jac)))
        distances.append(magnitude(along((0,0),row,f)) + (linear*radius+D-1)//D)
    need(max(distances)<radius,"fixed point")
    upper_L = sum(z[1:-1])+sum(0<j<len(z)-1 for j in free)*radius
    if adverse:
        need(10*badratio>3*D,"untrusted control")
        return upper_L,badratio,min_a,max(distances)/radius
    return upper_L,maxratio,min_a,max(distances)/radius
