"""Scattering remark, own simulation. Second signing on a ring N=80 as stand-in for the line (T small: no wrap-around).
Predicates: S1 eigenphases theta(k) in [pi/4,3pi/4], sums in [pi/2,3pi/2], |differences|<=pi/2.
S2 an aligned (K=+1) pair of separated packets meeting through a sign contact (-1 when x1=x2): the K=-1 weight peaks during
contact, and at the last step is less than 1/4 of the peak and lower than 10 steps earlier (note claims decay to 0 asymptotically).
Contact is my own; the note's R1 contact is not specified in the text. Deterministic, no seed."""
import numpy as np,os,sys
O='/tmp/rv1/work/scat_result.txt'
if os.path.exists(O): sys.exit('refuse to overwrite')
f=open(O,'x')
def say(s): print(s);f.write(s+'\n')
N=80;D=2*N;U=np.zeros((D,D));r=2**-.5
for x in range(N):
    U[2*((x+1)%N),2*x]=r;U[2*((x+1)%N),2*x+1]=-r;U[2*((x-1)%N)+1,2*x]=r;U[2*((x-1)%N)+1,2*x+1]=r
assert np.abs(U.T@U-np.eye(D)).max()<1e-12
C=(U+U.T)/2;K=(U-U.T)/2;w,v=np.linalg.eigh(C);th=np.arccos(w);J=K@v@np.diag(1/np.sin(th))@v.T
assert np.abs(J@J+np.eye(D)).max()<1e-9
s=th[:,None]+th;d=abs(th[:,None]-th)
ok=th.min()>=np.pi/4-1e-9 and th.max()<=3*np.pi/4+1e-9 and s.min()>=np.pi/2-1e-9 and s.max()<=1.5*np.pi+1e-9 and d.max()<=np.pi/2+1e-9
say(f'S1 {"PASS" if ok else "FAIL"} theta/pi [{th.min()/np.pi:.4f},{th.max()/np.pi:.4f}]')
def pk(x0,k0,right):
    x=np.arange(N);g=np.exp(-(x-x0)**2/18.);a=np.zeros((N,2),complex)
    # choose branch by group velocity: take U(k0) eigenvector
    M=r*np.array([[np.exp(-1j*k0),-np.exp(-1j*k0)],[np.exp(1j*k0),np.exp(1j*k0)]]);ww,vv=np.linalg.eig(M)
    val=[abs(vv[0,i])**2-abs(vv[1,i])**2 for i in (0,1)];i=int(np.argmax(val) if right else np.argmin(val))
    a=(g*np.exp(1j*k0*x))[:,None]*vv[:,i][None];a=a.real.reshape(-1);return a/np.linalg.norm(a)
A=np.outer(pk(25,1.57,True),pk(55,1.57,False))
KA=lambda A:-(J@A@J.T)
A=(A+KA(A))/2;A/=np.linalg.norm(A)
same=np.repeat(np.repeat(1-2*np.eye(N),2,0),2,1)
wm=[]
for t in range(61):
    B=(A-KA(A))/2;wm.append(np.sum(B*B));A=same*(U@A@U.T)
x=np.repeat(np.arange(N),2)
pt=int(np.argmax(wm));say(f'S2 {"PASS" if wm[-1]<wm[pt]/4 and wm[-1]<wm[-11] else "FAIL"} peak {wm[pt]:.4f} at t={pt}; every 5: {[round(float(z),4) for z in wm[::5]]}')
