"""Check the late ramp (begins at pi), including the usually omitted Y component."""
from evolve import np,json,check,Path,basis
from scipy.special import erf
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from ramp import move
C=np.load('coeff2.npy',allow_pickle=False)[80]
i,j=np.indices(C.shape); mask=(i+j)%2
diag=i+2*j+2*mask
x=2.5*np.sqrt(np.arange(1,len(C))/2)[:,None]
y=3.2*np.sqrt(np.arange(1,C.shape[1])/2)[None,:]
def ramp(t):
    if not t:return C
    def f(s,a):
        c=a.reshape(C.shape)
        return (-1j*diag*c+(1-s/t)*move(c,x,y)).ravel()
    sol=solve_ivp(f,(0,t),C.ravel(),method='DOP853',rtol=1e-11,atol=1e-13)
    check(sol.success,'integration')
    return sol.y[:,-1].reshape(C.shape)
p=(np.arange(2048)-1023.5)/64
M=basis(p,len(C)).T
def measure(c,s):
    d=M*((-1j)**np.arange(len(C)))
    cross=2*((d@(c*(1-mask))).conj()*(d@(c*mask))).sum(1).T/64
    z=(abs(M@(c*(1-mask)))**2-abs(M@(c*mask))**2).sum(1)/64
    r=-np.sign(p) if not s else -erf(p/(np.sqrt(2)*s))
    a=r@cross;b=z@np.cos(10*p)*np.exp(-50*s*s)
    k=np.pi/10
    atten=lambda w:np.exp(-.5*(s*w)**2)
    U=-((9*atten(k)*np.sin(k*p)+atten(3*k)*np.sin(3*k*p))/8)@cross
    V=((9*atten(10)*np.cos(10*p)-atten(30)*np.cos(30*p))/8)@z
    return dict(A=float(a.real),Ay=float(a.imag),B=float(b),S=float(a.real**2+b*b),
                CHSH=float(2*(3*U.real+V)/np.sqrt(10)))
out={t:measure(ramp(t),.1) for t in (0,.1,.15)}
a,y0,b=out[0]['A'],abs(out[0]['Ay']),out[0]['B']
crit=lambda f:float(np.rad2deg(brentq(f,0,.50)))
result=dict(late=out,ideal=measure(C,0),fixed_Z_toward_Z=crit(lambda t:(a*np.cos(t))**2+b*b-1-np.sin(t)),
    independent_setting_cones=crit(lambda t:(a*np.cos(t)-y0*np.sin(t))**2+(b*np.cos(t))**2-1-np.sin(2*t)),
    Y_tilt_fixed_Z=crit(lambda t:(a*np.cos(t)-y0*np.sin(t))**2+b*b-1))
print(result)
Path('tilt.json').write_text(json.dumps(result,indent=2)+'\n')
