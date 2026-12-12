"""Certify time series and scan-converted framebuffer locations. Join tiles without resampling."""
from pathlib import Path as P
import numpy as np
from PIL import Image
from scipy.linalg import expm
import hashlib,json
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
p=P('capture')
s=(p/'serial.log').read_text(errors='replace')
j=json.loads((p/'identity.json').read_text())
need(j['elf'] in s and j['kernel']+' (measured; equal' in s and
     'Research ended DONE: exit 0' in s and '5 frames shown' in s,'run')
need(hashlib.sha256(P('scene.c').read_bytes()).hexdigest()==j['source'],'source')
data=np.array([[int(n) for n in l.split()[1:]] for l in s.splitlines() if l.startswith('DATA ')])
need(data.shape==(1801,4) and np.array_equal(data[:,0],np.arange(1801)),'grid')
H=np.diag([0.,3.,1.,2.]);H[1,2]=H[2,1]=1.
Q=np.eye(4)[[1,0,3,2]]
states=[]
for a in [0,.7]:
    r=np.zeros((4,4),complex)
    for sign in [-1,1]:
        A=(np.eye(4)+sign*Q)/2
        v=expm(-1j*a*A@H@A)@A[:,0]
        r+=sign*np.outer(v,v.conj())
    states.append(r)
expected=[]
for t in np.arange(1801)*np.pi/600:
    U=expm(-1j*t*H)
    expected.append([np.cos(2*t)]+[np.trace(Q@U@r@U.conj().T).real for r in states])
err=np.max(abs(data[:,1:]/1e9-expected),axis=0)
need(err.max()<1.6e-6,err)
im=Image.new('RGB',(3840,2160))
for k in range(4):
    tile=Image.open(p/f'sample{k+1}.png')
    need(tile.size==(1920,1080),'tile')
    im.paste(tile,(1920*(k%2),1080*(k//2)))
# Require every projected sample at both resolutions to carry curve ink, allowing
# overlapping curves and the small white marker halos at the three guides.
def check(a,scale):
    seen=0
    for i,(spin,project,rotation) in enumerate(expected):
        x=round((154+.6*i)*scale)
        for val in [spin,project,rotation]:
            y=round((636-218*val)*scale)
            patch=a[y-2*scale:y+2*scale+1,x-2*scale:x+2*scale+1]
            if np.min(patch[:,:,1])<146:seen+=1
    need(seen>=5380,seen)
    return seen
lo=np.asarray(Image.open(p/'sample0.png'))
hi=np.asarray(im)
counts=[check(lo,1),check(hi,2)]
need(np.mean(np.abs(lo.astype(float)-hi[::2,::2].astype(float)))<4,'frame alignment')
im.save('Clock_4K.png')
report=dict(maximum_errors=err.tolist(),tested_values=5403,curve_ink_counts=counts,
            resolution=list(im.size),frame_count=j['frames'],sha256=hashlib.sha256(P('Clock_4K.png').read_bytes()).hexdigest())
P('render_check.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
