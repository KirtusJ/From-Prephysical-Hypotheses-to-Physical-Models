"""Exact flag and meter Hamiltonians. Bloch vectors are computed from evolved kets."""
from pathlib import Path
from functools import lru_cache
import imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageFont
from scipy.linalg import expm
import numpy as np,json,sys
from evolve import check
@lru_cache(None)
def font(k,n):
    for key in {'b':['segoeuib','DejaVuSans-Bold'],'m':['consola','DejaVuSansMono'],'r':['segoeui','DejaVuSans']}[k]:
        try:return ImageFont.truetype(key+'.ttf',n)
        except OSError:pass
    raise RuntimeError('need Segoe UI or DejaVu Sans')
navy='#091321';white='#edf6fc';muted='#a2b9cc';aqua='#4edbc9';gold='#ffc071'
purple='#d49bf9';grid='#294159';slate='#58738b'
N=240
t=np.arange(N+1)/N
def solve():
    baseline=json.loads(Path('dwell_check.json').read_bytes())['closed']
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    v=np.array([1.,1.,0.,0.])/np.sqrt(2)
    out=[]
    for case in baseline:
        H=np.pi*(case['h']*np.kron(X,np.eye(2))-case['omega']/4*np.kron(np.eye(2)-Z,Z))
        ket=np.array([expm(-1j*u*H)@v for u in t]).reshape(-1,2,2)
        rho=ket@ket.conj().transpose(0,2,1)
        def vec(R):
            return np.stack([2*R[:,0,1].real,-2*R[:,0,1].imag,(R[:,0,0]-R[:,1,1]).real],axis=1)
        a=ket[:,:,0:1];b=ket[:,:,1:2]
        r=vec(rho)
        check(abs((1-r[:,2])/2-case['away']).max()<1e-12,'stored probabilities')
        out.append((r,vec(2*a@a.conj().transpose(0,2,1)),vec(2*b@b.conj().transpose(0,2,1))))
    return out
def sphere_image(R):
    y,x=np.mgrid[-R:R+1,-R:R+1]/R
    u=np.sqrt(np.maximum(0,1-x*x-y*y))
    glow=np.maximum(0,.72*u-.45*x-.5*y)
    pix=np.array([12,26,43])+glow[:,:,None]*np.array([20,39,51])+(1-u[:,:,None])**4*np.array([25,43,59])
    return Image.fromarray(np.dstack((pix,255*(x*x+y*y<=1))).astype('uint8'))
R=171;orb=sphere_image(R)
angle=.53;el=.23
P=R*np.array([[np.sin(angle),np.cos(angle),0],[np.cos(angle)*np.sin(el),-np.sin(angle)*np.sin(el),-np.cos(el)]])
def frame(i,solution):
    im=Image.new('RGB',(1440,810),navy);d=ImageDraw.Draw(im)
    def txt(x,y,s,n=21,col=white,k='r',a='lm'):d.text((x,y),s,font=font(k,n),fill=col,anchor=a)
    def path(a,c,w=2):d.line([tuple(x) for x in a],fill=c,width=w,joint='curve')
    def line(x,y,z,b,c=grid,w=2):d.line((x,y,z,b),fill=c,width=w)
    def dot(p,r,c):
        x,y=p
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    txt(54,40,'COHERENT FLAG    /    TWO-QUBIT SIMULATION',19,aqua,'m')
    txt(54,94,'What a check at the end of a tick can miss',38,white,'b')
    txt(1385,42,'FRACTION OF TICK',16,muted,'m','rm')
    txt(1385,94,'%.3f'%t[i],39,white,'m','rm')
    line(54,137,1385,137)
    for j,(cx,col,label) in enumerate([(370,aqua,'Drive alone'),(1060,gold,'Same drive with a meter')]):
        left=cx-304
        txt(left,178,label,25,white,'b')
        txt(cx+295,179,'AWAY   %5.1f%%'%(max(0.,50*(1-solution[j+1][0][i,2]))),21,col,'m','rm')
        center=np.array([cx,402])
        im.paste(orb,tuple(center-R),orb)
        def draw3(points,c,w=1):path(np.array(points)@P.T+center,c,w)
        for k in range(3):
            v=np.stack([np.cos(2*np.pi*t),np.sin(2*np.pi*t),np.zeros_like(t)],axis=1)
            draw3(np.roll(v,k,axis=1),slate,1)
            v=np.eye(3)[k]
            draw3([-v,v],slate,1)
        txt(cx+98,239,'Full',16,muted)
        txt(cx+98,564,'Away',16,muted)
        r,a,b=solution[j+1]
        if j==1:
            for curve in (a,b):
                if i:draw3(curve[:i+1],purple,2)
                dot(center+P@curve[i],5,purple)
            draw3([a[i],b[i]],purple,1)
        if i:draw3(r[:i+1],col,3)
        p=center+P@r[i]
        path([center,p],white,3)
        dot(center,4,white);dot(p,8,col)
        dot(center+P@np.array([0,0,1]),3,white)
    line(719,163,719,583)
    txt(54,609,'Away probability',18,muted)
    txt(1386,608,'Purple shows the two meter branches. The white arrow gives the reduced flag state.',18,muted,'r','rm')
    for y in (644,701,758):line(108,y,1382,y,grid,1)
    for k in range(5):
        x=108+318.5*k
        line(x,644,x,758,slate if k==2 else grid,1)
        txt(x,782,'%.2f'%(k/4),16,muted,'m','mm')
    txt(90,645,'100%',16,muted,'m','rm');txt(90,757,'0%',16,muted,'m','rm')
    for j,c in [(1,aqua),(2,gold)]:
        v=solution[j][0][:i+1,2]
        points=np.stack([108+1274*t[:i+1],758-57*(1-v)],axis=1)
        if i:path(points,c,3)
        dot(points[-1],5,c)
    return im
if __name__=='__main__':
    s=solve()
    frame(120,s).save('Halfway.png')
    if 'preview' not in sys.argv:
        w=ff.write_frames('Dwell.mp4',(1440,810),fps=16,macro_block_size=2,codec='libx264',quality=None,
          output_params=['-crf','16','-threads','4','-preset','medium','-movflags','+faststart'])
        w.send(None)
        for i in [0]*10+list(range(121))+[120]*32+list(range(121,241))+[240]*21:w.send(frame(i,s).tobytes())
        w.close()
        g=ff.read_frames('Dwell.mp4');meta=next(g)
        check(meta['size']==(1440,810) and meta['fps']==16 and sum(1 for _ in g)==304,'movie')
        print(meta)
