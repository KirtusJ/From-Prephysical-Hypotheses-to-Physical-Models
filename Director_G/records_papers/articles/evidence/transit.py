"""The complete pair at each twelfth step. Site lists are XOR differences from G."""
from pathlib import Path
import sys, csv, io
import numpy as np
def need(t,msg):
    if not t:raise ArithmeticError(msg)
d=Path(__file__).resolve().parent
x=np.arange(-1200,1200)
G=np.stack([((m>>(x%6))&1).astype('uint8') for m in (38,11)])
def seed(marks):
    a=G.copy()
    for i,u,v in marks:
        for j in range(8):a[:,1200+i+j]^=np.array([(u>>j)&1,(v>>j)&1],dtype='uint8')
    return a
def advance(z,n):
    l,r=z
    for _ in range(n):
        hood=np.roll(r,1)*4+2*r+np.roll(r,-1)
        l,r=r,l^np.take(np.array([0,1,1,0,1,1,0,0],dtype='uint8'),hood)
    return np.stack([l,r])
def full():
    o=io.StringIO()
    tab=csv.writer(o,lineterminator='\n')
    tab.writerow(['w','h','tick','row 0 deviations','row 1 deviations'])
    last=[]
    for w in [0,1]:
        for h in [0,1]:
            m=[(13,1,1),(118,1,1),(21,0,15),(182,15,0),(-324+6*h,3,6),(-108+6*h,3,6)]
            if w:m.append((-32,1,1))
            middle=[(2,15,0),(3,0,15)][w]
            m.append([middle,[(-1,78,23),(1,3,61)][w]][h])
            a=seed(m)
            for t in range(0,601,12):
                if t:a=advance(a,12)
                u,v=[x[mask==1] for mask in a^G]
                tab.writerow([w,h,t,*(' '.join(map(str,j)) for j in [u,v])])
                if t in [120,300,480,600] and w==h==1:
                    print(t,min(u.min(),v.min()),max(u.max(),v.max()),len(u),len(v))
            l=[(-284,1,1),(-182,1,1)]+[(-326,1,1)]*w+[(-293,1,1)]*h
            c=[middle,(20,15,0),(177,0,15)]
            r=[(246-6*w,3,6),(462-6*w,3,6)]
            need(np.array_equal(a,seed(l+c+r)),'complete deviation lists at 600')
            for g,s in [(l,-6),(c,0),(r,12)]:
                need(np.array_equal(advance(seed(g),12),np.roll(seed(g),s,axis=1)),('solo',s))
    return o.getvalue()
if __name__=='__main__':
    v=full()
    if '--write' in sys.argv:(d/'transit.csv').write_bytes(v.encode())
    need(v==(d/'transit.csv').read_text(encoding='utf8'),'transit')
    print('PASS 204 row pairs, 4 decompositions, 12 isolated translations')
