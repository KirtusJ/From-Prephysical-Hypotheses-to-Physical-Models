"""Simulated quadrature densities in the rotating frame. Occupation data from the PCP-OS run."""
from exchange import snapshot,load,np,Path,json,check
from evolve import basis
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg as video
import sys
from functools import lru_cache
BG='#08121d'; FG='#edf3f7'; SOFT='#a4bcd0'; BLUE='#58dbea'; GOLD='#ffb35b'; GRID='#2c4357'
@lru_cache(None)
def font(size,kind):
    for f in {'r':['segoeui.ttf','DejaVuSans.ttf'],'b':['segoeuib.ttf','DejaVuSans-Bold.ttf'],
              'm':['consola.ttf','DejaVuSansMono.ttf']}[kind]:
        try:return ImageFont.truetype(f,size)
        except OSError:pass
    raise ValueError('need Segoe UI or DejaVu Sans')
q=(np.arange(224)-111.5)/14
x=basis(q,76).T
y=basis(q[::-1],38).T
par=(-1.)**np.indices((76,1,24)).sum(0)
def fields(c):
    out=[]
    for mode in [1,0]:
        v=c*(((-1j)**(np.arange(76)%4))[:,None,None] if mode else 1.)
        # For a spin X read, multiply the negative Z sector by -1 for X-.
        def prob(v):
            k=(x@v.reshape(76,-1)).reshape(224,38,24)
            r=(y@k.transpose(1,0,2).reshape(38,-1)).reshape(224,224,24)
            return (abs(r)**2).sum(2)/2
        u,d=prob(v),prob(v*par)
        P=u+d
        t=((u-d)/(P+1e-20))[:,:,None]
        base=np.array([4,11,20])
        light=1-np.exp(-3.4*np.sqrt(P[:,:,None]))
        hue=np.array([219,237,255])+np.maximum(0,t)*[-148,9,-4]+np.maximum(0,-t)*[36,-58,-164]
        a=base+(hue-base)*light
        out.append((Image.fromarray(a.round().astype('uint8')).resize((464,464),Image.Resampling.LANCZOS),float(P.sum()/196)))
    return out
def frame(i,f,rows):
    im=Image.new('RGB',(1440,810),BG)
    d=ImageDraw.Draw(im)
    def txt(x,y,s,size=19,color=FG,k='r',anchor='lm'):
        d.text((x,y),s,fill=color,font=font(size,k),anchor=anchor)
    def line(x,y,r,s,col=GRID,w=1):d.line([x,y,r,s],fill=col,width=w)
    txt(44,36,'QUANTUM OPTICS    /    RESONANT EXCHANGE                                      DIRECTOR CODEX    •    THEORETICAL SIMULATION',17,SOFT,'m')
    txt(43,88,'Energy exchange between a signal and a finite pump',35,FG,'b')
    txt(1391,84,f'Pulse   {100*i/96:5.1f}%',25,FG,'m','rm')
    line(44,126,1392,126);line(44,125,44+1348*i/96,125,BLUE,3)
    for left,name,pair in zip([70,580],['Signal momentum','Signal position'],f):
        txt(left,161,name,22,FG,'b')
        txt(left+464,161,'Pump position ↑',17,SOFT,'r','rm')
        im.paste(pair[0],(left,190))
        d.rectangle([left-1,189,left+464,654],outline=GRID)
        for k in [-6,-3,0,3,6]:
            u=left+232+29*k;v=422-29*k
            line(u,655,u,661,SOFT);line(left-7,v,left-1,v,SOFT)
            txt(u,675,str(k),16,SOFT,'m','mm')
            txt(left-12,v,str(k),16,SOFT,'m','rm')
    r=rows[i]
    txt(1090,161,'Energy by mode',22,FG,'b')
    txt(1090,202,'Mean in signal quanta',17,SOFT)
    for n,label,col,value in [(0,'Signal',FG,r[0]),(1,'Pump  ×  2','#b09fff',2*r[1])]:
        t=252+54*n
        txt(1090,t,label,21,col)
        txt(1392,t,f'{value:.4f}',24,col,'m','rm')
    line(1090,343,1392,343)
    txt(1090,375,'Total',21)
    txt(1392,375,f'{r[0]+2*r[1]:.4f}',24,FG,'m','rm')
    for k in [0,6,12]:
        t=597-13*k
        line(1122,t,1392,t)
        txt(1110,t,str(k),16,SOFT,'m','rm')
    for j,color in [(0,FG),(1,'#b09fff')]:
        pts=[(1122+k*270/96,597-13*(j+1)*row[j]) for k,row in enumerate(rows[:i+1])]
        if i:d.line(pts,fill=color,width=3)
        u,v=pts[-1];d.ellipse((u-4,v-4,u+4,v+4),fill=color)
    txt(1122,620,'Start',16,SOFT);txt(1392,620,'End',16,SOFT,'r','rm')
    txt(1090,671,'Pump above level 4',18)
    txt(1392,671,f'{100*sum(r[7:]):.2f}%',21,FG,'m','rm')
    line(44,705,1392,705)
    for left,col,label in [(48,BLUE,'Spin +X'),(184,GOLD,'Spin −X'),(324,'#dbeeff','Balanced')]:
        d.ellipse((left,733,left+12,745),fill=col)
        txt(left+22,739,label,18)
    txt(500,739,'Brightness shows joint probability density on a fixed nonlinear scale.',18,SOFT)
    txt(48,778,'Separate quadrature settings in a rotating frame. Each view shows a fresh preparation before transmission loss.',17,SOFT)
    txt(1392,778,f'PCP-OS    /    {i+1:03}/097',16,SOFT,'m','rm')
    return im
def run():
    rows=np.array(json.loads(Path('mixer_guest.json').read_text())['frames'])[:,1:]/2**46
    check(rows.shape==(97,40),'frames')
    c=load()
    test='--test' in sys.argv
    if not test:
        w=video.write_frames('Exchange.mp4',(1440,810),fps=12,macro_block_size=2,codec='libx264',quality=None,
            output_params=['-crf','15','-preset','medium','-threads','4','-movflags','+faststart'])
        w.send(None)
    masses=[]
    for i in ([0,48,96] if test else range(97)):
        f=fields(snapshot(c,i/96));masses.append([m for _,m in f])
        im=frame(i,f,rows)
        if i in [0,48,96]:im.save(f'Exchange-{i}.png')
        if not test:
            for _ in range(8 if i in (0,96) else 1):w.send(im.tobytes())
        if i%24==0:print(i,masses[-1],flush=True)
    if not test:
        w.close()
        reader=video.read_frames('Exchange.mp4')
        meta=next(reader)
        count=sum(1 for _ in reader)
        check(meta['size']==(1440,810) and meta['fps']==12 and count==111,'video replay')
        Path('projection.json').write_text(json.dumps(dict(frames=count,grid=224,window=[-8,8],
             integrated_mass_bounds=[np.min(masses),np.max(masses)]),indent=2)+'\n')
if __name__=='__main__':run()
