"""Verify the sampled readouts and lossless field before encoding."""
import numpy as np,imageio_ffmpeg as ff,json,sys,hashlib
from PIL import Image
from scipy.ndimage import convolve
from pathlib import Path as P
def check(test):
    if not test:raise ArithmeticError('detector check')
src=P('exposures/frames')
d=json.loads(P('flight.json').read_text())
r=np.fromfile('events.bin',dtype='<i4').reshape(97,12000)
logs=(src/'detector.log').read_text()
rows=np.array([list(map(int,s.split()[1:])) for s in logs.splitlines() if s.startswith('COUNTS ')])
check(np.array_equal(rows[:,0],np.arange(97)))
check(np.array_equal(rows[:,1],(r!=0).sum(1)) and np.array_equal(rows[:,2],(r>0).sum(1)))
check(np.array_equal(rows[:,1],[row['recorded'] for row in d['rows']]))
out=P(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
path=out/'Free-flight.mp4'
writer=ff.write_frames(str(path),(1280,720),fps=16,codec='libx264',quality=None,
    output_params=['-crf','12','-preset','fast','-threads','2','-movflags','+faststart'])
writer.send(None)
f=np.arange(-4,5)**2
kernel=np.rint(255*np.exp(-(f[:,None]+f)/2.8))
for i in range(97):
    with Image.open(src/f'{i:03}.png') as im:
        check(im.size==(1280,720))
        if i in (0,48,96):
            im.save(out/f'Exposure-{i:02}.png')
            def field(idx):
                raw=np.bincount(idx-1,minlength=1280*720).reshape(720,1280)
                return convolve(raw,kernel,mode='constant')
            a=field(r[i][r[i]>0]);b=field(-r[i][r[i]<0])
            channels=[]
            for ca,cb,bg in [(34,255,5),(210,119,10),(255,48,18)]:
                c=ca*a+cb*b
                channels.append(bg+(255-bg)*c//(c+42500))
            check(np.array_equal(np.asarray(im)[74:662],np.stack(channels,-1)[74:662]))
        writer.send(im.tobytes())
writer.close()
reader=ff.read_frames(str(path));meta=next(reader)
check(meta['size']==(1280,720) and meta['fps']==16)
err=[]
for i,raw in enumerate(reader):
    a=np.asarray(Image.open(src/f'{i:03}.png')).astype(int)
    err.append(float(abs(a-np.frombuffer(raw,dtype=np.uint8).reshape(a.shape)).mean()))
check(len(err)==97 and max(err)<4)
meta=dict(frames=97,peak_mean_rgb_diff=max(err),accepted=int(rows[:,1].sum()),outside=int((r==0).sum()),
          hash=hashlib.sha256(path.read_bytes()).hexdigest())
print(meta)
P('flightcheck.json').write_text(json.dumps(meta,indent=2)+'\n')
