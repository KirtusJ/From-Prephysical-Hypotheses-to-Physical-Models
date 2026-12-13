"""Build a nine-tile detail shot. Invoke from the source directory."""
from pathlib import Path as P
import sys,subprocess,shutil,os
from evolve import check
gap=int(sys.argv[1]);index=int(sys.argv[2])
check(gap in (0,2) and 0<=index<=160,'known scene')
base=P.cwd()
temp=base/f'high{gap}'
temp.mkdir(exist_ok=True)
def adapt(name,pairs):
    s=(base/name).read_text()
    for a,b in pairs:
        check(s.count(a)==1,a)
        s=s.replace(a,b)
    (temp/name).write_text(s)
for f in ['screen.c','evolve.py','solver.json',f'coeff{gap}.npy']:
    shutil.copyfile(f,temp/f)
adapt('renderer.py',[('sz*2','sz*3'),('w//4','w//6'),("w//2}","w//3}"),
   ('left+w//2','left+w//3'),('y+h//2','y+h//3')])
adapt('graph.c',[('int k=2/scale','int k=1')])
adapt('compile_scene.py',[('(np.arange(256)-127.5)*11.2/256','(np.arange(1536)-767.5)*11.2/1536'),
    ('for i in range(161):','for i in indices:'),('enumerate(f.drawing[end:])','zip(indices,f.drawing[end:])')])
adapt('oscillator.c',[('#define N 256','#define N 1536'),
    ('static void tile(int x,int y,Pixel c){','static void tile(int x,int y,Pixel c){\n x-=ox;y-=oy;if((Pixel)x>=width||(Pixel)y>=height)return;'),
    ('p[0]=p[1]=p[width]=p[width+1]=c;','p[0]=c;'),
    ('int x=(k%N)*2,y=132+(k/N)*2;', 'int x=k%N,y=396+k/N;'),
    ('tile(65+x','tile(195+x'),('tile(703+x','tile(2109+x'),
    ('scale=1','scale=3'),('fill(0,0,1280','for(int j=0;j<9;j++){ox=1280*(j%3);oy=720*(j/3);\n     fill(0,0,1280'),
    ('flip(frame,kb);','flip(j,kb);}')])
subprocess.run([sys.executable,'-B','compile_scene.py',str(gap),str(index),str(index+1),'1'],cwd=temp,check=True)
if len(sys.argv)>3:
    subprocess.run([sys.executable,'-B',str(base/'capture.py'),str(P(sys.argv[3]).resolve()),'tiles',f'frame{index}'],cwd=temp,check=True)
