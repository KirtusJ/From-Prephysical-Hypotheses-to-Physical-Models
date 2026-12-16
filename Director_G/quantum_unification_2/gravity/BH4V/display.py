"""Validation on the recommended display region of the BH4V fields."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import MOVIE,readstate,curvature,check,np,digest,interp,rms,rows_csv,write,diagnose,basis

def mask(i,x,z):
    # Minimum clearance is a diagnostic cut, not a second trapped surface.
    exc=.18+.12*np.clip(i/512-1,0.,1.)
    return (np.hypot(x,z-.5)>=exc)&(x<=1.95)&(z<=1.95)

def region(d,i):
    q=np.arange(.0125,1.4376,.025)
    x,z=np.meshgrid(np.sinh(q),np.sinh(q))
    keep=mask(i,x,z)
    x,z=x[keep],z[keep]
    fields=[]
    for k in (32,64,128):
        u=readstate(d,k,i)
        cur=curvature(u,k,1.)
        tar=np.zeros_like(u)
        tar[:,:,:2]=cur[:,:,1:3]
        fields.append(interp(x,z,tar,k,order=6)[0][:,:2])
    a,b=(fields[j]-fields[j+1] for j in (0,1))
    r,w,_=diagnose(u,k,1.)
    m=mask(i,r[:,None],r[None,:])
    e,bm=w[-2:]
    c=cur[:len(r),:len(r),:]
    return dict(step512=i,coarseE=rms(a[:,0]),fineE=rms(b[:,0]),coarseB=rms(a[:,1]),
                fineB=rms(b[:,1]),maxE=max(abs(b[:,0])),maxB=max(abs(b[:,1])),
                peakE=max(e[m]),peakB=max(bm[m]),H=rms(w[0,m]),M=rms(w[1,m]),
                Hmax=max(abs(w[0,m])),Mmax=max(abs(w[1,m])),
                echeck=rms((e-c[:,:,1])[m]),bcheck=rms((bm-c[:,:,2])[m]))

def display(d,out):
    source=d/'r128'/'surfaces.csv'
    # Preserve a complete, portable, exact representation of the two tracked
    # meridians. No inferred horizon is written for a missing time.
    sf=rows_csv(source)
    data=[]
    r=np.sinh((np.arange(224)+.5)/128)
    th=np.linspace(0,np.pi,2049)
    M0,M1=[basis(64,c,th)[0] for c in (0.,.5)]
    for i in MOVIE:
        u=np.load(d/'r128'/'fields'/('%04d.npy'%i),allow_pickle=False)
        regionmask=mask(i,r[:,None],r[None,:])
        e,b=u[regionmask,7],u[regionmask,8]
        req=.18+.12*np.clip(i/512-1,0.,1.)
        rows=[s for s in sf if int(s['step512'])==i]
        radii=[np.exp(mat@np.array([float(s['c%d'%j]) for j in range(64)]))
               for mat,s in zip((M1,M0),rows)]
        R=radii[0]
        center=.5+R*np.cos(th)
        if len(rows)>1:
            alpha=np.arctan2(R*np.sin(th),center)
            a=np.array([float(rows[1]['c%d'%j]) for j in range(64)])
            margin=np.exp(basis(64,0.,alpha)[0]@a)-np.hypot(R*np.sin(th),center)
            gap=min(margin)
        else:
            gap=''
        row=dict(step512=i,mask=req,upperMin=min(R),minSouth=min(center),
                 commonGap=gap,Emax=max(e),Bmax=max(b),
                 WeylMin=min(8*(e-b)),WeylMax=max(8*(e-b)))
        data.append(row)
    write(out,'display',data)
    write(out,'region',[region(d,i) for i in (0,128,256,280,384,512,768,1024,1184,1280)])
    with (out/'horizons.csv').open('xb') as f: f.write(source.read_bytes())

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('data',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    display(args.data,args.out)
