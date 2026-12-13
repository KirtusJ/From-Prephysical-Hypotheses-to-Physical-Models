"""Two-arm optical power test. Python 3.10+, h5py, NumPy. No network access.
Run with the original 23 and 30 degree HDF5 paths, in order. --header writes
a C fixture only after every positive and adverse check has passed.
"""
import argparse
import datetime
from fractions import Fraction as F
from hashlib import sha256
from math import hypot, sqrt, ceil, floor, isclose
from pathlib import Path
import h5py
import numpy as np

SOURCES = [
    (23, 'd45d525407eb64668cdecbf085a93bd7da31d8c48690ea7bcaaa98e0c0402a6a',
     set(range(1, 81)) | {204,222,226,45,65,156,333,366,121,227,341,46,63,252,335,376}, 420, 40),
    (30, 'e78c032673c3aabca6eff54c6f26a6b41f1f50f9e3fb7e9200e20ead291d53af',
     {186,371,47,67,149,271,335,393,272,444,446,40,424,439,301,410,51}, 450, 50)]
R = sqrt(3)
M = 10**7  # mean denominator
N = 10**8  # dual denominator


def require(ok, message):
    if not ok:
        raise ValueError(message)


def minimum(a, b, c):
    """Numerical value and dual witness. Means assumed on a common power scale."""
    u, v, d = a+b, a-b, abs(a+b-c)
    require(min(a,b,c) >= 0 and hypot(v,d) <= u*(1+1e-13), 'infeasible means')
    if u == 0:
        return 0., (0.,0.,0.)
    h = R*u+2*d
    length = hypot(h,v)
    p, j = h/length, v/length
    t = 2-R*p
    z = (2*p-R)*(1 if u>=c else -1)
    m, k = 1-(2*t-z)/3, (2*z-t)/3
    score = m*(u+c)+k*(u-2*c)+j*v
    q = (length+c-u-R*d)**2/2
    require(isclose(score**2/2, q, rel_tol=2e-13), 'dual')
    return q, (m,k,j)


def realize(a, b, c):
    """Attaining distribution. Contributions are in (U,V,C) coordinates."""
    u, v, d = a+b, a-b, abs(a+b-c)
    if d == 0 or hypot(v,d) >= u:
        return [(1., np.array([a,b,c]))]
    s = R*v/(R*u+2*d)
    lo, hi = 0., u-d
    for _ in range(70):
        x = (lo+hi)/2
        if hypot(v-s*x,d) < u-x:
            lo = x
        else:
            hi = x
    x = (lo+hi)/2
    diff = np.array([(1+s)*x/2,(1-s)*x/2,x])
    pieces = [diff, np.array([a,b,c])-diff]
    lengths = [hypot(*part) for part in pieces]
    return [(l/sum(lengths), part*(sum(lengths)/l))
            for part,l in zip(pieces,lengths) if l>0]


def check(a,b,c):
    q, dual = minimum(a,b,c)
    trial = realize(a,b,c)
    require(len(trial)<=2 and isclose(sum(w for w,_ in trial),1.), 'mixture')
    require(np.allclose(sum(w*p for w,p in trial), [a,b,c], rtol=1e-11, atol=1e-12), 'means')
    for w, (x,y,z) in trial:
        require(w>0 and min(x,y,z)>=-1e-12, 'powers')
        require(abs(z-x-y)<1e-11 or abs((z-x-y)**2-4*x*y)<1e-10, 'class')
        require(isclose(x*x+y*y+z*z,q,rel_tol=1e-10,abs_tol=1e-12), 'attainment')
    require(q <= (3-R)*(a*a+b*b+c*c)+1e-11, 'peak')
    return q,dual


