"""A gauge ambiguity and a coherent-port read for the single-channel EM network."""
import numpy as np

C=(2*np.ones((3,3))-3*np.eye(3))/3
D=np.diag([1,1,-1])
assert np.allclose(C.T@C,np.eye(3))
# Eq. 9 propagation factors can be moved across the node by a diagonal similarity.
for q1,q2 in [(0,0),(.31,-.47),(1.07,2.19)]:
    shift=np.diag(np.exp(1j*np.array([-q1-q2,q2,q1])))
    W=shift@C
    Wp=shift@D@C@D
    for t in (1,2,5,17):
        a=np.linalg.matrix_power(W,t)
        b=np.linalg.matrix_power(Wp,t)
        assert np.allclose(b,D@a@D)
        assert np.allclose(abs(a)**2,abs(b)**2)
    assert np.allclose(np.poly(W),np.poly(Wp))
for T in (C,D@C@D):
    print("row",T[0],"delta=0,pi/2,pi")
    for delta in (0,np.pi/2,np.pi):
        state=np.array([0,1,np.exp(1j*delta)])/np.sqrt(2)
        print(round(float(abs((T@state)[0])**2),9))
    mixed=np.diag([0,.5,.5])
    assert np.isclose((T@mixed@T.T)[0,0],4/9)
