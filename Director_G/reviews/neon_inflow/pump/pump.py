"""Independent orbital pump, with separate transverse-bond current measurements."""
import json
import numpy as np
from scipy.linalg import schur

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
YP, YM = (I+Y)/2, (I-Y)/2
XP, XM = (I+X)/2, (I-X)/2
PHI, THETA = -np.pi/3, np.pi/6


def rz(t):
    return np.diag(np.exp(-1j*t*np.array([1,-1])))


class Pump:
    def __init__(self, lx, ls, uniform=False, phi_x=PHI):
        self.lx, self.ls = lx, ls
        self.momenta = 2*np.pi*np.arange(lx)/lx
        self.width = ls//4
        sites = np.arange(ls)
        self.wall = (sites < self.width) | (sites >= ls-self.width)
        step = np.roll(np.eye(ls),1,axis=0)
        down = np.kron(step.T,YM)+np.kron(np.eye(ls),YP)
        up = np.kron(step,YP)+np.kron(np.eye(ls),YM)
        theta = np.where((sites < ls//2) | uniform, THETA, -THETA)
        mass = np.diag(np.exp(-1j*(theta[:,None]*np.array([1,-1])).ravel()))
        yp = np.array([1,1j]).conj()/np.sqrt(2)
        ym = np.array([1,-1j]).conj()/np.sqrt(2)
        cuts = (ls-self.width-1,self.width-1)
        # Each observation row is the outgoing rail before its conditional shift.
        def blocks(k):
            ux = (XP+np.exp(1j*k)*XM) @ rz(phi_x) @ (np.exp(-1j*k)*XP+XM) @ rz(-phi_x)
            first = np.kron(np.eye(ls), rz(-PHI) @ ux)
            second = np.kron(np.eye(ls),rz(PHI)) @ up @ first
            rows = []
            for s in cuts:
                t = (s+1)%ls
                rows.extend((yp @ first[2*s:2*s+2], ym @ second[2*t:2*t+2]))
            return np.vstack([mass @ down @ second, *rows])
        # The longitudinal step has exactly the three harmonics 0,+1,-1.
        ks = 2*np.pi*np.arange(3)/3
        self.coeff = np.fft.fft(np.stack([blocks(k) for k in ks]),axis=0)/3
        m = self.at(self.momenta)
        assert np.max(abs(m[:,:2*ls].conj().transpose(0,2,1) @ m[:,:2*ls]-np.eye(2*ls))) < 1e-12
        self.start = self.fill(self.momenta)

    def at(self,k):
        z = np.exp(1j*np.asarray(k))[:,None,None]
        return self.coeff[0]+z*self.coeff[1]+z.conj()*self.coeff[2]

    def fill(self,k):
        out = []
        for w in self.at(k)[:,:2*self.ls]:
            tri, basis = schur(w,output='complex')
            phase = np.angle(np.diag(tri))
            which = phase < 0
            assert np.sum(which) == self.ls
            out.append(basis[:,which])
        return np.stack(out)

    def density(self,states):
        return np.sum(abs(states.reshape(self.lx,self.ls,2,self.ls))**2,axis=(0,2,3))

    def wall_variance(self,states):
        restricted = states[:,np.repeat(self.wall,2),:]
        weights = restricted.conj().transpose(0,2,1) @ restricted
        return float(np.trace(weights,axis1=1,axis2=2).real.sum() - np.sum(abs(weights)**2))

    def ramp(self,ticks,direction=1):
        orbitals = self.start.copy()
        currents = np.zeros(2)
        for t in range(ticks):
            k = self.momenta+direction*2*np.pi*(t+.5)/(self.lx*ticks)
            out = self.at(k) @ orbitals
            orbitals = out[:,:2*self.ls]
            rails = np.sum(abs(out[:,2*self.ls:])**2,axis=(0,2)).reshape(2,2)
            currents += rails[:,0]-rails[:,1]
        delta = self.density(orbitals)-self.density(self.start)
        q = float(np.sum(delta[self.wall]))
        assert abs(q-(currents[0]-currents[1])) < 2e-8
        assert abs(np.sum(delta)) < 3e-8
        return dict(lx=self.lx, ls=self.ls, ticks=ticks, direction=direction, wall=q,
                    anti=float(np.sum(delta[~self.wall])), currents=currents.tolist(),
                    initial_wall_number_variance=self.wall_variance(self.start),
                    final_wall_number_variance=self.wall_variance(orbitals),
                    layer_delta=delta.tolist())

    def gap_certificate(self):
        """Enclose the entire k-circle by local Lipschitz bounds with ample numerical margin."""
        def distances(k):
            angles = abs(np.angle(np.linalg.eigvals(self.at([k])[0,:2*self.ls])))
            return np.array([angles.min(),np.pi-angles.max()])
        origin = distances(0)
        target = np.min(origin)/2
        pending = [(0.,2*np.pi)]
        lower_bounds = np.array([np.pi,np.pi])
        visited = 0
        while pending:
            left,right = pending.pop()
            mid = (left+right)/2
            # Two differentiated conditional factors, each with derivative norm one.
            # For a unitary path, each continuously tracked angle moves by at most 2|dk|.
            bound = distances(mid)-(right-left)-1e-9
            visited += 1
            if np.min(bound) > target:
                lower_bounds = np.minimum(lower_bounds,bound)
            else:
                assert right-left > 1e-8
                pending.extend([(left,mid),(mid,right)])
        end = self.fill(self.momenta+2*np.pi/self.lx)
        endpoint_delta = max(abs(self.density(end)-self.density(self.start)))
        assert endpoint_delta < 1e-10
        return dict(ls=self.ls, interval_midpoints=visited, origin_gap_0=origin[0],
                    lower_gap_0=lower_bounds[0], lower_gap_pi=lower_bounds[1],
                    adiabatic_endpoint_max_layer_delta=float(endpoint_delta))


if __name__ == '__main__':
    full = Pump(12,20)
    thin = Pump(12,8)
    small = Pump(12,4)
    result = dict(main=[full.ramp(n) for n in (60,120,240)], reverse=full.ramp(120,-1),
                  uniform=Pump(12,20,uniform=True).ramp(120),
                  paired=Pump(12,20,phi_x=0).ramp(120),
                  thin=[thin.ramp(n) for n in (60,240,960,3840,15360)],
                  small=[small.ramp(n) for n in (60,240,960)],
                  gaps=[p.gap_certificate() for p in (small,thin,full)])
    print(json.dumps(result,indent=2))
