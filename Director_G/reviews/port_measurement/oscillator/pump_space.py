"""Compress the score to a Hermitian form on the *initial* pump ladder."""
from pump import np,load,eigh_tridiagonal,obs,check,Path,json,time
def blocks(M,theta):
    # d[q,t,n] = amplitude for input |n,t> to become |n+2(t-q),q>
    d=np.zeros((M+34,M+1,68))
    for j in range(M+34):
        for par in [0,1]:
            k=np.arange(j+1)
            i=2*k+par
            f=np.sqrt(((i+1)*(i+2)*(j-k))[:-1])/2
            w,V=eigh_tridiagonal(np.zeros(len(i)),f)
            D=(-1j)**(k%4)
            T=D[:,None]*((V*np.exp(1j*w*theta))@V.T)*D.conj()
            check(np.max(abs(T.imag))<1e-11,'unitary real')
            p=k[(i<68)&(j-k<=M)]
            d[j-k[:,None],j-p,i[p]]=T[:,p].real
    check(np.max(abs((d*d).sum(0)-1))<1e-10,'isometry')
    return d
def score(c,M,theta):
    d=blocks(M,theta)
    N=2*M+68
    a,b=obs(N)
    z=b[:,None]*((-1.)**(np.arange(N)[:,None]+np.arange(c.shape[1])))
    W=np.zeros((M+1,M+1),complex)
    for q,am in enumerate(d):
        first=max(0,q-33)
        n=2*(M-q)+68
        w=np.zeros((n,M-first+1,c.shape[1]),complex)
        for t in range(first,M+1):
            r=2*(t-q)
            w[max(0,r):r+68,t-first]=am[t,max(0,-r):,None]*c[max(0,-r):]
        h=3*(a[:n,:n]@w.reshape(n,-1)).reshape(w.shape)+w*z[:n,None,:]
        def flat(x):return x.swapaxes(0,1).reshape(M-first+1,-1)
        W[first:,first:]+=flat(w).conj()@flat(h).T
    check(np.max(abs(W-W.conj().T))<1e-11,'Hermitian')
    return W*2/np.sqrt(10)
if __name__=='__main__':
    c=load()
    M=36
    results={}
    for theta in [.15,.2,.225,.25,.275,.3,.325,.35,.375,.4,.45,.5,.55,.6,.7,.8,1,1.5,2]:
        W=score(c,M,theta)
        mx=[np.linalg.eigvalsh(W[:j+1,:j+1])[-1] for j in range(M+1)]
        base=next((i for i,x in enumerate(mx) if x>2),None)
        print(theta,base,round(max(W.diagonal().real),4),*[round(mx[i],5) for i in [8,12,16,20,24,32,36]],flush=True)
        results[str(theta)]=[float(x) for x in mx]
    Path('pump_space.json').write_text(json.dumps(results,indent=2)+'\n')
