#!/usr/bin/env python3
"""Usage: check_return.py OUTPUT.json (no randomness; refuses to overwrite)
Q1 (fixed before running): n=2, finite track closed to a ring of L=8,9,12 sites (G9's finite digraph). Launch p=0, y=0, q=0.
   K=+1 exactly between first passage of site 4 and second passage of site 1; after the second passage of site 4 weight of K=-1 is recorded
   for maximally mixed parts (EXPECT 1/2).
Q2 for c=pi/4 and n=2..12: some class |Q|=q has q != +-n mod 8 (so certainty is excluded for conserving maps although Prop 3's hypothesis fails for n>=5).
"""
import sys,os,json,math,numpy as np
out=sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
r=1/math.sqrt(2);U=r*np.array([[1.,-1],[1,1]]);S=r*np.array([[1.,1],[1,-1]]);J=np.array([[0,-1.],[1,0]]);I=np.eye(2)
JJ=np.kron(J,J);P=(np.eye(4)+JJ)/2
res={}
for L in (8,9,12):
    a=[np.eye(4)/2,np.zeros((4,4))];y=0;w=[]
    for t in range(L+5):
        a=[np.kron(U.T if (y==1 and p) else U, S if (y==4 and not p) else (U.T if (y==2 and p) else U))@a[p] for p in (0,1)]
        if y in (0,3): a=[r*(a[0]+a[1]),r*(a[0]-a[1])]
        y=(y+1)%L; w.append(round(sum(np.sum((P@x)**2) for x in a),12))
    res[f'L={L}']=dict(first_window_zero=max(w[4:L+1])==0,after_second_pass=w[-1])
res['Q2']={n:any((q-n)%8 and (q+n)%8 for q in range(n%2,n+1,2)) for n in range(2,13)}
print(res); json.dump(res,open(out,'x'),indent=1,default=str)
