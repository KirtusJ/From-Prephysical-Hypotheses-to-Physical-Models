"""Exact coefficients of junction-return probabilities, z=exp(i phi)."""
from collections import defaultdict
def coefficient_table():
    state={(0,0,0,0):1}
    d=[(1,0),(0,1),(-1,-1)]
    for n in range(1,7):
        new=defaultdict(int)
        for (x,y,a,p),w in state.items():
            for b in range(6):
                turn=(b-a)%3
                if turn==0:continue
                if a//3==b//3: k,sign=(1,1) if b<3 else (-1,-1)
                else: k,sign=0,(1 if ((b<3)==(turn==2)) else -1)
                dx,dy=d[b%3]
                new[x+dx,y+dy,b,p+k]+=sign*w
        state=new
        if n in (3,6):
            c=defaultdict(int)
            for (x,y,b,p),w in state.items():
                if x==y==0:
                    for k in range(-n,n+1):
                        c[p-k]+=w*state.get((0,0,b,k),0)
            yield n,4**n,{k:v for k,v in sorted(c.items()) if v}
if __name__=='__main__':
    for item in coefficient_table(): print(item)
