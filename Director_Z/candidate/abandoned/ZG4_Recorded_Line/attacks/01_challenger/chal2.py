"""Follow-up to chal.py (run 1 kept). Usage: python3 chal2.py <seed> <resultfile>  (refuses to overwrite)
Question raised by run 1 line Y7b ('Y2b HOLDS in 52' of 60 with a record bit in |+>): is my Y2b comparison able to discriminate?
PREDICATES fixed before running:
D1 float: TICK^4, N([x=0]), TICK^4 origin weight == 118/256 and != TICK^8 value 226/256 (validates op 'N').
D2 word TICK^4, WRITE(1,[x=0]), TICK^4 with bit 1 in |+>, from (0,+1), V=pi x/4: Y2b fails (actual origin weight 226/256, read gives 118/256).
D3 over the 60 cases of the same generator: in how many does removing the |+> record's read change position weights at all
   (count of cases where the read is position-visible); expectation: Y2b holds exactly in the cases where it is not visible.
"""
import sys,io,contextlib
seed=int(sys.argv[1]); out=sys.argv[2]; fh=open(out,'x')
src=open(__file__.replace('chal2.py','chal.py')).read().split('# Y1a / Y1a2')[0].split('# ---------- float part ----------')[1]
import numpy as np
T=[('M',),('H',),('S',)]; TOL=1e-10
rng=np.random.default_rng(seed)
exec(src)
def P(*a):
    s=' '.join(str(x) for x in a); print(s); fh.write(s+'\n')
exec(open(__file__.replace('chal2.py','chal.py')).read().split('# Y2 machinery')[1].split('for special in')[0])
V=np.pi*(np.arange(X)-O)/4; f0=np.zeros((X,2),bool); f0[O]=True
w=np.zeros((X,2),complex); w[O,0]=1
p=pos(run(lift([w],0),T*4+[('N',f0)]+T*4,V)); p8=pos(run(lift([w],0),T*8,V))
P('D1 origin with N:',p[O]*256,'/256; TICK^8:',p8[O]*256,'/256')
plus=np.array([np.sqrt(.5)]*2)
a,b=y2check(lift([w],1,plus),1,[1],T*4+[('R',1,f0)]+T*4,V); pa=pos(run(lift([w],1,plus),T*4+[('W',1,f0)]+T*4,V))
P('D2 bit |+>: actual origin',pa[O]*256,'/256; Y2a holds',bool(a),'Y2b holds',bool(b))
tot=vis=hold=agree=0
for i in range(60):
    K=1; n,rec,oth,word=make_case(K,int(rng.integers(0,2))); Vr=rng.uniform(-3,3,size=X); tot+=1
    ens=lift(rand_walker('pure',3),n,np.kron(np.ones(2**(n-1)) * 0 + np.eye(2**(n-1))[0],plus))
    nons=[('N',o[2]) if o[0]=='R' else o for o in word]; wo=[o for o in word if o[0]!='R']
    v=not close(pos(run(ens,nons,Vr)),pos(run(ens,wo,Vr))); h=y2check(ens,n,rec,word,Vr)[1]
    vis+=v; hold+=h; agree+=(v!=h)
P('D3 cases',tot,'read position-visible in',vis,'Y2b holds in',hold,'(holds iff not visible) in',agree)
P('argv',sys.argv); fh.close()
