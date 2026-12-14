"""Follow-up to failed C0 (my program labelled '+' as the eigenvalue -1 at k=0, i.e. omega=pi, the
statement's '-'). Predicate C0b (fixed before run): with '+' := eigenvalue e^{-i arcsin(sin k/sqrt2)} as in the
statement, tr(P_+V)(0) = 1/sqrt2 to 1e-12, and |tr(P_+V)(k) - cos k/sqrt(1+cos^2 k)| < 1e-12 on 1000 k.
Command: python3 control_followup.py -> control_followup_result.txt"""
import numpy as np
from sym import Symbol, H, U
ex = Symbol('example', [('S', 1), ('C', H)])
k = np.linspace(0, 2*np.pi, 1000)
Uk = U(ex.factors, k); V = 1j*np.conj(np.swapaxes(Uk,1,2)) @ __import__('sym').dU(ex.factors, k)
w, vec = np.linalg.eig(Uk)
target = np.exp(-1j*np.arcsin(np.sin(k)/np.sqrt(2)))
i = np.argmin(abs(w - target[:,None]), axis=1); idx = np.arange(len(k))
u = vec[idx,:,i]; u = u/np.linalg.norm(u,axis=1)[:,None]
vp = np.real(np.einsum('ki,kij,kj->k', u.conj(), V, u))
err = np.max(abs(vp - np.cos(k)/np.sqrt(1+np.cos(k)**2)))
with open('control_followup_result.txt','x') as f:
    s = 'v_+(0)=%.15f  max err vs formula=%.2e  sep at 0=%.6f  C0b %s' % (vp[0], err, abs(w[0,0]-w[0,1]), 'PASS' if abs(vp[0]-2**-0.5)<1e-12 and err<1e-12 else 'FAIL')
    print(s); f.write(s+'\n')
