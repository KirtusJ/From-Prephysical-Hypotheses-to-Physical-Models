"""Closed two-qubit control under two different read instruments."""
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

from scipy.linalg import schur
def solve():
    h=np.array([[1,1],[1,-1]])
    U=np.kron(h,h)@np.diag([1,1,1j,-1j])/2
    D,V=schur(U,output='complex')
    H=-(V*np.angle(D.diagonal()))@V.conj().T
    check(np.linalg.norm(H-H.conj().T)<1e-12 and np.linalg.norm(expm(-1j*H)-U)<1e-12,'log')
    initial=np.diag([1.,0,0,0])
    P=np.diag([1.,0,1,0])
    def at(t,r):
        W=expm(-1j*t*H)
        return W@r@W.conj().T
    a=at(3,initial)
    b=P@a@P
    check(abs(np.trace(b)-.5)<1e-12,'conditioning')
    b*=2
    c=np.diag(b.diagonal())
    frames=[]
    for n in range(145):
        a=at(n/48,initial)
        frames.append((n/48,False,a,a))
    for n in range(97):
        frames.append((3+n/96,True,at(n/96,b),at(n/96,c)))
    check(abs(np.trace(frames[-1][2][:2,:2])-1)<1e-12 and abs(np.trace(frames[-1][3][:2,:2])-.5)<1e-12,'output')
    for _,cut,x,y in frames:
        for j,r in enumerate((x,y)):
            check(abs(np.trace(r@r)-(0.5 if cut and j else 1))<1e-11,'purity')
    return frames
def view(t,cut,X,Y):
    im=Image.new('RGB',(1440,810),navy)
    d=ImageDraw.Draw(im)
    def txt(x,y,s,n=21,c=white,k='r',a='lm'):d.text((x,y),s,font=font(k,n),fill=c,anchor=a)
    def ln(x,y,u,v,c=grid,w=2):d.line((x,y,u,v),fill=c,width=w)
    def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    txt(54,38,'TWO-QUBIT SIMULATION     /     SAME UNITARY AT EVERY TICK',18,aqua,'m')
    txt(54,86,'What changes when a reader hides one bit?',38,white,'b')
    txt(1382,36,'TICK',16,muted,'m','rm')
    txt(1384,84,'%.2f'%t,36,white,'m','rm')
    ln(56,144,1380,144)
    for i in range(5):
        x=56+i*331
        dot(x,144,6,slate)
        txt(x,169,str(i),16,muted,'m','mm')
    ln(56,144,56+331*t,144,aqua,3)
    dot(56+331*t,144,8,aqua)
    if not cut:
        label='Start in 00. Skip ticks 1 and 2. Both devices evolve identically until the read at tick 3.'
    elif t<3.99:
        label='Tick 3    /    Both readers report B = 0 with probability ½. Follow that branch in each device.'
    else:
        label='Tick 4    /    Given B = 0 at tick 3, the two readers predict different probabilities for A = 0.'
    txt(720,211,label,23,white,'r','mm')
    ln(720,263,720,703)
    for j,r in enumerate([X,Y]):
        l=54+697*j;c=[aqua,gold][j]
        txt(l,277,['Read B alone','Read A and B, then hide A'][j],26,c,'b')
        names=['00','01','10','11']
        for i,name in enumerate(names):
            txt(l+75+i*73,334,name,17,muted,'m','mm')
            txt(l+15,384+i*73,name,17,muted,'m','mm')
            for k in range(4):
                x=l+75+k*73;y=384+i*73
                d.rounded_rectangle((x-34,y-34,x+34,y+34),radius=5,fill=('#1b3043' if k==i else '#101f31'))
                z=r[i,k];rad=31*np.sqrt(abs(z))
                if rad>=.6:
                    dot(x,y,rad,c if i==k else purple)
                    if i!=k:ln(x,y,x+rad*np.cos(np.angle(z)),y-rad*np.sin(np.angle(z)),navy,3)
        txt(l+372,368,'Probability of A = 0',21,muted)
        a=np.clip(np.trace(r[:2,:2]).real,0,1)
        txt(l+369,426,'%5.1f%%'%(100*a),49,c,'m')
        ln(l+375,479,l+607,479,grid,16)
        if a>0:ln(l+375,479,l+375+232*a,479,c,16)
        txt(l+372,553,'State purity',20,muted)
        txt(l+371,600,'%.3f'%np.trace(r@r).real,32,white,'m')
        txt(l+172,667,'Density matrix',18,muted,'r','mm')
    ln(54,721,1385,721)
    txt(54,765,'Disk area gives entry magnitude. Purple marks coherence, with a line for phase. Intermediate times use one Hamiltonian choice.',18,muted)
    return im
if __name__=='__main__':
    data=solve()
    view(*data[145]).save('JointRead.png')
    view(*data[-1]).save('JointResult.png')
    if 'preview' not in sys.argv:
        w=ff.write_frames('Joint.mp4',(1440,810),fps=20,macro_block_size=2,codec='libx264',quality=None,
          output_params=['-crf','16','-threads','4','-preset','medium','-movflags','+faststart'])
        w.send(None)
        for i in [0]*16+list(range(145))+[144]*18+[145]*52+list(range(145,242))+[241]*52:w.send(view(*data[i]).tobytes())
        w.close()
        g=ff.read_frames('Joint.mp4');meta=next(g)
        check(meta['size']==(1440,810) and meta['fps']==20 and sum(1 for _ in g)==380,'movie')
        print(meta)
