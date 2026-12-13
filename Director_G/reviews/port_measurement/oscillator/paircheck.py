from verify import *
from evolve import basis
import sys,shutil
out=P(sys.argv[1])
src=P('paired/frames')
records=(src/'pair.log').read_text().splitlines()
rows=np.array([[int(x) for x in r.split()[1:]] for r in records if r.startswith('MOM ')])
check(np.array_equal(rows[:,0],np.arange(161)),'paired frame sequence')
C=np.load('coeff2.npy',allow_pickle=False)
B=basis(grid*12/7,68).T*((-1j)**np.arange(68))
D=basis(grid,48)
errs=[];masses=[]
for i,c in enumerate(C):
    f=B@c@D
    p=abs(f)**2/2
    s=p+p[::-1,::-1]
    ref=expected_color(s,(2*p-s)/np.maximum(1e-25,s))
    im=np.asarray(Image.open(src/f'{i:03}.png'))
    a=np.asarray(Image.open(P('active')/f'{i:03}.png'))
    check(np.array_equal(a[132:644,703:1215],im[132:644,703:1215]),'Z field changed')
    actual=im[132:644:2,65:577:2].transpose(1,0,2)[:,::-1]
    errs.append(float(abs(ref-actual).max()))
    masses.append(float(s.sum()*step**2*12/7))
masserr=max(abs(rows[:,1]*step**2*12/7/2**47-np.array(masses)))
rec=dict(frames=len(errs),max_rgb=max(errs),min_mass=min(masses),max_mass_error=float(masserr))
print(rec,flush=True)
check(max(errs)<5 and min(masses)>.9999 and masserr<1.e-5,'momentum field')
P('paircheck.json').write_text(json.dumps(rec,indent=2)+'\n')
shutil.copyfile(src/'080.png',out/'Two-settings.png')
