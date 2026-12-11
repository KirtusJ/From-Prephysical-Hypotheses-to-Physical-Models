"""Director's recomputation of GPTAuditor 2's four-time bound (ZG2-U03).
Predicates fixed before the first run:
 F1 the blocks A_d = P0 W^d P0 (d = 4, 8, 12, 16), computed here from W on a ring of 128 sites,
    equal the auditor's printed blocks to 1e-10.
 F2 the largest eigenvalue of L = 3E_0 + 2E_4 - 2E_12 - 2E_16 (E_t = W^{-t} P0 W^t), computed as the
    largest eigenvalue of D G (8 x 8, G_ts = A_{t-s}), is <= 247/100.
 F3 the digitized markers give 3(.875)+2(.434)-2(.193)-2(.225) = 2.657 > that eigenvalue.
Usage: python3 z5_four_time_check.py OUT.json   (refuses to overwrite)"""
import sys, os, json, numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
N=128; th=np.pi/4
d=2*N; M=np.zeros((d,d),complex); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
for x in range(N):
    xs = x if x<N//2 else x-N
    for ai in range(2):
        for bi,b in enumerate((1,-1)):
            M[2*((x+b)%N)+bi,2*x+ai]+=H[bi,ai]*np.exp(-1j*th*xs)
A={0:np.eye(2,dtype=complex)}
for t in (4,8,12,16): A[t]=np.linalg.matrix_power(M,t)[:2,:2]
ref={4:np.array([[1j,-2-1j],[2-1j,-1j]])/4, 8:np.array([[-15,1],[-1,-15]])/16,
     12:np.array([[-14j,28+14j],[-28+14j,14j]])/64, 16:np.array([[195,-29],[29,195]])/256}
F1=bool(all(np.allclose(A[t],ref[t],atol=1e-10) for t in ref))
ts=[0,4,12,16]; G=np.zeros((8,8),complex)
# G_ts = J* W^t W^{-s} J = A_{t-s}
for i,t in enumerate(ts):
    for j,s in enumerate(ts):
        k=t-s; G[2*i:2*i+2,2*j:2*j+2]= A[k] if k>=0 else A[-k].conj().T
D=np.diag([3,3,2,2,-2,-2,-2,-2]).astype(complex)
ev=np.linalg.eigvals(D@G); lam=float(max(ev.real))
F2=bool(lam<=2.47); m=3*.875+2*.434-2*.193-2*.225; F3=bool(m>lam)
res=dict(F1=F1,F2=F2,F3=F3,lambda_max=lam,imag_max=float(max(abs(ev.imag))),markers_weighted=m,G_min_eig=float(min(np.linalg.eigvalsh(G))))
json.dump(res,open(out,"x"),indent=1); print(res)
