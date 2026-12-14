"""P82. Enclosed propagators using python-flint 0.9.0, independent of guest."""
from pathlib import Path
from itertools import product, combinations, permutations
from collections import Counter
import csv, re
import sys
from flint import acb, acb_mat, arb, ctx
ctx.prec = 160
Q = acb_mat([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]])
H = acb_mat([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
pi = arb.pi()
J = acb(0,-1)
base = Path(__file__).resolve().parent
polarity = [1,1,-1,1,-1,1]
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
    return (h*(J*(8000-a)/1000)).exp()*u


def settings():
    columns = []
    for k in (2,3):
        for idx in combinations(range(4),k):
            for t in product((1,-1), repeat=k-1):
                v = [0]*4
                for i,s in zip(idx,(1,*t),strict=True):
                    v[i] = s
                columns.append(tuple(v))
    return columns


def schedule(columns):
    c = (base/'cross.c').read_text(encoding='utf8')
    def numbers(key):
        return list(map(int,re.findall(r'-?\d+',c.split('int '+key+'[')[1].split('=')[1].split(';')[0])))
    need(numbers('col')==[a for v in columns for a in v] and numbers('sign')==polarity,'control vectors')
    with (base/'cross_schedule.csv').open(encoding='utf8',newline='') as f:
        header,*data = csv.reader(f)
    need(header==['part','id',*[f'v{i+1}' for i in range(4)],*[f'center{i+1}' for i in range(6)]],'header')
    need(len(data)==36,'length')
    centres,gaps = [],[]
    for n,(part,label,*row) in enumerate(data):
        pre = n<8
        need(part==('P' if pre else 'S') and int(label)==(n+1 if pre else n-7),'order')
        target = tuple((-1)**n*int(i==n//2) for i in range(4)) if pre else columns[n-8]
        need(tuple(map(int,row[:4]))==target,'column')
        t = list(map(int,row[4:]))
        g = [y-x for x,y in zip([0]+t,t+[8000],strict=True)]
        need(len(g)==7 and min(g)>20 and sum(g[::2])==4000,'balance')
        centres.append(t)
        gaps.extend(g)
    need(numbers('gap')==gaps,'C timing')
    return centres


def counts(columns):
    def price(a):
        return tuple(sum(abs(sum(x*y for x,y in zip(a,v))) for v in subset)
                     for subset in (columns[:12],columns[12:]))
    prices = [(0,0),(6,12),(10,16),(12,18),(12,24)]
    for a in product((-1,0,1),repeat=4):
        need(price(a)==prices[sum(map(abs,a))],'degree formula')
    def score(enc):
        bins = Counter(z for i in range(4) if enc[2*i]!=enc[2*i+1] for z in enc[2*i:2*i+2])
        return tuple(sum(prices[d][j] for d in bins.values()) for j in range(2))
    vals = [score(a) for a in product(range(3),repeat=8)]
    scores = [6*x+y for x,y in vals]
    census = [len(vals),max(x for x,y in vals),max(scores),scores.count(max(scores))]
    need(census==[6561,34,256,576],'trit maximum')
    need(score((0,1,1,2,2,0,0,1))==(34,52),'trit witness')
    cycle = score((0,1,1,2,2,3,3,0))
    need(cycle==(40,64),'cycle')
    return ['TRIT',*census]


def upper(columns):
    # Independent finite group sum. The operational sender of index i
    # encodes sign e as the corresponding end of edge i, or as the
    # eigenstate with eigenvalue e of the specified qutrit observable.
    def responses(v):
        x,y,p,q = v
        cyc = [int(a>b)-int(a<b) for a,b in zip(v,v[-1:]+v[:-1])]
        classical = [cyc[i]-cyc[(i+1)%4] for i in range(4)]
        # Tr(D_i sign(A)) for A = sum v_i D_i, sign(0) = 0.
        z = arb(p-q)/2
        r = (z*z+x*x+y*y).sqrt()
        mid = arb(p+q)/2
        def sg(n):
            return int(n>0)-int(n<0)
        if r==0:
            low,high = sg(mid),sg(mid)
            f = arb(0)
        else:
            # Resolve exact zero eigenvalues by integer determinant.
            det = p*q-x*x-y*y
            if det==0:
                low,high = min(0,sg(mid)),max(0,sg(mid))
            else:
                low,high = sg(mid-r),sg(mid+r)
                need(low*high==sg(det),'spectrum')
            f = (high-low)/r
        bias = arb(low+high)/2 + sg(p+q)
        quantum = [x*f,y*f,bias+z*f/2,bias-z*f/2]
        norm = abs(mid-r)+abs(mid+r)+abs(p+q)
        need(abs(sum(a*b for a,b in zip(v,quantum))-norm)<arb('1e-38'),'trace norm')
        # For quantum inputs |+> and |-> in a given pair, use half the
        # difference. The omitted midpoint cancels under g -> -g.
        return classical,quantum
    lookup = {v:responses(v) for v in columns}
    index = {(tuple(s*x for x in v)):(v,s) for v in columns for s in (1,-1)}
    for m in range(2):
        for k,vs,den in ((2,columns[:12],48),(3,columns[12:],96)):
            beta = arb(sum(sum(x*y for x,y in zip(v,lookup[v][m])) for v in vs))/den
            need(arb(19)/20*beta*arb(k).sqrt()>1,'insufficient capacity')
            print(['cycle','qutrit'][m],k,beta.str(12))
            for v in vs:
                avg = [arb(0) for _ in range(4)]
                for perm in permutations(range(4)):
                    for flips in product((-1,1),repeat=4):
                        a = [0]*4
                        for i,t in enumerate(perm):
                            a[t] = flips[i]*v[i]
                        w,s = index[tuple(a)]
                        out = lookup[w][m]
                        for i,t in enumerate(perm):
                            avg[i] += flips[i]*s*out[t]
                need(all(abs(t/768-b*x)<arb('1e-38') for t,x in zip(avg,v)
                         for b in (beta,)),'signed permutation average')


def compression(o,s):
    u = acb_mat([[1,0],[s,0],[0,1],[0,s]])
    a = u.transpose()*o*u*s/2
    x,y,z = a[0,0].real,a[1,1].real,a[0,1]
    centre = (x+y)/2
    b,c = abs((x-y)/2).upper(),abs(z).upper()
    radius = (b*b+c*c).sqrt().upper()
    return centre,radius,[x,y,z.real,z.imag]


def pulse(columns,centres,d,rows):
    table = [[word(H,Q,c,d,[h*e for e in polarity]) for c in centres] for h in (-1,1)]
    score = Q*0
    worst = 0.
    mass = 0
    for r in range(8):
        for j,v in enumerate(columns):
            k = sum(map(abs,v))
            a = (-1)**r*v[r//2]
            coeff = (6 if k==2 else 1)*a
            mass += abs(coeff)
            obs = Q*0
            for block in table:
                u = block[8+j]*block[r]
                obs += u.transpose().conjugate()*Q*u
            obs = obs/2
            score += obs*coeff
            if d:
                data = ['CELL',r+1,j+1]
                for s in (-1,1):
                    m,rad,parts = compression(obs,s)
                    delta = abs(m-a/arb(k).sqrt())+rad
                    need(delta<arb('.011'),'cell error')
                    worst = max(worst,float(delta.upper()))
                    data.extend(parts)
                rows.append(data)
    need(mass==384,'score weight')
    score = score/384
    for i in range(4):
        rows.append(['SCORE',d,i,*[z for j in range(4) for z in (score[i,j].real,score[i,j].imag)]])
    for s in (-1,1):
        m,rad,_ = compression(score,s)
        low,high = ('.67322','.67386') if d else ('.67466','.67467')
        need(m-rad>arb(low) and m+rad<arb(high),'score bound')
        print('ticks, sign, spectrum enclosure',d,s,(m-rad).str(12),(m+rad).str(12))
    if d:
        residual = score-Q*arb('.674')
        xs = [abs(z).upper() for z in residual.entries()]
        fro = sum(x*x for x in xs).sqrt()
        print('max discrepancy',worst,'Frobenius',fro.str(12))
        need(fro<arb('.0016'),'drift bound')


def run():
    columns = settings()
    centres = schedule(columns)
    rows = [counts(columns)]
    upper(columns)
    for d in (0,20):
        pulse(columns,centres,d,rows)
    for delta,limit in [(arb('.670')-arb(2)/3,'1.5e-5'),(arb('.6732')-arb('.670'),'3.58e-5')]:
        tail = (-1000000*delta*delta).exp()
        need(tail<arb(limit),'tails')
        print('one sided',tail.str(10))
    text = Path(sys.argv[1] if len(sys.argv)>1 else base/'cross_results.txt').read_text(
        encoding="utf8",errors="replace").splitlines()
    need(sum(s.startswith('Research ended ') for s in text)==1 and
         any(s.startswith("Research ended DONE: exit 0 ") for s in text) and
         not any(s.startswith(("FAIL ","KERNEL STOPPED:")) for s in text),"guest status")
    data = [s.split() for s in text if s.startswith(("TRIT ","CELL ","SCORE "))]
    need(len(data)==len(rows)==233,"guest rows")
    diff = 0.0
    for line,expected in zip(data,rows,strict=True):
        need(len(line)==len(expected),'guest row length')
        for a,b in zip(line,expected,strict=True):
            if isinstance(b,arb):
                error = abs(int(a)-b*1000000)
                need(error<arb(".74"),"guest precision")
                diff = max(diff,float(error))
            else:
                need(a==str(b),"guest labels")
    print("PASS 233 guest rows, maximum difference in ppm",round(diff,6))
    print("PASS classical census, twirls, spectra, all signed cells and tails")


if __name__=="__main__":
    run()
