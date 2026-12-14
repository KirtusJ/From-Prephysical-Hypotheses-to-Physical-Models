import sys, time
from z3 import *
p=int(sys.argv[1]); T=int(sys.argv[2])
a,b,c,d=Reals('a b c d'); M=[[a,c],[b,d]]   # M[to][from], rail + is index 0
def N(start,T):
    st={start:[RealVal(1)]}; out=[]
    for _ in range(T):
        new={}
        for (x,r),amps in st.items():
            ia=0 if r==1 else 1
            for ib,rb in ((0,1),(1,-1)):
                new.setdefault((x+rb,rb),[]).extend([w*M[ib][ia] for w in amps])
        st=new; out.append(sum(sum(v)**p for v in st.values()))
    return out
s=Solver(); s.set('timeout',int(sys.argv[3])*1000)
for start in ((0,1),(0,-1)):
    for e in N(start,T): s.add(e==1)
s.add(b*c!=0, Or(a!=0,d!=0))
t0=time.time(); r=s.check(); print(p,T,r,round(time.time()-t0,1)); 
if r==sat: print(s.model())
