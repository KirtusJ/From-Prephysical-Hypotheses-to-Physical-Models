"""Reassemble the native tiles with no resizing. Check each field at full scale."""
from pathlib import Path as P
from PIL import Image
from verify import expected_color
from evolve import check,spatial
import numpy as np,json,sys
g,i=int(sys.argv[1]),int(sys.argv[2])
out=P(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
src=P(f'high{g}/tiles')
logs=(src/f'frame{i}.log').read_text()
check(logs.count(f'MASS {i} ')==9,'tile index')
pic=Image.new('RGB',(3840,2160))
for j in range(9):
    with Image.open(src/f'{j:03}.png') as tile:
        check(tile.size==(1280,720),'tile size')
        pic.paste(tile,(1280*(j%3),720*(j//3)))
q=(np.arange(1536)-767.5)*11.2/1536
u,v=spatial(np.load(f'coeff{g}.npy')[i],q)
s=abs(u)**2+abs(v)**2
z=abs(u)**2-abs(v)**2;x=2*(u.conj()*v).real
worst=[]
for left,r in [(195,x),(2109,z)]:
    img=np.asarray(pic.crop((left,396,left+1536,1932))).transpose(1,0,2)[:,::-1]
    worst.append(float(abs(img-expected_color(s,r/np.maximum(1e-25,s))).max()))
check(max(worst)<5,'tile orientation or field')
result=dict(worst_RGB=worst,mass=float(s.sum()*(11.2/1536)**2),width=3840,height=2160,gap=g,index=i)
print(result)
(out/f'Detail-{g}.json').write_text(json.dumps(result,indent=2)+'\n')
pic.save(out/f'Detail-{g}.png')
pic.thumbnail((880,495))
pic.save(f'proof{g}.png')
