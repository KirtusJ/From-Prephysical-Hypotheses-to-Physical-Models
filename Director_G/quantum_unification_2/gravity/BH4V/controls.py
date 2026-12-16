"""Prospective adverse tests and independent limits for the BH4V trajectory."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stability import solve,assess,fold,readstate,write,brentq,interp,np,check
import adm,evolve as ev
import csv, math

def rms(v):
    return np.sqrt(np.mean(v*v))

def early(k):
    rows=[]
    def sample(t,u):
        if not t: return
        x=np.array([0.])
        # Even / odd extension of the evolved fields to the center.
        r=interp(x,x,u,k,order=8)[0][0]
        Kxx=(r[4]/(1+r[0])+r[10]/3)
        Kyy=(r[6]/(1+r[2])+r[10]/3)
        Kzz=(r[5]/(1+r[1])+r[10]/3)
        rows.append(dict(inv=k,t=t,Kx=Kxx/t,Ky=Kyy/t,Kz=Kzz/t,
                         trace=r[10]/t**3,lapse=-r[11]/t**4,q=r[12]/t**4,
                         gx=(1-(1+r[0])/(1+r[12]))/t**2,
                         gz=(1-(1+r[1])/(1+r[12]))/t**2))
    ev.evolve(1.,k,.125,qmax=1.25,snap=.125,hook=sample,extra=[.03125,.0625])
    return rows

def schw(k):
    rows=[]
    def sample(t,u):
        if t==0:return
        a=solve(0,u,k,order=8,n=20,seed=.5)[0]
        met=assess(a,0,u,k,order=8,nodes=101)
        cut=math.ceil(k*1.5)
        z=ev.curvature(u[:cut+4,:cut+4],k,0.)[:cut,:cut]
        r=ev.mesh(k,cut/k)[0][3:-3]
        rho=np.hypot(r[:,None],r[None,:])
        mask=(rho>.42)&(rho<1.25)
        chi=np.exp(-4*ev.initial(r[:,None],r[None,:],0.)[0])*(1+u[:cut,:cut,12])
        area=rho*np.sqrt((1+u[:cut,:cut,2])/chi)
        err=(z[:,:,1]*area**6/6-1)[mask]
        rows.append(dict(inv=k,t=t,pole=met[0],speed=(met[0]-.5)/t,
                         eq=met[1],mirr=met[3],out=max(abs(met[4:6])),ing=met[7],
                         Erel=rms(err),B2=max(abs(z[:,:,2][mask]))))
    ev.evolve(0.,k,2.,qmax=2.4,snap=2.,hook=sample,extra=[.015625,.03125,.0625,.125])
    return rows

def bad_map():
    # Intentional reproduction of the prototype's extra map factor b.
    saved=ev.mesh
    def wrong(*args):
        r,b,bb=saved(*args)
        return r,b,bb*b
    def h0(k):
        n=round(1.6*k)
        r,w,_=adm.diagnose(np.zeros((n,n,13)),k,.8)
        x,z=r[:,None],r[None,:]
        return rms(w[0][(np.hypot(x,z-.4)>.18)&(np.hypot(x,z)<1.4)])
    H=[h0(k) for k in (32,64)]
    try:
        adm.mesh=ev.mesh=wrong
        F=[h0(k) for k in (32,64)]
        bad=schw(32)[-1]
    finally:
        adm.mesh=ev.mesh=saved
    return dict(H32=H[0],H64=H[1],bad32=F[0],bad64=F[1],
                badmass=bad['mirr'],badE=bad['Erel'])

def sensitivity(d,label,qmax,cfl=.25,ko=.25):
    k=32
    rows=[]
    def sample(t,u):
        if not t:return
        i=int(t*512)
        ref=readstate(d,k,i)
        n=26
        v=ref[:n,:n]-u[:n,:n]
        if label=='near':
            rows.append(dict(test=label,step512=i,rms=rms(v),maximum=np.max(abs(v)),area='',mean='',y=''))
            return
        if i==280:
            q,y,a=fold(1.,u,k,n=48)
        else:
            q=y=''
            r,=[r for r in csv.DictReader((d/'r32'/'surfaces.csv').read_text('ascii').splitlines())
                if int(r['step512'])==i and r['kind']=='common']
            seed=np.array([float(r['c%d'%j]) for j in range(64)])
            a=solve(1.,u,k,n=48,order=8,seed=seed)[0]
        rows.append(dict(test=label,step512=i,rms=rms(v),maximum=np.max(abs(v)),
                         area=assess(a,1.,u,k,order=8)[2],mean=q,y=y))
    ev.evolve(1.,k,2.5,qmax=qmax,cfl=cfl,ko=ko,snap=2.5,hook=sample,extra=[280/512])
    return rows

def controls(d,out):
    flat=ev.evolve(-1.,32,.25,qmax=1.5)
    check(np.max(abs(flat))==0.,'flat')
    exact=[]
    for n in (24,48,64):
        crit=brentq(lambda d:fold(d,None,0,n=n,lo=.35,hi=.5)[1],.74,.8,xtol=1.e-10)
        a=solve(1.,center=.5,n=n,seed=.2)[0]
        m=assess(a,1.,center=.5,nodes=125)
        top=solve(.766,n=n,seed=solve(.76,n=n)[0])[0]
        z,y,turn=fold(crit,None,0,n=n,lo=.35,hi=.5)
        exact.append(dict(n=n,crit=crit,area=m[2],mirr=m[3],error=max(abs(m[4:6])),
                          scaled1532=4*assess(top,.766)[2],scaledTurn=4*assess(turn,crit)[2]))
    write(out,'analytic',exact)
    write(out,'center',sum([early(k) for k in (32,64,128)],[]))
    write(out,'mutation',[bad_map()])
    write(out,'single',sum([schw(k) for k in (32,64)],[]))
    vals=[]
    for args in [('mid',2.375),('near',1.),('half',2.375,.125),('damping',2.375,.25,.125)]:
        vals+=sensitivity(d,*args)
    write(out,'sensitivity',vals)
    print('flat and controls passed',flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('data',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    controls(args.data,args.out)
