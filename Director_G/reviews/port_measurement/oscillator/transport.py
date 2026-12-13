"""Independent state-space replay. No Arb generating functions used here."""
from evolve import np,Path,json,check,basis,diags,expm_multiply
from scipy.special import roots_hermitenorm,comb
from scipy.stats import binom
from scipy.linalg import expm
from hashlib import sha256

def squeeze(c,g,n):
    m=np.arange(1,n-1)
    f=np.sqrt(m*(m+1))*.5
    G=diags([f,-f],[-2,2],shape=(n,n),format='csr')
    return expm_multiply(np.log(g)*G,np.pad(c,((0,n-len(c)),(0,0))))
def project(c,g,n):
    x=(np.arange(4096)-2047.5)/64
    return (basis(x,n)@basis(x/g,len(c)).T)@c/(64*np.sqrt(g))
def basis_states(c):
    m=np.indices(c.shape).sum(0)%2
    return c*(1-m),c*m
def histogram(c,eta):
    levels=np.arange(len(c))
    to=binom.pmf(levels[:,None],levels[None,:],eta)
    check(np.max(abs(to.sum(0)-1))<1e-12,'probability of retaining k quanta')
    a,b=basis_states(c)
    trace=np.array([(abs(w)**2).sum(1) for w in (a,b)]).T
    return to@trace
def direct_momentum(c,g,eta):
    # Start with the squeezed state. Integrate over calibrated electronics
    # noise and vacuum, using quadrature of the actual nonlinear response.
    p=(np.arange(4096)-2047.5)/64
    F=basis(p,len(c)).T*((-1j)**np.arange(len(c)))
    u,d=basis_states(c)
    spin=(2*((F@u).conj()*(F@d)).real).sum(1)/64
    z,w=roots_hermitenorm(32)
    w=w/np.sqrt(2*np.pi)
    noise=(g*np.sqrt((1-eta)/(2*eta))*z[:,None]+.1*z).ravel()
    mass=(w[:,None]*w).ravel()
    B=np.zeros_like(p)
    for a,t in zip(np.array_split(noise,32),np.array_split(mass,32)):
        x=-np.sin((g*p[:,None]+a)*np.pi/10)
        B+=(x*(3-x*x)/2)@t
    return float(B@spin)
def sweep(c,g,eta):
    S=squeeze(c,g,384)
    direct=project(c,g,384)
    err=np.linalg.norm(direct-S)
    e=float(np.sum((abs(S)**2).sum(1)*np.arange(len(S))))
    H=histogram(S,eta)
    s=H[:,0]-H[:,1]
    f=(-1.)**np.arange(len(S))
    p=float(s@f)
    A=direct_momentum(S,g,eta)
    st=(2/np.sqrt(5))*(2*A+p)
    result=dict(g=g,eta=eta,nx_mean=e,project_error=float(err),A=A,B=p,chsh=float(st))
    result['truncations']={}
    for n in [68,96,160,256]:
        hist=histogram(squeeze(c,g,n),eta)
        result['truncations'][n]=float(((hist[:,0]-hist[:,1])@f[:n])-p)
    result['overflow']={}
    for n in [4,8,12,16,24,32,48,64]:
        # At saturation (record >= n) always return +1, keeping all trials.
        new=np.where(np.arange(len(s))<n,f,1)
        result['overflow'][n]=dict(prob=float(H[n:].sum()),chsh=float((2*A+new@s)*2/np.sqrt(5)))
    check(err<1e-4 and abs(result['truncations'][256])<1e-7,'cutoff')
    return result,H
def local_duals(c,eta):
    # All spin blocks in the x-only state. Independent Kraus summation.
    a,b=basis_states(c)
    A=np.vstack((a,b));pair=A@A.conj().T
    rho=np.zeros_like(pair)
    for l in range(len(c)):
        n=np.arange(l,len(c))
        j=np.diag(np.sqrt(comb(n,l)*eta**(n-l)*(1-eta)**l),l)
        K=np.kron(np.eye(2),j)
        rho+=K@pair@K.T
    r=rho.reshape(2,len(c),2,len(c))
    G=r[0,:,0,:]+r[1,:,1,:]
    L=r[0,:,1,:]
    blocks=np.array([L+L.conj().T,1j*(L-L.conj().T),r[0,:,0,:]-r[1,:,1,:]])
    e,v=np.linalg.eigh(G);d=e[:,None]+e[None,:]
    w=v.conj().T@blocks@v
    gram=np.einsum('kij,lij->kl',w.conj(),w*2/np.maximum(1e-14,d)).real
    co=abs(np.linalg.eigvalsh(blocks)).sum(1)
    return dict(fixed_XZ_opt=float(2*np.hypot(co[0],co[2])),gram=gram.tolist(),
       plane_estimate=float(2*np.sqrt(np.linalg.eigvalsh(gram)[1:].sum())))
def run():
    c=np.load('evolution.npy',allow_pickle=False)[-1]
    c=c/np.linalg.norm(c)
    truth=json.loads(Path('loss.json').read_text())
    out={'gram':local_duals(c,.8),'rows':[]}
    hist={}
    for g,eta in [(1,.8),(2,.8),(3,.8),(3,.9),(3,1.)]:
        row,H=sweep(c,g,eta)
        key='bare' if g==1 else f'before{g}'
        bounds=truth[str(int(100*eta))][key]['x_only_2_1']
        check(abs(row['chsh']-sum(bounds)/2)<1.e-7,'independent parity or momentum')
        print(g,eta,row['chsh'],row['project_error'],row['truncations'][68],flush=True)
        hist[f'g{g}e{int(eta*100)}']=H
        out['rows'].append(row)
    np.savez_compressed('counts.npz',**hist)
    Path('transport.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
