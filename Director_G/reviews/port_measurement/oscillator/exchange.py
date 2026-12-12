"""Resolve the full pulse and check native PCP-OS time stepping against independent spectral blocks."""
from pump import *
from pump_space import score
from hashlib import sha256
def pump():
    return np.array([41,-20-1j,19,-8,6-1j])/np.sqrt(2544)
def snapshot(c,s):
    return evolve(c,pump(),.95*s,cap=76,keep=1)
def run():
    c=np.load('evolution.npy')[-1]
    c=c/np.linalg.norm(c)
    nx0=float(np.arange(68)@(abs(c)**2).sum(1))
    nb0=float(np.arange(5)@abs(pump())**2)
    raw=json.loads(Path('mixer_guest.json').read_text())
    check(sha256(Path('mixer_guest.c').read_bytes().replace(b'\r\n',b'\n')).hexdigest()==raw['source'],'C digest')
    mx=np.zeros(3);out=[]
    for i,counts in enumerate(raw['frames']):
        check(counts[0]==i and len(counts)==41,'guest frame')
        C=snapshot(c,i/96)
        r=read(C,nx0+2*nb0)
        R=C.transpose(1,0,2).reshape(38,-1);rho=R@R.conj().T
        p=rho.diagonal().real
        y=np.array(counts[1:])/2**46
        mx=np.maximum(mx,[abs(y[0]-r['nx']),abs(y[1]-r['nb']),max(abs(p-y[2:]))])
        out.append(dict(step=i,theta=.95*i/96,**r,pump_purity=float(np.linalg.norm(rho)**2),
                       above_four=float(p[5:].sum())))
    check(len(out)==97 and max(mx)<2e-5 and abs(out[-1]['S']-raw['S'])<5e-6,'guest comparison')
    W=score(c,4,.95)
    ev=np.linalg.eigvalsh(W)
    h=pump()
    P=np.real(h.conj()@W@h)
    check(abs(P-out[-1]['S'])<1e-10 and abs(P-2.003222798393002/(np.linalg.norm(np.load('evolution.npy')[-1])**2))<1e-10,'spectral check')
    cuts=[float(max(abs(np.linalg.eigvalsh(np.delete(np.delete(W,i,0),i,1))))) for i in range(5)]
    def jitter(sigma):
        F=np.exp(-.5*sigma**2*(np.arange(5)[:,None]-np.arange(5))**2)
        return float((h.conj()@(W*F)@h).real)
    from scipy.optimize import brentq
    root=brentq(lambda s:jitter(s)-2,0,.2)
    noise={str(s):jitter(np.deg2rad(s)) for s in [0,1,2,3,4,5,10,25,90]}
    data=dict(max_guest_error=mx.tolist(),guest_S=raw['S'],spectrum=ev.tolist(),cuts=cuts,
       dephased=float(abs(h)**2@W.diagonal().real),gaussian_phase_deg=noise,crossing_deg=float(np.rad2deg(root)),
       energy0=nx0+2*nb0)
    print(data,flush=True)
    for i in [0,24,48,72,96]:print(out[i],flush=True)
    data['trajectory']=out
    Path('exchange.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':run()
