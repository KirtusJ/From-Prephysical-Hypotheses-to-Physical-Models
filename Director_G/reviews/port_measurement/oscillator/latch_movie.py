"""Two autonomous recording experiments, rendered from complex Lindblad solutions."""
from latch_check import build,expm_multiply,np,json,Path,check
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as video
import sys
@lru_cache(None)
def font(k,n):
    for name in {'b':['segoeuib','DejaVuSans-Bold'],'m':['consola','DejaVuSansMono'],'r':['segoeui','DejaVuSans']}[k]:
        try:return ImageFont.truetype(name+'.ttf',n)
        except OSError:pass
    raise ValueError('need Segoe UI or DejaVu Sans')
bg='#091421';fg='#f5f4ed';muted='#a0b4c7';green='#60e0c7';amber='#ffbf73';blue='#87bbff';grid='#294056'
report=json.loads(Path('latch_check.json').read_bytes())
marker=np.array(report['marker']['trajectory'])
def solve(g):
    L,_=build(g,0,0)
    x=np.zeros(676);x[-1]=1
    s=expm_multiply(L,x,start=0,stop=80,num=321).reshape(-1,26,26)
    u=np.diagonal(s.real,axis1=1,axis2=2)
    saved=next(z for z in report['runs'] if z['g']==g and z['d']==z['q']==0)
    check(abs(u[::4,15]-np.array(saved['P'])[:,2]).max()<1e-11,'sample agreement')
    return u
def frame(t,data=None):
    im=Image.new('RGB',(1440,810),bg);d=ImageDraw.Draw(im)
    def txt(x,y,s,n=21,col=fg,k='r',a='lm'):
        d.text((x,y),s,font=font(k,n),fill=col,anchor=a)
    def ln(x,y,u,v,col=grid,n=2):d.line((x,y,u,v),fill=col,width=n)
    def bar(x,y,w,f,col):
        d.rectangle((x,y,x+w,y+15),fill=grid)
        if f>0:d.rectangle((x,y,x+w*f,y+15),fill=col)
    def orb(x,y,p,r,color):
        d.ellipse((x-r,y-r,x+r,y+r),outline=grid,width=2)
        r*=max(0,p)**0.5
        if r>=.55:d.ellipse((x-r,y-r,x+r,y+r),fill=color)
    a=data is not None
    txt(55,42,'OPEN QUANTUM CLOCK     /     MODEL SIMULATION                         '+('01   ONE-WAY CAPTURE' if a else '02   REVERSIBLE CAPTURE'),19,green,'m')
    txt(55,96,'Faster capture can slow the write' if a else 'A full record can hide a reset',41,fg,'b')
    txt(1385,44,'TIME',17,muted,'m','rm')
    txt(1385,94,'%06.2f'%(t/4) if a else '%04d'%marker[t,0],39,fg,'m','rm')
    ln(55,140,1385,140)
    if a:
        ln(720,165,720,718)
        for i,(g,c) in enumerate([(1,green),(32,amber)]):
            x=55+685*i
            u=data[i][t]
            txt(x,188,'Capture rate  '+str(g),26,c,'b')
            txt(x+640,190,'PREPARATION',16,muted,'m','rm')
            ln(x+28,252,x+604,252)
            for k in range(10):orb(x+28+64*k,252,u[25-k],26,blue)
            for h in range(4):
                txt(x+93+72*h,623,'012F'[h],18,muted,'m','mm')
                txt(x+38,564-72*h,'012F'[h],18,muted,'m','mm')
                for j in range(4):
                    f=h==j==3
                    orb(x+93+72*h,564-72*j,u[h*4+j],32,c if f else blue)
            txt(x+195,665,'Clock A  →',18,muted,'r','mm')
            txt(x+5,456,'B',18,muted,'b')
            txt(x+383,355,'Both latched',21,muted)
            txt(x+380,413,'%6.2f%%'%(100*u[15]),42,c,'m')
            bar(x+383,451,242,u[15],c)
            txt(x+383,527,'All-trial CHSH',21,muted)
            txt(x+380,579,'%.5f'%(2.0225115382592*u[15]),40,fg,'m')
            txt(x+383,631,'Above 2' if 2.0225115382592*u[15]>2 else 'At or below 2',18,c)
        ln(55,726,1385,726)
        txt(55,765,'Disk area gives the probability of each joint clock position. F means latched. Unwritten answers are fair.',21,muted)
    else:
        txt(55,192,'Both flags start full. Each resets at rate 1/537 and can latch again at rate 1.',25,fg)
        txt(55,245,'Conditioned on both flags initially full',19,muted)
        def pt(i,f):return (125+7.7*i,647-345*f)
        for y in [0,.25,.5,.75,1]:
            x,v=pt(0,y);ln(x,v,895,v);txt(109,v,'%d%%'%(100*y),18,muted,'m','rm')
        for i in range(0,101,20):
            x,y=pt(i,0);txt(x,y+27,str(i*10),18,muted,'m','mm')
        for j,c in [(1,blue),(2,green),(3,amber)]:
            pts=[pt(i,marker[i,j]) for i in range(t+1)]
            if t:d.line(pts,fill=c,width=4)
            x,y=pts[-1];d.ellipse((x-6,y-6,x+6,y+6),fill=c)
        for j,(c,label) in enumerate([(blue,'Full now'),(green,'Continuously full'),(amber,'Full again after reset')]):
            y=302+130*j
            txt(997,y,label,22,c,'b')
            txt(995,y+53,'%6.2f%%'%(100*marker[t,j+1]),39,fg,'m')
            bar(998,y+88,348,marker[t,j+1],c)
        ln(55,726,1385,726)
        txt(55,765,'A separate bit marks the first reset. Ignoring that bit recovers the original clock dynamics.',21,muted)
    return im
if __name__=='__main__':
    data=[solve(1),solve(32)]
    frame(40,data).save('Latch.png')
    frame(100).save('Reset.png')
    if 'preview' not in sys.argv:
        w=video.write_frames('Latch.mp4',(1440,810),fps=24,macro_block_size=2,codec='libx264',quality=None,
           output_params=['-crf','16','-preset','medium','-threads','4','-movflags','+faststart'])
        w.send(None)
        for i in range(369):w.send(frame(min(i,320),data).tobytes())
        for i in range(250):w.send(frame(min(i//2,100)).tobytes())
        w.close()
        f=video.read_frames('Latch.mp4');info=next(f)
        check(info['size']==(1440,810) and info['fps']==24,'meta')
        check(sum(1 for _ in f)==619,'count')
        print(info)
