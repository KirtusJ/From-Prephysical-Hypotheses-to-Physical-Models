"""Data-only animation. PCP-OS supplies rows. Pillow lays out annotated panels on the host."""
from pathlib import Path
import numpy as np
from functools import lru_cache
import sys
from PIL import Image,ImageDraw,ImageFont
from matplotlib import font_manager
import imageio_ffmpeg as ff
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from lattice import replay,need
a=replay()
dest=Path.cwd()
BG='#f6f5ef';NAVY='#142e42'; MUT='#425e6a'; TEAL='#00685e'; AMBER='#a64216'
TINT='#d7e9e2'; PALE='#e8e9e4'; RULE='#b7c6c4'; gold='#ffce66'
@lru_cache(None)
def font(size,style):
    face='DejaVu Serif' if style=='title' else 'DejaVu Sans'
    spec=font_manager.FontProperties(family=face,weight='bold' if style=='bold' else 'normal')
    return ImageFont.truetype(font_manager.findfont(spec),size)
def text(d,x,y,s,size=24,col=NAVY,style='',anchor='la'):
    f=font(size,style)
    box=d.textbbox((x,y),s,font=f,anchor=anchor)
    need(0<=box[0] and box[2]<1920 and box[1]>=0 and box[3]<1080,box)
    d.text((x,y),s,fill=col,font=f,anchor=anchor)
def rgb(s):return np.array(list(bytes.fromhex(s[1:])),dtype=np.uint8)
X=194; D=427; W=384; K=6; Y1=222; Y2=611; R=55
rows=np.arange(241)
cut=np.where(rows<30,5,-13)
observed=np.arange(-40,24)[None,:]>=cut[:,None]
factual=a[:,0]^a[0,0]
effects=a[:,0]^a[:,1]
need(not (factual*observed).any(),'visible')
def grid(dots,top):
    z=np.tile(rgb(PALE),(241,64,1))
    if top:z[observed]=rgb(TINT)
    z[dots==1]=rgb(AMBER if top else NAVY)
    return Image.fromarray(z).resize((W,241*K),Image.Resampling.NEAREST)
imgs=[[grid(data[i],k==0) for i in range(4)] for k,data in enumerate([factual,effects])]
def legend(d,x,y,col,what):
    d.rectangle((x,y+5,x+17,y+22),fill=col)
    text(d,x+29,y,what,21)
