"""Open uniform XX chain; edge hopping sets the unit of inverse time."""
import math
from scipy.optimize import minimize_scalar

def probability(n,t):
    angles=[math.pi*j/(n+1) for j in range(1,n+1)]
    coeff=[2/(n+1)*math.sin(a)**2*(-1)**i for i,a in enumerate(angles)]
    freq=[2*math.cos(a) for a in angles]
    real=math.fsum(c*math.cos(t*w) for c,w in zip(coeff,freq))
    imag=math.fsum(c*math.sin(t*w) for c,w in zip(coeff,freq))
    return real**2 + imag**2

def score(p,k):
    return 2*((1-p)**2+p**2*(k**2+(1-k)**2)+2*math.sqrt(2)*p*(1-p)*k)
def row(n,t):
    k=probability(n,t)
    p=(math.sqrt(2)*k-1)/(2*((1+math.sqrt(2))*k-1-k*k)) if k>1/math.sqrt(2) else 0
    print(f"{n:2d} {t:14.8f} {k:12.9f} {score(.5,k):12.9f} {p:11.8f} {score(p,k):12.9f}")

for n in range(2,16):
    grid=[i/20 for i in range(20*(n+2))]
    y=[probability(n,t) for t in grid]
    j=next(j for j in range(1,len(grid)-1) if y[j]>.1 and y[j-1]<y[j]>y[j+1])
    t0=minimize_scalar(lambda t:-probability(n,t),bounds=(grid[j-1],grid[j+1]),method="bounded",
                       options={"xatol":1e-13}).x
    row(n,t0)
for threshold in [1/math.sqrt(2),.85,.94]:
    t=next(t for t in range(1,200000) if probability(15,t)>threshold)
    row(15,t)

# Independent outward-rounded interval check of two finite-time counterexamples.
from mpmath import iv
iv.dps=40
for t in (444,2972):
    angles=[iv.pi*j/16 for j in range(1,16)]
    cs=[iv.sin(a)**2 / 8 * (-1)**i for i,a in enumerate(angles)]
    re=sum(c*iv.cos(2*t*iv.cos(a)) for c,a in zip(cs,angles))
    im=sum(c*iv.sin(2*t*iv.cos(a)) for c,a in zip(cs,angles))
    k=re**2+im**2
    assert k > 1/iv.sqrt(2)
    print(t,'interval probability',k)
