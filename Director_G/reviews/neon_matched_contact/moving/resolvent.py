"""Outgoing odd and onsite even free Cayley transforms of the pinned walk.

Requires NumPy and SymPy. Exact rational identities are checked before the
independent 4x4 Fourier quadrature, finite-ring spectral-projector test and
threshold limit. The Cayley convention is (z+W)/(z-W), approached from |z|>1.
"""
import numpy as np
import sympy as sp


def exact_algebra():
    p,h,t,z=sp.symbols("p h t z",nonzero=True)
    b=1-p
    v=(h+1/h)/2
    y=(t+1/t)/2
    u=(z+1/z)/2
    eye=sp.eye(2)
    same=sp.Matrix([[p,-b],[-b,p]])
    phase=sp.diag(h,1/h)
    cross=sp.ones(2)
    # The off-diagonal coin block is -i*cos(theta)*sin(theta)*ones(2).
    # Its two occurrences in the Schur complement give scalar -p*b.
    eliminated= same - p*b*cross*(z*eye-phase*same).inv()*phase*cross
    d=((2*p-1)*z*z-2*p*v*z+1)/(z*z-2*p*v*z+2*p-1)
    effective=sp.Matrix([[1+d,d-1],[d-1,1+d]])/2
    assert (eliminated-effective).applyfunc(sp.factor)==sp.zeros(2)
    T=sp.diag(t,1/t)
    cavity=z*eye-T*effective
    den=z*z+d-z*(1+d)*y
    assert sp.factor(cavity.det()-den)==0
    odd=(z+1)*(z-d)/den
    even=(z*z-d+z*(1-d)*y)/den
    for col,row,expected in (
            ([1,-1],[1,-1],even),([1,-1/t],[1,-t],odd)):
        raw=z*(sp.Matrix([row])*cavity.inv()*sp.Matrix(col))[0]-1
        assert sp.factor(raw-expected)==0
    shift=-b/p*(z-1/z)/(2*(u-v))
    ratio=1+b/p*(u-1)/(u-v)
    assert sp.factor(even-shift-ratio*odd)==0  # pointwise before integration
    discriminant=(z*z+d)**2-z*z*(1+d)**2
    integrated_squared=((z+1)*(z-d))**2/discriminant
    assert sp.factor(integrated_squared-(u-p*v+b)/(u-p*v-b))==0
    print("exact Schur complement, both projected integrands, identity and integrated square pass")


def free_odd(z,K,theta):
    p=np.cos(theta)**2
    b=np.sin(theta)**2
    v=np.cos(K)
    # Choose quadratic forms that remain accurate near z=-1 and z=+1.
    def quadratic(x):
        return (z-1)**2+2*(1-x)*z if x>=0 else (z+1)**2-2*(1+x)*z
    low,high=p*v-b,p*v+b
    if K==np.pi:
        low=-1.0
    if K==0:
        high=1.0
    val=np.sqrt(complex(quadratic(low)/quadratic(high)))
    return val if abs(z)>1 else -val


def free_even(z,K,theta):
    u=(z+1/z)/2
    v=np.cos(K)
    t2=np.tan(theta)**2
    return -t2*(z-1/z)/(2*(u-v)) + (1+t2*(u-1)/(u-v))*free_odd(z,K,theta)


def fourier(z,K,theta,n=2048):
    t=np.exp(2j*np.pi*np.arange(n)/n)
    c,s=np.cos(theta),np.sin(theta)
    coin=np.array([[c,-1j*s],[-1j*s,c]])
    stream=np.column_stack((np.exp(1j*K)*np.ones(n),t,1/t,np.exp(-1j*K)*np.ones(n)))
    W=stream[:,:,None]*np.kron(coin,coin)
    out=[]
    for factor in (np.ones(n),1/t,t):
        a=np.column_stack((0*t,1+0*t,-factor,0*t))/np.sqrt(2)
        x=np.linalg.solve(z*np.eye(4)-W,a[:,:,None])[:,:,0]
        out.append(np.mean(2*z*np.sum(a.conj()*x,axis=1)-1))
    return out


def quadrature():
    theta=.51
    cases=[(.8,.42,.91),(.8,1.24,1.04),(-1.6,2.63,1.08),(2.49,-1.1,1.12)]
    errors=[]
    reversed_errors=[]
    for K,E,r in cases:
        z=r*np.exp(1j*E)
        even,odd,reversed_odd=fourier(z,K,theta)
        errors.extend((abs(even-free_even(z,K,theta)),abs(odd-free_odd(z,K,theta))))
        reversed_errors.append(abs(reversed_odd-free_odd(z,K,theta)))
    assert max(errors)<3e-12 and max(reversed_errors)>.1
    print("4x4 quadrature error",max(errors),"reversed-contact control",max(reversed_errors))
    K=.81
    for E in (K,-K):
        z=np.exp(1j*E)
        even,odd,_=fourier(z,K,theta)
        assert abs(even+1j/np.tan(E))<1e-12
        assert abs(odd+1j/np.tan(E/2))<1e-12
    print("both removable cos(E)=cos(K) points agree with literal Fourier integration")


