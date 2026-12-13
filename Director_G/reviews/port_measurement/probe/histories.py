"""Separate pair contexts on one physical clock, plus the all-read context."""
from audit import H4,H2,X,Q4,norm,expm,adj,need,pos,np,pi,Path,json
import itertools
from scipy.optimize import linprog
from flint import arb,ctx
def trials(H,Q,d,N):
    ops=pos(H,Q,d,N,True)
    def step(r,s):return (ops[s]@r@adj(ops[s])).sum(axis=0)
    def record(onsets):
        states=[np.eye(len(H))[:,:1]@np.eye(len(H))[:1,:]]
        end=0.
        for start in onsets:
            U=expm(-1j*H*(start-end))
            states=[step(U@r@adj(U),s) for r in states for s in (0,1)]
            end=start+d
        p=np.array([np.trace(r).real for r in states]).reshape([2]*len(onsets))
        need(abs(p.sum()-1)<2e-12 and p.min()>-1.e-13,'record')
        return p
    return record

def passive_lp(pairs):
    # Binary triples, arbitrary marginals. All 16 events of each pair give TV.
    ineq=[];rhs=[]
    for (i,j),target in zip([(0,1),(1,2),(0,2)],pairs):
        for mask in itertools.product([0,1],repeat=4):
            a=np.array(mask).reshape(2,2)
            ineq.append([a[w[i],w[j]] for w in itertools.product([0,1],repeat=3)]+[-1])
            rhs.append(float((a*target).sum()))
    opt=linprog([0]*8+[1],A_ub=ineq,b_ub=rhs,A_eq=[[1]*8+[0]],b_eq=[1],
                bounds=(0,None),method='highs',options={'primal_feasibility_tolerance':1.e-10})
    need(opt.success,'LP')
    return float(opt.fun)
def row(H,Q,d,N):
    run=trials(H,Q,d,N)
    t=pi+d
    pairs=[run([0,t]),run([t,2*t]),run([0,2*t])]
    agree=np.array([np.trace(p) for p in pairs])
    all3=run([0,t,2*t])
    tvs=[float(np.sum(abs(p-all3.sum(axis=k)))/2) for p,k in zip(pairs,[2,0,1])]
    fair=max(float(abs(p-p[::-1,::-1]).max()) for p in pairs)
    need(fair<1.e-11,'sign symmetry')
    deficit=float(1.-agree.sum())
    lp=passive_lp(pairs)
    if deficit>0:
        r=deficit/3
        need(abs(lp-r)<1.e-10,'optimality')
        joint=np.zeros_like(all3)
        for i,w in enumerate([(0,0,1),(1,0,0),(0,1,0)]):
            joint[w]=joint[tuple(1-a for a in w)]=(agree[i]+r)/2
        need(abs(joint.sum()-1)<1.e-11 and
             max(abs(np.sum(abs(p-joint.sum(axis=k)))/2-r) for p,k in zip(pairs,[2,0,1]))<1.e-11,'witness')
    need(sum(tvs)>=deficit-1.e-11,'insertion')
    # Explicit invasive comparison for the three separate pair experiments.
    # First sign fair, after a first read draw agree at the calibrated lag.
    need(max(norm(p-.5*np.array([[a,1-a],[1-a,a]])) for a,p in zip(agree,pairs))<1.e-11,'binary control')
    baseline=2*float(np.trace(run([0,d])))-1
    return dict(d=d,A=baseline,agreement=agree.tolist(),LG=-2*deficit,
        tv_radius=lp,three_vs_pairs=tvs,wrong_clock_end=float(np.trace(run([0,2*pi+d]))),
        three=all3.tolist(),symmetry_error=fair)
ctx.prec=160
c=(arb.pi()*arb(2).sqrt()).cos()
need(c>arb('-.267') and c<arb('-.266'),'angle')
out=dict(c=str(c),systems={},family=[])
for k,H,Q in [('four',H4,Q4),('spin',H2,X)]:
    results=[]
    for d in [0.,.001,.01,.1]:
        a=row(H,Q,d,112)
        b=row(H,Q,d,156)
        b['grid_change']=max(abs(np.array(a['agreement'])-b['agreement']))
        need(b['grid_change']<2.e-11,'grid convergence')
        if k=='four' and d<=.01:need(b['LG']<-.28 and b['A']>.999,'margin')
        if k=='spin' and d<=.01:need(b['LG']>3.9,'spin')
        results.append(b)
        print(k,d,b['A'],b['agreement'],b['LG'],b['tv_radius'],b['three_vs_pairs'])
    out['systems'][k]=results
for D in [.5,1.,1.5]:
    H=H4.copy()
    H[1:3,1:3]=[[4-D,np.sqrt(D*(2-D))],[np.sqrt(D*(2-D)),D]]
    w=np.sqrt(4-2*D);m=int(np.ceil(2/(3*min(w,2-w))))
    run=trials(H,Q4,.001,144)
    vals=np.array([np.trace(run([0,.001+pi*n*m])) for n in [1,2,3]])
    a=np.cos(pi*w*m)
    weighted=float(vals@np.array([1,-2*a,1])/(2-2*a))
    need(abs(weighted-.5)<1.e-11,'general filter')
    out['family'].append(dict(D=D,m=m,agreements=vals.tolist(),weighted=weighted))
print(out['family'])
Path('histories.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
