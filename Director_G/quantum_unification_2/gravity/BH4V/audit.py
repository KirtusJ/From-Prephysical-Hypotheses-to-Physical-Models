"""Check BH4V trajectory and perform independent Cartesian ADM reductions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stability import readstate,write,solve,assess,interp,np,check
from series import MOVIE,SAMPLES,compact,basis
from evolve import curvature,mesh
from adm import diagnose
from controls import rms
import hashlib,csv,math

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def rows_csv(p):
    return list(csv.DictReader(p.read_text(encoding='ascii').splitlines()))

def times(k):
    return [i for i in SAMPLES if i%(128//k)==0]

def valid(v):
    return np.isfinite(v).all() and np.min(v[:,:,:3])>0 and np.min(v[:,:,4:6])>0 and np.min(v[:,:,0]*v[:,:,1]-v[:,:,3]**2)>0

def records(d,k):
    folder=d/('r%d'%k)
    fields=k==128
    expected=list(MOVIE) if fields else times(k)
    mf=rows_csv(folder/'manifest.csv')
    sf=rows_csv(folder/'surfaces.csv')
    check([int(r['step512']) for r in mf]==expected,'time keys')
    records=[]
    surfaces=[]
    for row,i in zip(mf,expected):
        check(float(row['t'])==i/512 and int(row['inv'])==k,'manifest')
        if i in times(k):
            check(row['state']==digest(folder/'states'/('%04d.npy'%i)),'state digest')
        else:check(not row['state'],'state')
        if fields:
            p=folder/'fields'/('%04d.npy'%i)
            check(row['fields']==digest(p),'field digest')
            v=np.load(p,allow_pickle=False)
            check(v.shape==(224,224,9) and v.dtype=='<f4' and valid(v),'movie')
            if i in SAMPLES:
                # Exact binary replay on a strictly interior crop.
                c=compact(readstate(d,k,i),k,192)
                check(np.array_equal(c,v[:192,:192]),'movie independent crop')
            records.append(dict(**row,amin=v[:,:,5].min(),amax=v[:,:,5].max(),
                                Emax=v[:,:,7].max(),Bmax=v[:,:,8].max()))
        r=[s for s in sf if int(s['step512'])==i]
        expect=['upper']+(['common'] if i>=281 else [])
        check([s['kind'] for s in r]==expect,'surface set')
        for s in r:
            label=s['kind']
            center=float(s['center'])
            a=np.array([float(s['c%d'%j]) for j in range(64)])
            check(float(s['t'])==i/512 and np.isfinite(a).all() and center==(.5 if label=='upper' else 0.),'coefficients')
            if i in times(k):
                u=readstate(d,k,i)
                m=assess(a,1.,u,k,center=center,order=8,nodes=151)
                check(abs(float(s['area'])-m[2])<2.e-6,'quadrature')
                surfaces.append(dict(inv=k,step512=i,kind=label,north=s['north'],south=s['south'],
                    eq=s['equatorial'],area=s['area'],mirr=s['M_irr'],out=max(abs(m[4:6])),inglo=m[6],
                    inghi=m[7],err6=s['audit_abs'],finequad=m[2]))
    check(len(sf)==len(expected)+sum(i>=281 for i in expected),'no invented surface')
    return records,surfaces

def statistics(d,k,i):
    u=readstate(d,k,i)
    r,diag,_=diagnose(u,k,1.)
    x,z=r[:,None],r[None,:]
    rp=np.hypot(x,z-.5)
    radius=np.hypot(x,z)
    h,m,g,l,R,T,tr,ee,bb=diag
    c=curvature(u,k,1.)[:len(r),:len(r)]
    # Dimensionless coordinates in total ADM mass units.
    data=[]
    for zone,mask in [('fixed',(rp>.30)&(radius<1.5)),('wide',rp>.18),
                      ('out',rp>.40),('inner',rp<=.18)]:
        def group(a,fun=rms):return fun(a[mask])
        def mx(a): return np.max(abs(a[mask]))
        data.append(dict(inv=k,step512=i,zone=zone,count=int(mask.sum()),
                  H=group(h),M=group(m),Gamma=group(g),gauge=group(l),
                  Hmax=mx(h),Mmax=mx(m),GammaMax=mx(g),gaugeMax=mx(l),
                  lapseMin=(1+u[:len(r),:len(r),11][mask]).min(),
                  E=group(ee),B=group(bb),Emax=mx(ee),Bmax=mx(bb),
                  dE=group(ee-c[:,:,1]),dB=group(bb-c[:,:,2]),dH=group(h-c[:,:,0]),
                  maxdE=mx(ee-c[:,:,1]),maxdB=mx(bb-c[:,:,2]),asym=mx(c[:,:,3])))
    return data

def matched(d,i):
    # Common coordinate probes across all three grids. Sixth-order Lagrange
    # interpolation of the evolved fields and polynomial curvature estimates.
    q=np.arange(0.0125,1.4376,.025)
    x,z=[a.reshape(-1) for a in np.meshgrid(np.sinh(q),np.sinh(q))]
    zones=np.hypot(x,z-.5)
    rt=np.hypot(x,z)
    states=[]
    for k in (32,64,128):
        u=readstate(d,k,i)
        v=interp(x,z,u,k,order=6)[0]
        ev=curvature(u,k,1.)
        tar=np.zeros_like(u)
        tar[:,:,0]=ev[:,:,1]
        tar[:,:,1]=ev[:,:,2]
        e=interp(x,z,tar,k,order=6)[0][:,:2]
        states.append(np.column_stack((v,e)))
    arrays=[]
    for name,mask in [('fixed',(zones>.3)&(rt<1.5)),('wide',zones>.18),('out',zones>.4),
                      ('inner',zones<=.18)]:
        for j,k in enumerate((32,64)):
            diff=(states[j]-states[j+1])[mask]
            arrays.append(dict(step512=i,zone=name,coarse=k,count=int(mask.sum()),
                         metric=rms(diff[:,:4]),A=rms(diff[:,4:8]),K=rms(diff[:,10]),lapse=rms(diff[:,11]),
                         Q=rms(diff[:,12]),E=rms(diff[:,13]),B=rms(diff[:,14]),
                         Emax=np.max(abs(diff[:,13])),Bmax=np.max(abs(diff[:,14]))))
    return arrays

def trapped(d,k):
    rows=[]
    folder=d/('r%d'%k)
    for i in (384,512,1280):
        s,=[r for r in rows_csv(folder/'surfaces.csv') if int(r['step512'])==i and r['kind']=='common']
        a=np.array([float(s['c%d'%j]) for j in range(64)])
        u=readstate(d,k,i)
        for scale in (.995,1.005):
            b,y,_=solve(1.,u,k,order=8,n=64,mean=np.exp(a[0])*scale,seed=a)
            m=assess(b,1.,u,k,order=8,nodes=151)
            mat=basis(64,0.,np.linspace(0,np.pi/2,512))[0]
            D=mat@(b-a)
            rows.append(dict(inv=k,step512=i,factor=scale,area=m[2],outlo=m[4],outhi=m[5],
                             inglo=m[6],inghi=m[7],deltaMin=min(D),deltaMax=max(D)))
    return rows

def run(d,out):
    stats,meta,measures,tests,probes=[],[],[],[],[]
    for k in (32,64,128):
        r,s=records(d,k)
        meta+=r
        measures+=s
        tests+=trapped(d,k)
        for i in (0,128,256,280,384,512,768,1024,1184,1280):
            stats+=statistics(d,k,i)
        print('records',k,flush=True)
    for i in (0,128,256,280,384,512,768,1024,1184,1280):
        probes+=matched(d,i)
    for name,table in [('checks',stats),('movie',meta),('measures',measures),('barriers',tests),('probes',probes)]:
        write(out,name,table)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('data',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    run(args.data,args.out)
