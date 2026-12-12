"""Build a film of complementary measurement settings from one trajectory."""
from pathlib import Path as P
import subprocess,sys,shutil
from evolve import check
base=P.cwd()
work=base/'paired'
work.mkdir(exist_ok=True)
for f in ['evolve.py','screen.c','renderer.py','graph.c','solver.json','coeff2.npy']:
    shutil.copyfile(f,work/f)
def adapt(name,pairs):
    s=(base/name).read_text()
    for a,b in pairs:
        check(s.count(a)==1,a)
        s=s.replace(a,b)
    (work/name).write_text(s)
adapt('compile_scene.py',[
    ('b.tobytes()+v.tobytes()', "b.tobytes()+np.rint(basis(q*12/7,68).T*2**18).astype('<i4').tobytes()+v.tobytes()"),
    ("'Spin and motion'","'Two settings'"),("'TWO-MODE OSCILLATOR'","'SEPARATE PREPARATIONS'"),
    ("'X readout'","'X and momentum'"),("'Z readout'","'Z and position'"),
    ("'Spin along the coupling axis'","'Horizontal   p from -9.6 to 9.6'"),
    ("'Spin along the preparation axis'","'Horizontal   x from -5.6 to 5.6'"),
    ("'Brightness follows the square root of position density'","'Vertical   y from -5.6 to 5.6     /     Brightness follows square root density'")])
adapt('oscillator.c',[
    ('const Z *C){','const Z *C,int mom){'),
    ('for(int k=0;k<N;k++)for(int x=0;x<N;x++){','''if(mom){
    B+=N*NX;
    for(int i=0;i<NX;i++)for(int k=0;k<N;k++){
      Z a=mid[i][k];
      if(i&1)a=(Z){a.i,-a.r};
      if(i&2)a=(Z){-a.r,-a.i};
      mid[i][k]=a;
    }
  }
  for(int k=0;k<N;k++)for(int x=0;x<N;x++){'''),
    ('paint_state(int frame)','paint_state(int frame,int mom)'),
    ('tile(65+x','if(mom)tile(65+x'),('tile(703+x','else tile(703+x'),
    ('emit("MASS ")','emit(mom?"MOM ":"MASS ")'),
    ('fields+N*NX','fields+2*N*NX'),('synth(all+k*NX*NY);','synth(all+k*NX*NY,0);'),
    ('paint_state(frame);','paint_state(frame,0);synth(all+k*NX*NY,1);paint_state(frame,1);')])
subprocess.run([sys.executable,'-B','compile_scene.py','2','0','161','1'],cwd=work,check=True)
if len(sys.argv)>1:
    subprocess.run([sys.executable,'-B',str(base/'capture.py'),str(P(sys.argv[1]).resolve()),'frames','pair'],cwd=work,check=True)