def atomic_weight(K,theta,chi,n=37):
    # Independent relative-coordinate unitary. With nontrivial flat-band
    # degeneracy, sum the *orthogonal projector* from an SVD nullspace.
    coin=np.array([[np.cos(theta),-1j*np.sin(theta)],[-1j*np.sin(theta),np.cos(theta)]])
    basis=np.eye(4*n).reshape(n,4,-1)
    walk=np.einsum("ij,njk->nik",np.kron(coin,coin),basis).astype(complex)
    walk[:,0]*=np.exp(1j*K)
    walk[:,3]*=np.exp(-1j*K)
    walk[:,1]=np.roll(walk[:,1],1,axis=0)
    walk[:,2]=np.roll(walk[:,2],-1,axis=0)
    walk=walk.reshape(4*n,-1)
    contact=np.zeros(4*n)
    contact[1],contact[-2]=1/np.sqrt(2),-1/np.sqrt(2)
    walk+=np.expm1(1j*chi)*np.outer(contact,contact@walk)
    E=np.sign(chi)*np.arccos(np.clip(np.cos(theta)**2*np.cos(K)+
                                      np.sin(theta)**2*np.cos(chi),-1,1))
    if abs(chi)==np.pi and abs(K)==np.pi:
        E=np.pi
    lam=np.exp(1j*E)
    _,sing,Vh=np.linalg.svd(lam*np.eye(4*n)-walk)
    atom=Vh[sing<1e-10]
    return E,np.linalg.norm(atom@contact)**2,len(atom)


def poles():
    theta=.57
    for K,chi in ((.83,1.21),(-.83,-1.21),(0,0),(np.pi,np.pi)):
        E,mass,multiplicity=atomic_weight(K,theta,chi)
        expected=(np.sin(theta) if (K,chi) in ((0,0),(np.pi,np.pi))
                  else np.sin(theta)**2*abs(np.sin(chi)/np.sin(E)))
        print("K,chi,E; ring contact mass; full-ring multiplicity",K,chi,E,mass,multiplicity)
        assert abs(mass-expected)<1e-8
    z=-(1+1e-7)
    kicked=1/free_odd(z,np.pi,theta)
    assert abs((z+1)*kicked/(-2)-np.sin(theta))<1e-6
    print("exceptional pi-kick infinite-volume atom",np.sin(theta))


def even_gap():
    theta,K=.57,.83
    p,b=np.cos(theta)**2,np.sin(theta)**2
    lo,hi=np.arccos(p*np.cos(K)+b),np.arccos(p*np.cos(K)-b)
    def boundary(E):
        u,v=np.cos(E),np.cos(K)
        odd=np.sqrt((u-p*v+b)/(p*v+b-u))
        return ((u-p*v-b)*odd+b*np.sin(E))/(p*(u-v))
    points=np.linspace(lo+1e-8,hi-1e-8,2001)
    vals=boundary(points)
    assert np.all(np.diff(vals)<0)
    limits=[1/np.tan(lo/2),-np.tan(hi/2)]
    assert np.max(abs(vals[[0,-1]]-limits))<1e-3
    for E in (lo+.03,hi-.07):
        even,_,_=fourier(np.exp(1j*E),K,theta)
        assert abs(1j*even-boundary(E))<2e-12
    print("positive gap E edges; i F_even threshold values",lo,hi,*limits)


def near_threshold():
    beta=1.0
    lam=1.0
    expected=(1+beta**2/4)**2/((1+beta**2/4)**2+lam**2)
    for theta in (.1,.02,.004,.001):
        K=beta*theta
        q=lam*theta**2
        c=np.cos(theta)
        b=np.sin(theta)**2
        def omega(k):
            return np.arctan2(np.hypot(np.sin(theta),c*np.sin(k)),c*np.cos(k))
        E=omega(K/2+q)+omega(K/2-q)
        edge=2*omega(K/2)
        u_minus_edge=-2*np.sin((E+edge)/2)*np.sin((E-edge)/2)
        odd=np.sqrt(u_minus_edge/(u_minus_edge-2*b))
        u_minus_v=-2*np.sin((E+K)/2)*np.sin((E-K)/2)
        J=-np.tan(theta)**2*np.sin(E)/u_minus_v
        ratio=1-2*np.tan(theta)**2*np.sin(E/2)**2/u_minus_v
        probability=J**2/(J**2+(ratio*odd)**2)  # chi=pi
        print("threshold sequence theta,K,q,conversion",theta,K,q,probability)
    assert abs(probability-expected)<3e-6
    print("threshold limit",expected)


if __name__=="__main__":
    exact_algebra()
    quadrature()
    poles()
    even_gap()
    near_threshold()
