"""Group-coordinate sweep with effective and elementary sixth-root phases."""
import numpy as np
from loop_preparation import uniform, sign_loop, plaquette, electric_pulse
standard=(2-plaquette)*uniform
basis=[uniform,sign_loop,standard]
assert np.allclose([[np.vdot(i,j) for i in basis] for j in basis],np.eye(3))
positive=sign_loop>0
for magnetic in (1,2):
    before=np.exp(-1j*magnetic*np.pi*plaquette/3)*uniform
    amps=[np.vdot(v,before) for v in basis]
    for k in range(3):
        state=electric_pulse(before,k*np.pi/3)
        mix=sum(abs(z)**2*np.sum(abs(electric_pulse(v,k*np.pi/3)[positive])**2)
                for z,v in zip(amps,basis))
        prob=np.sum(abs(state[positive])**2)
        expected={1: ([36,51,69],52,32), 2: ([36,9,63],36,0)}
        fringe,baseline,standard_mass=expected[magnetic]
        assert abs(prob*72-fringe[k])<1e-10
        assert abs(mix*72-baseline)<1e-10
        assert abs(abs(amps[2])**2*72-standard_mass)<1e-10
        print(magnetic,k,round(prob*72),round(mix*72),round(abs(amps[2])**2*72))
