"""Compute the BH4V trajectory. This exports fields. It does not draw frames."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from horizon import solve, assess, basis
from evolve import np,initial,curvature,evolve,mesh,check
import csv,hashlib,time,math

FIELDS=('gxx','gzz','gyy','gxz','chi','alpha','K','E2','B2')
COEFFS=64
SAMPLES=tuple(sorted(set(range(0,1281,128))|{272,276,280,281,282,284,288,320,352,360,368,1180,1184,1186,1188,1192}))
MOVIE=tuple(sorted(set(range(0,1281,8))|set(range(276,285))|set(range(1180,1191))))
# Add every diagnostic sample as an actual field slice.
MOVIE=tuple(sorted(set(MOVIE)|set(SAMPLES)))

def row(step,label,a,d,u,k,center):
    met=assess(a,d,u,k,center=center,order=8,nodes=125)
    test=assess(a,d,u,k,center=center,order=6,nodes=111)
    check(np.all(np.isfinite(met)) and np.all(np.isfinite(test)),'surface finite')
    south=center-np.exp(basis(len(a),center,np.array([np.pi]))[0]@a)[0]
    return [step,step/512,label,center,center+met[0],south,*met[1:],max(abs(test[4:6])),*a]

def savearray(path,data):
    with path.open('xb') as stream: np.save(stream,data,allow_pickle=False)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def compact(u,inv,n):
    r=mesh(inv,n/inv)[0][3:-3]
    w=np.exp(-4*initial(r[:,None],r[None,:],1.)[0])
    v=u[:n,:n]
    fld=curvature(u[:n+4,:n+4],inv,1.)[:n,:n]
    out=np.empty((n,n,9),dtype='<f4')
    out[:,:,:3]=v[:,:,:3]+1
    out[:,:,3]=v[:,:,3]
    out[:,:,4]=w*(1+v[:,:,12])
    out[:,:,5]=1+v[:,:,11]
    out[:,:,6]=v[:,:,10]
    out[:,:,7:9]=fld[:,:,1:3]
    check(np.isfinite(out).all() and np.min(out[:,:,4:6])>0,'fields')
    return out

def generate(dst,inv,movie):
    check(inv in (32,64,128) and (not movie or inv==128),'inv')
    stride=128//inv
    samples=[i for i in SAMPLES if i%stride==0]
    d=1.
    dst.mkdir()
    if movie: (dst/'fields').mkdir()
    (dst/'states').mkdir()
    frames=MOVIE if movie else samples
    seed=solve(.76,n=COEFFS)[0]
    top=None
    indiv=.20
    with (dst/'surfaces.csv').open('x',newline='',encoding='ascii') as sf, (dst/'manifest.csv').open('x',newline='',encoding='ascii') as mf:
        surfaces=csv.writer(sf,lineterminator='\n')
        manifest=csv.writer(mf,lineterminator='\n')
        surfaces.writerow(['step512','t','kind','center','north','south','equatorial','area','M_irr',
                           'theta_out_min','theta_out_max','theta_in_min','theta_in_max','audit_abs',
                           *['c%d'%j for j in range(COEFFS)]])
        manifest.writerow(['step512','t','inv','fields','state'])
        def take(t,u):
            nonlocal top,indiv
            i=round(t*512)
            check(i in frames and t==i/512,'exact time')
            fields=state=''
            if i in samples:
                n=math.ceil(inv*1.6)
                state=savearray(dst/'states'/('%04d.npy'%i),u[:n,:n])
            if movie:
                fields=savearray(dst/'fields'/('%04d.npy'%i),compact(u,inv,224))
            manifest.writerow([i,t,inv,fields,state])
            mf.flush()
            # An exceptional failed solve stays absent, never filled by interpolation.
            for label,center in [('upper',.5),('common',0.)]:
                if label=='common' and i<281: continue
                try:
                    if center:
                        a=solve(d,u,inv,n=COEFFS,order=8,center=.5,seed=indiv)[0]
                        indiv=a
                    else:
                        if top is None:
                            top=solve(d,u,inv,n=COEFFS,order=8,mean=.59,seed=seed)[0]
                        a=solve(d,u,inv,n=COEFFS,order=8,seed=top)[0]
                        top=a
                    surfaces.writerow(row(i,label,a,d,u,inv,center))
                except (ArithmeticError,IndexError,ValueError) as err:
                    print('ABSENT',i,label,err,flush=True)
            sf.flush()
            time.sleep(.025)
        evolve(d,inv,2.5,snap=2.5,hook=take,extra=[i/512 for i in frames])

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('dst',type=Path)
    p.add_argument('inv',type=int)
    p.add_argument('--movie',action='store_true')
    a=p.parse_args()
    generate(a.dst,a.inv,a.movie)
