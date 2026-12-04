"""Free evolution and commutator controls for the nearest-neighbour carrier."""
import cmath
import math


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def commutators(n):
    a, h = 2*math.pi/n, 0.31
    delta = a/h
    phase = [cmath.exp(1j*j*a) for j in range(n)]
    pot = [math.cos(2*j*a)+0.25*math.sin(j*a) for j in range(n)]
    u = [complex((j*j+1)%7, (3*j-1)%5) for j in range(n)]
    def step(v):
        return v[1:]+v[:1]
    def position(v):
        return [z*x for z,x in zip(phase,v)]
    def H(v):
        return [(2*x-v[j-1]-v[(j+1)%n])/(2*delta**2)+pot[j]*x
                for j,x in enumerate(v)]
    def comm(op):
        return [1j*(l-r)/h for l,r in zip(H(op(u)),op(H(u)))]
    forward, backward = step(u), u[-1:]+u[:-1]
    velocity = [(s-b)/(2j*delta) for s,b in zip(forward,backward)]
    cos_term = 1j*h*(1-math.cos(a))/(2*a*a)
    rhs = [w*(1j*math.sin(a)/a*v + cos_term*(s+b))
           for w,v,s,b in zip(phase,velocity,forward,backward)]
    err_w=max(abs(x-y) for x,y in zip(comm(position),rhs))
    rhs = [-1j*delta*(pot[(j+1)%n]-pot[j])/a*s for j,s in enumerate(forward)]
    err_s=max(abs(x-y) for x,y in zip(comm(step),rhs))
    require(max(err_s,err_w)<2e-12,'Heisenberg commutator sign or seam')
    return max(err_s,err_w)


def free_packet(m,n,t):
    h=1/m
    a=2*math.pi/n
    d=a/h
    # A smooth momentum packet centered at p=1 with width sqrt(h).
    # Keep all represented modes of the explicitly truncated packet.
    ks=range(-(n//2),n-n//2)
    c={k:math.exp(-(k-m)**2/(4*m)) for k in ks if abs(k-m)<12*math.sqrt(m)}
    norm=sum(v*v for v in c.values())
    w=0j
    for k, val in c.items():
        nxt=(k+1+n//2)%n-n//2
        # Stable cosine difference including cyclic wrap.
        omega=2*math.sin((k+0.5)*a)*math.sin(a/2)/(d*d*h)
        w+=val*c.get(nxt,0)*cmath.exp(1j*t*omega)/norm
    def chord(x):
        return math.sqrt(max(0,2-2*(cmath.exp(-1j*x)*w).real))
    return chord(t),chord(t*math.sin(d)/d)


def finite_tick():
    n, h, t = 10, 0.7, 0.5
    a = 2*math.pi/n
    g = h*h/(2*a*a)
    v = [math.cos(j*a)+0.2*math.sin(2*j*a) for j in range(n)]
    initial = [complex(j==0) for j in range(n)]
    ref = initial[:]
    term = ref[:]
    for k in range(1,61):
        term=[(-1j*t/(h*k))*(g*(2*u-term[j-1]-term[(j+1)%n])+v[j]*u)
              for j,u in enumerate(term)]
        ref=[u+du for u,du in zip(ref,term)]
    # ||tH/h|| <= t(4g+max|V|)/h. Taylor tail is bounded explicitly.
    r=t*(4*g+max(map(abs,v)))/h
    tail=math.exp(r)*r**61/math.factorial(61)
    require(tail < 1e-28, "reference truncation")
    for count in (4,16,64):
        dt=t/count
        out=initial[:]
        rot=cmath.exp(-2j*dt*g/h)
        for _ in range(count):
            for parity in (0,1):
                for j in range(parity,n,2):
                    k=(j+1)%n
                    avg,dif=(out[j]+out[k])/2,(out[j]-out[k])/2
                    out[j],out[k]=avg+rot*dif,avg-rot*dif
            out=[z*cmath.exp(-1j*dt*w/h) for z,w in zip(out,v)]
        error=math.sqrt(sum(abs(x-y)**2 for x,y in zip(out,ref)))
        bound=t*dt*(h*h/a**4 + 2*max(map(abs,v))/a**2)
        require(error+tail <= bound and abs(sum(abs(z)**2 for z in out)-1)<1e-12,
                "finite matching circuit")
        print("matching ticks, error, bound",count,error,bound)


if __name__=='__main__':
    finite_tick()
    for n in (7,11,32):
        print("commutator residual",n,commutators(n))
    for m in (32,128,512,2048):
        for regime,n in [('resolved',2*math.ceil(4*m**1.25)+1),
                         ('finite ratio',4*m+1)]:
            print(m,regime,*free_packet(m,n,1))
    resolved=free_packet(2048,2*math.ceil(4*2048**1.25)+1,1)
    boundary=free_packet(2048,4*2048+1,1)
    require(resolved[0]<0.03 and boundary[0]>0.34 and boundary[1]<0.025,
            'resolved trajectory or finite-ratio control')