def exact_volts(value):
    n,d = float(value).as_integer_ratio()
    require((1<<96)%d == 0, 'voltage scale')
    return n*((1<<96)//d)


def acquisition(source,path):
    temp,digest,exclude,cycles,width = source
    require(sha256(path.read_bytes()).hexdigest()==digest, 'raw file identity')
    with h5py.File(path) as f:
        signals = f['PD signal'][:,:,0]
        labels = f['shuttercombination'][:,0,0]
        times = f['time'][:]
    require(signals.shape==(cycles*8,width) and times.shape==(cycles*8,width,6), 'shape')
    # Seconds since a common day, also across midnight.
    dates = np.array([datetime.date(*map(int,x)).toordinal() for x in times[:,:,:3].reshape(-1,3)])
    seconds = (dates-dates[0]).reshape(-1,width)*86400 + times[:,:,3:]@[3600,60,1]
    delta = np.diff(seconds, axis=1)
    require(np.min(delta)>0, 'clock')
    print(temp,'samples/setting',width,'within-setting min/median/max seconds',
          *(round(x,5) for x in (delta.min(),np.median(delta),delta.max())))
    stats = []
    for i in range(cycles):
        order = labels[8*i:8*i+8].tolist()
        require(sorted(order)==list(range(8)), 'cycle')
        def get(k):
            return [exact_volts(z) for z in signals[8*i+order.index(k)]]
        dark = sum(get(0))
        row = {}
        for k in range(1,7):
            values = [width*t-dark for t in get(k)]
            row[k] = sum(values), sum(v*v for v in values)
        stats.append(row)
    scale = width*(1<<96)
    for tag, omitted in [('all',set()),('kept',exclude)]:
        chosen = [r for i,r in enumerate(stats,1) if i not in omitted]
        size = len(chosen)*width
        for name, i, j in [('AB',1,2),('BC',2,4),('CA',4,1)]:
            means = [F(sum(r[k][0] for r in chosen),size*scale) for k in (i,j,i+j)]
            signal2 = F(sum(r[k][1] for k in (i,j,i+j) for r in chosen),size*scale**2)
            yield (temp,tag,len(chosen),name), means, signal2


def certificate(means, signal2, dual, q):
    # Interior rational approximation. These checks, including comparison with
    # the exact input moments, are integers/rationals even under -O.
    m,k,j = [round(x*(N-20)) for x in dual]
    require(0<=m<=N and 3*k*k+j*j<=3*(N-m)**2 and (2*m-k)**2+3*j*j<=3*N*N, 'dual fit')
    coeff = [m+k+j,m+k-j,m-2*k]
    require(min(coeff)>=0,'direction')
    mu = [floor(x*M) for x in means]
    upper = ceil(signal2*M*M)
    L = sum(z*w for z,w in zip(mu,coeff))
    floor2 = F(L*L,2*(N*M)**2)
    require(0<floor2<=q and q-float(floor2)<1e-6, 'rounding')
    ppm = ceil(10**6*F(upper,M*M)/floor2)
    require(signal2<=floor2*ppm/10**6,'ppm')
    return [*mu,upper,m,k,j,ppm]


def self_test():
    for i in range(41):
        for l in range(81):
            a,b = i/40,1-i/40
            check(a,b,1+(l-40)*sqrt(a*b)/20)
    check(0.,0.,0.)
    q,_ = check(1,1,R-1)
    require(isclose(q/(2+(R-1)**2),3-R), 'optimum')
    try:
        minimum(1,1,4.01)
    except ValueError:
        pass
    else:
        raise ValueError('infeasible input accepted')
    # A stationary periodic word averaged over a full period has G_linear = 1.
    # Delay = difference of two independent uniform indices, so (X,Y) iid.
    f = lambda x: F(5*x*x,5+x)
    a = (999*f(1)+f(100))/1000
    ab = (999**2*f(2)+1998*f(101)+f(200))/10**6
    rho = (ab-2*a)/(2*a)
    target = F(1099**2,1000*10999)
    require(rho>4*target>0, 'saturation control')
    print('saturation inferred/true',float(1/rho),float(1/target))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('files',nargs=2,type=Path)
    cli.add_argument('--header',type=Path)
    args = cli.parse_args()
    self_test()
    rows = []
    for info,path in zip(SOURCES,args.files):
        for key,mu,signal2 in acquisition(info,path):
            q,dual = check(*map(float,mu))
            ms = float(sum(x*x for x in mu))
            row = certificate(mu,signal2,dual,q)
            print(*key,'means',*(f'{float(z):.7f}' for z in mu),
                  'Qmin/M2, PD/M2, PD/Qmin',*(f'{x:.8f}' for x in (q/ms,float(signal2)/ms,float(signal2)/q)),
                  'upper ppm',row[-1])
            rows.append('  {'+', '.join(map(str,row))+'}, /* '+' '.join(map(str,key))+' */')
    require(len(rows)==12,'rows')
    if args.header:
        args.header.write_text('\n'.join(rows)+'\n',encoding='ascii',newline='\n')


if __name__ == '__main__':
    main()
