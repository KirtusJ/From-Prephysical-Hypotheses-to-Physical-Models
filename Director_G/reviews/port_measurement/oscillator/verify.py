"""Compute signed observables independently of the native color map."""
from pathlib import Path as P
import numpy as np, json, hashlib, re
from scipy.linalg import expm
from evolve import spatial,check
from PIL import Image
step=11.2/256
grid=(np.arange(256)-127.5)*step
def witness(C,n):
    # Extend before exponentiating. Compare two padding sizes below.
    t=np.diag(np.sqrt(np.arange(1,n)/2),1)
    F=expm(10j*(t+t.T))[:len(C),:len(C)].real
    signs=1-2*(np.indices(C.shape).sum(0)%2)
    return float(np.vdot(C*signs,F@C).real)
def expected_color(s,r):
    # Direct, continuous transfer function against the quantized guest raster.
    fg=np.array([246,244,240]);bg=np.array([9,17,29])
    delta=np.where((r>0)[...,None],[75,229,248],[255,144,67])-fg
    return bg+(fg+abs(r[...,None])*delta-bg)*np.minimum(1,np.sqrt(np.pi*s))[...,None]
def audit(gap,folder):
    fn=P(f'coeff{gap}.npy')
    check(hashlib.sha256(fn.read_bytes()).hexdigest()==json.loads(P('solver.json').read_text())[str(gap)]['coeff_sha256'],'data provenance')
    C=np.load(fn,allow_pickle=False)
    folder=P(folder)
    logs=(folder/f'gap{gap}.log').read_text()
    rows=np.array([list(map(int,row.split()[1:])) for row in logs.splitlines() if row.startswith('MASS ')])
    check(len(rows)==161 and np.array_equal(rows[:,0],np.arange(161)),'sequence')
    raw=rows[:,1:].astype(float)
    raw[:,1:]/=raw[:,:1];raw[:,0]*=step**2/2**47
    stats=[];colors=[];uncut=[]
    for i,M in enumerate(C):
        u,v=spatial(M,grid)
        s=abs(u)**2+abs(v)**2
        z=abs(u)**2-abs(v)**2;x=2*(u.conj()*v).real
        mass=s.sum()
        stats.append([mass*step**2,abs(x).sum()/mass,abs(z).sum()/mass,z.sum()/mass])
        uncut.append(np.sqrt(np.pi*s.max()))
        if i==80:fringe=float(np.sum(np.cos(10*grid)[:,None]*z)*step**2)
        path=folder/f'{i:03}.png'
        if path.exists():
            pix=np.array(Image.open(path)).astype(float)
            for left,r in [(65,x),(703,z)]:
                actual=pix[132:644:2,left:left+512:2].transpose(1,0,2)[:,::-1]
                ref=expected_color(s,r/np.maximum(1e-25,s))
                colors.append(abs(ref-actual).max())
    data=np.array(stats)
    maxima=abs(raw-data).max(0)
    bound=(data[:,1]**2+data[:,2]**2).max()
    W=witness(C[80],200)
    out=dict(max_error_mass_Dx_Dz_Z=maxima.tolist(),min_crop_mass=float(data[:,0].min()),
             max_Dx2_plus_Dz2=float(bound),max_brightness_before_cap=float(max(uncut)),
             mean_Z_mid=float(data[80,3]),W_mid_crop=fringe,W_mid_extended=W,
             W_blurred={str(s):float(W*np.exp(-50*s*s)) for s in (0.05,0.1,0.2,0.3)},
             panels_checked=len(colors),worst_RGB_level_error=float(max(colors)) if colors else None)
    print(gap,out,flush=True)
    check(max(maxima)<1e-5 and bound<1+1e-10 and data[:,0].min()>.9999,'quantized statistics')
    check(not colors or max(colors)<5,'palette orientation and RGB')
    check(abs(witness(C[80],256)-W)<1e-11 and abs(fringe-W)<2.e-5,'fringe convergence')
    if gap==0:check(abs(W-.5)<1.e-10,'analytic fringe')
    return out
if __name__=='__main__':
    P('verification.json').write_text(json.dumps({g:audit(g,f) for g,f in [(0,'control'),(2,'active')]},indent=2)+'\n')
