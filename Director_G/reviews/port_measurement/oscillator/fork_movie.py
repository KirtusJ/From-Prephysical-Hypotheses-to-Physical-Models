"""Render solved joint probabilities. Fixed color transfer and no frame normalization."""
from pathlib import Path
import json
from functools import lru_cache
import numpy as np
from PIL import Image,ImageFont,ImageDraw
import imageio_ffmpeg as video
from evolve import check

@lru_cache(None)
def font(k,n):
    for name in {'b':['segoeuib','DejaVuSans-Bold'],'m':['consola','DejaVuSansMono'],'r':['segoeui','DejaVuSans']}[k]:
        try:return ImageFont.truetype(name+'.ttf',n)
        except OSError:pass
    raise ValueError('need Segoe UI or DejaVu Sans')
bg='#091320';white='#f1f5f8';dim='#a3b7cc';mint='#60e4c6';gold='#ffc573';grid='#2a4057'
colors=np.array([[13,28,46],[23,58,94],[35,106,154],[39,187,184],[190,235,172],[255,192,93],[255,250,229]])
def transfer(x):
    y=np.clip((np.log10(np.maximum(x,1e-10))+10)/7,0,1)
    return np.stack([np.interp(y,np.linspace(0,1,len(colors)),c) for c in colors.T],-1).astype('uint8')
states=np.load('fork_states.npy',mmap_mode='r')
data=json.loads(Path('fork_check.json').read_bytes())
p=np.array(data['samples'])
trap=np.array(data['trap']['done'])
def frame(j):
    im=Image.new('RGB',(1440,810),bg);d=ImageDraw.Draw(im)
    def say(x,y,s,size=20,c=white,k='r',a='lm'):
        d.text((x,y),s,font=font(k,size),fill=c,anchor=a)
    def line(x,y,u,v,c=grid,w=1):d.line((x,y,u,v),fill=c,width=w)
    say(45,36,'QUANTUM WALK    /    THEORETICAL SIMULATION',18,mint,'m')
    say(45,81,'Two clocks after one preparation',37,white,'b')
    say(1392,44,'UNIT HOPPING     /     TIME',17,dim,'m','rm')
    say(1392,85,'%05.2f'%(j/4),38,white,'m','rm')
    line(45,116,1392,116)
    a=states[j]/2**50
    z=a[10:].reshape(208,208)**2
    im.paste(Image.fromarray(transfer(z.T[::-1])).resize((624,624),Image.Resampling.NEAREST),(82,137))
    for k in range(0,208,40):
        x=83+3*k;y=759-3*k
        say(x,782,str(k),15,dim,'m','mm');say(66,y,str(k),15,dim,'m','rm')
        line(x,761,x,766,dim);line(76,y,81,y,dim)
    say(708,782,'A',17,mint,'b');say(29,144,'B',17,mint,'b')
    for i,s in enumerate(['Joint clock position','Probability per site']):
        say(103,163+27*i,s,19,white if i==0 else dim,'b' if i==0 else 'r')
    im.paste(Image.fromarray(transfer(10**np.linspace(-10,-3,225)[None,:])).resize((225,10)),(104,213))
    say(103,242,'≤ 1e-10',16,dim,'m');say(327,242,'≥ 1e-3',16,dim,'m','rm')
    say(764,159,'Preparation path',24,white,'b')
    say(1390,159,'10 SITES',16,dim,'m','rm')
    line(788,215,1367,215,grid,3)
    for i,val in enumerate(a[:10]**2):
        x=788+64*i
        d.ellipse((x-20,195,x+20,235),outline=grid,width=2)
        r=19*val**.25
        if r>=1:d.ellipse((x-r,215-r,x+r,215+r),fill=gold)
        say(x,254,str(i-10),15,dim,'m','mm')
    say(764,289,'Disk area scales with amplitude magnitude.',17,dim)
    line(764,316,1392,316)
    say(764,352,'Both records written',20,dim)
    say(1110,352,'All-trial CHSH score',20,dim)
    say(762,407,'%7.3f%%'%(100*p[j,1]),45,mint,'m')
    say(1110,407,'%.5f'%p[j,5],45,white,'m')
    say(764,463,'Unfinished answers contribute zero correlation.',18,dim)
    line(764,493,1392,493)
    say(764,527,'Completion probability',23,white,'b')
    say(1388,528,'56–80   TEST WINDOW',16,mint,'m','rm')
    x0=812;y0=726
    def pt(t,v):return (x0+576*t/320,y0-154*v)
    d.rectangle([pt(224,1),pt(320,0)],fill='#123339')
    for v in (0,.5,1):
        x,y=pt(0,v);line(x,y,1388,y);say(798,y,'%.1f'%v,15,dim,'m','rm')
    for i in range(0,321,64):
        x,y=pt(i,0);say(x,y+19,str(i//4),15,dim,'m','mm')
    if j:d.line([pt(k,p[k,1]) for k in range(j+1)],fill=mint,width=3)
    if j>=8:d.line([pt(8*k,trap[k]) for k in range(j//8+1)],fill=gold,width=3)
    x,y=pt(j,p[j,1]);d.ellipse((x-5,y-5,x+5,y+5),fill=white)
    line(812,780,838,780,mint,4);say(848,779,'Resonant',17)
    line(1015,780,1041,780,gold,4);say(1051,779,'Start energy +6',17)
    say(1389,779,'Time',16,dim,'m','rm')
    return im
if __name__=='__main__':
    import sys
    frame(288).save('Fork.png')
    if 'preview' not in sys.argv:
        w=video.write_frames('Fork.mp4',(1440,810),fps=20,macro_block_size=2,codec='libx264',quality=None,
           output_params=['-crf','16','-preset','medium','-threads','4','-movflags','+faststart'])
        w.send(None)
        for i in range(321):w.send(frame(i).tobytes())
        w.close()
        f=video.read_frames('Fork.mp4');info=next(f)
        check(info['size']==(1440,810) and info['fps']==20,'meta')
        check(sum(1 for _ in f)==321,'count')
        print(info)