def frame(n):
    im=Image.new('RGB',(1920,1080),BG);d=ImageDraw.Draw(im)
    text(d,57,28,'REVERSIBLE LATTICE     /     FOUR PREPARATIONS',19,TEAL,'bold')
    text(d,55,63,'One visible history, four explanations',49,NAVY,'title')
    legend(d,1195,27,TINT,'Observed region')
    legend(d,1502,27,AMBER,'Differs from A')
    legend(d,1195,73,NAVY,'Changes after the flip')
    legend(d,1502,73,PALE,'No difference')
    d.line((56,142,1860,142),fill=RULE,width=2)
    text(d,56,164,'ROW',18,MUT,'bold')
    text(d,55,190,str(n),32,NAVY,'bold')
    t=max(0,n-R+1)
    shown=n-t+1
    for i in range(4):
        x=X+i*D
        text(d,x,161,'ABCD'[i],28,NAVY,'bold')
        text(d,x+45,166,'Source   '+str(a[i,0,0,42]),21,MUT)
        text(d,x+W,166,('Z after flip  '+str(a[i,1,240,49]) if n>=240 else 'Y after flip  '+str(a[i,1,30,49])) if n>=30 else 'Pending',21,TEAL if n>=30 else MUT,'bold','ra')
        for q,y in enumerate([Y1,Y2]):
            d.rectangle((x,y,x+W-1,y+R*K-1),fill='#efeee8')
            im.paste(imgs[q][i].crop((0,t*K,W,(n+1)*K)),(x,y))
            if q==0:
                for lo,hi,col in [(0,29,5),(30,n,-13)]:
                    j=max(lo,t);k=min(hi,n)
                    if j<=k:d.line((x+(40+col)*K,y+(j-t)*K,x+(40+col)*K,y+(k-t+1)*K-1),fill=TEAL,width=2)
            for row in [30,240]:
                if t<=row<=n:
                    u=x+49*K+3;v=y+(row-t)*K+3
                    d.rectangle((u-8,v-8,u+8,v+8),outline=TEAL if not q else AMBER,width=3)
            d.line((x,y+shown*K,x+W-1,y+shown*K),fill=TEAL,width=2)
            if i==0:
                for at in [0,27,54]:
                    if at<=n-t:text(d,x-13,y+at*K+2,str(t+at),17,MUT,'','rm')
        for j in (-40,-13,9,23):
            xx=x+(40+j)*K+3
            d.line((xx,943,xx,951),fill=MUT,width=2)
            text(d,xx,956,str(j),17,MUT,'','ma')
        if 31<=n<=54:
            xx=x+26*K+3
            d.rectangle((xx-8,Y1+30*K-5,xx+8,Y1+32*K+5),outline=NAVY,width=2)
        if n>=31:
            code=''.join(map(str,a[i,0,30:32,26]))
            text(d,x+W,Y1+R*K+15,'−14   '+code,20,NAVY,'bold','ra')
        text(d,x,Y1+R*K+15,'Site 9     '+('Y = '+str(a[i,0,30,49]) if n>=30 else 'Y = ?')+'      '+('Z = '+str(a[i,0,240,49]) if n>=240 else 'Z = ?'),20,TEAL,'bold')
    for yy,title,sub in [(Y1,'Passive','vs. A'),(Y2,'Flip','vs. original')]:
        text(d,36,yy+105,title,22,NAVY,'bold')
        text(d,36,yy+140,sub,19,MUT)
        text(d,36,yy+193,'Time ↓',19,MUT)
    text(d,52,951,'Site →',19,MUT)
    d.line((56,995,1860,995),fill=RULE,width=2)
    if n>=55 and factual[:,t:n+1].any():s='The panels show the latest 55 rows. Differences between the four preparations move left.'
    elif n<30:s='At row 0, flip only site 2. Keep row 1 fixed. The square will mark each reading at site 9.'
    elif n==30:s='First report at site 9. All four give zero. The flip changes the answer in B and D.'
    elif n==31:s='One site beyond the boundary. Rows 30 and 31 at site −14 give four distinct pairs.'
    elif n==32:s='At −14 the second bit says if the report changes. The two bits differ exactly when the source is 1.'
    elif n<55:s='Starting at row 32, even observing site −14 forever reveals no further difference.'
    elif n<240:s='The panels show the latest 55 rows. The hidden differences have moved out of view to the left.'
    else:s='Second report at site 9. The same split returns. Only B and D respond to the source flip.'
    text(d,56,1013,s,25)
    text(d,1854,1015,'PCP-OS    /    04',20,MUT,'bold','ra')
    return im
def movie():
    timeline=[0]*45+sum(([n]*6 for n in range(1,31)),[])+[30]*78+[31]*105+[32]*125+sum(([n]*5 for n in range(33,55)),[])+[54]*72+list(range(55,241))+[240]*105
    enc=[]
    for w,h,crf in [(1920,1080,15),(1280,720,17)]:
        writer=ff.write_frames(str(dest/f'Four-histories-{h}p.mp4'),(w,h),fps=24,codec='libx264',
            pix_fmt_out='yuv420p',quality=None,macro_block_size=1,output_params=['-crf',str(crf),'-threads','3','-preset','fast','-movflags','+faststart'])
        writer.send(None);enc.append(writer)
    prev=None
    try:
        for n in timeline:
            if n!=prev:
                f=frame(n)
                frames=[f.tobytes(),f.resize((1280,720),Image.Resampling.LANCZOS).tobytes()]
                prev=n
            for w,b in zip(enc,frames):w.send(b)
    finally:
        for w in enc:w.close()
    print('Frames',len(timeline))
if __name__=='__main__':
    for n in [0,30,31,32,54,110,240]:frame(n).save(dest/f'Four-{n}.png')
    if '--movie' in sys.argv:movie()
