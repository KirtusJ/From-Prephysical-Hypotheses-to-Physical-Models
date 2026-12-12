"""Independent one-excitation propagation, partial trace and two-station read."""
import numpy as np
from scipy.linalg import expm

a, m1, m2, b = np.eye(4)
vac, only_b, only_a, _ = np.eye(4)


def pulse(source, destination, angle):
    coupling = np.outer(source,destination.conj())
    return expm(-1j*angle*(coupling+coupling.conj().T))


def output(k,u,phase):
    bright = np.sqrt(k)*np.exp(1j*phase)*m1 + np.sqrt(1-k)*m2
    state = pulse(b,bright,np.pi/2) @ pulse(a,m1,np.arcsin(np.sqrt(u))) @ a
    arriving = state[0]*only_a + state[3]*only_b
    left_behind = np.vdot(state[1:3],state[1:3]).real
    assert np.isclose(left_behind,(1-k)*u)
    return np.outer(arriving,arriving.conj())+left_behind*np.outer(vac,vac)


def detector(x,z):
    obs = np.eye(4)
    obs[1:3,1:3] = [[z,x],[x,-z]]
    return obs


def bell(rho,sigma,angle):
    product = np.kron(rho,sigma).reshape((2,)*8)
    local_order = product.transpose(0,2,1,3,4,6,5,7).reshape(16,16)
    z,x = detector(0,1),detector(1,0)
    plus = detector(np.sin(angle),-np.cos(angle))
    minus = detector(-np.sin(angle),-np.cos(angle))
    return np.trace(local_order @ (np.kron(z,plus+minus)+np.kron(x,plus-minus))).real


for k in (0,.25,1/np.sqrt(2),.8,.95,1):
    for u in (.125,.25,.5,1):
        for phi in (0,.3,np.pi):
            rho, other = output(k,u,0),output(k,u,phi)
            p,q,z = 1-u,k*u,(1-k)*u
            theta=np.pi/4
            expected=2*(p*p+q*q+z*z)+4*p*q*(np.cos(theta)+np.cos(phi)*np.sin(theta))
            assert abs(bell(rho,other,theta)-expected)<1e-12

k=.8
advantage=np.sqrt(2)*k-1
u=advantage/(2*(advantage+k*(1-k)))
for send in (.5,u):
    state=output(k,send,0)
    print("overlap", k,"send",send,"CHSH",bell(state,state,np.pi/4))
# Single-launch phase means equal; phase difference differs.
states=[output(1,.5,phase) for phase in (0,np.pi)]
stable=np.mean([bell(r,r,np.pi/4) for r in states])
independent=np.mean([bell(r,s,np.pi/4) for r in states for s in states])
print("same mean transfer, stable and independent signs",stable,independent)
assert np.isclose(stable,1+np.sqrt(2)) and np.isclose(independent,1+1/np.sqrt(2))
