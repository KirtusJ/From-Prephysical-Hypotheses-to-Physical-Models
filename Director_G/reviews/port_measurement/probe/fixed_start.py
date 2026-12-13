"""Three different schedules on the exact same fixed-start clock."""
from audit import H4,H2,X,Q4,expm,adj,need,pos,np,pi,Path,json,norm
c=np.cos(pi*np.sqrt(2))
tri=np.array([1,-2*c,1])/(2-2*c)
cube=np.convolve(np.convolve(tri,tri),tri)
gaps=[np.sqrt(2),2-np.sqrt(2),2+np.sqrt(2)]
def calibrated(d):
    w=np.ones(1)
    for f in gaps:
        v=np.cos((pi+d)*f)
        need(v<0,'weight')
        w=np.convolve(w,np.array([1,-2*v,1])/(2-2*v))
    return w
def test(H,Q,r,D,w,d):
    U=[expm(-1j*(pi*n+d*(n-1))*H) for n in range(1,len(w)+1)]
    M=sum(p*adj(u)@D@u for p,u in zip(w,U))
    return dict(corr=float(np.trace(r@M).real),op=norm(M))
out=[]
for d in [.0005,.001,.002,.005,.01]:
    new=calibrated(d)
    r,D=pos(H4,Q4,d,112)
    a,A=pos(H2,X,d,112)
    record=dict(d=d,weights=new.tolist())
    bad=D+.1*np.eye(4)
    physical=.9*D+.1*np.eye(4)
    record['min_negative_effect']=(1-float(np.linalg.eigvalsh(bad)[-1]))/2
    record['min_repaired_negative_effect']=(1-float(np.linalg.eigvalsh(physical)[-1]))/2
    need(record['min_negative_effect']<-.049 and norm(physical)<=1+1.e-12,'effect range')
    B=sum(p*adj(u)@physical@u for p,u in zip(tri,[expm(-1j*pi*n*H4) for n in (1,2,3)]))
    need(norm(B-.1*np.eye(4))<1.e-11,'bias')
    record['unconditional_bias_correlation']=float(np.trace(r@B).real)
    need(abs(record['unconditional_bias_correlation'])<1.e-11,'fair signs')
    for name,w in [('old',tri),('cubic',cube),('calibrated',new)]:
        f=test(H4,Q4,r,D,w,d)
        s=test(H2,X,a,A,w,d)
        record[name]=dict(four=f,spin=s)
        if name=='calibrated':
            need(f['op']<1.e-11,'retuned')
            # All four cross-block matrix units, independent of read.
            T=np.linalg.eigh(H4)[1]
            for i in [0,2]:
                for j in [1,3]:
                    V=np.outer(T[:,i],T[:,j])
                    need(test(H4,Q4,r,V,w,d)['op']<1.e-11,'basis')
        if name=='cubic':
            bound=2*((2+np.sqrt(2))*d/(1-c))**3
            need(f['op']<bound,'detuning')
            record['bound']=float(bound)
        need(s['corr']>.99,'spin survives')
    out.append(record)
    print(d,record['old']['four']['corr'],record['cubic']['four'],record['calibrated'])
Path('fixed_start.json').write_text(json.dumps(out,indent=2)+'\n')
