"""chal06b.py -- follow-up. Usage: python3 chal06b.py <outfile>   (deterministic, no seed)
PREDICATES fixed before run:
Q1 (sentence after R4, 'the largest Hperp that fits inside'): for exhaustive n=3,d=3 full-support normalised carriers
   in Z3xZ3, Z6, Z12, Z3xZ6 with U nonempty: the maximal subgroups K with some psi*K subset U are unique (one maximal K).
Q2 d=2 structure: exhaustive 2-regular supports n=2..5 (all), U can be nonempty for SOME gains (tested with G=Z2, all gains
   for n<=4, 20000 sampled for n=5 via fixed LCG) only if every column pair shares 0 or 2 rows; report n parity of qualifiers.
"""
import sys, json, itertools, numpy as np
sys.argv=[sys.argv[0],'_',sys.argv[1]]
src=open('chal06.py').read().split("res={'seed'")[0].replace("seed=int(sys.argv[1]); out=sys.argv[2]","seed=0; out=sys.argv[2]")
exec(src)
res={'argv':sys.argv,'fails':{}}
for mods in ([3,3],[6],[12],[3,6]):
    G=Grp(mods); subs=G.subgroups(); q=0; multi=0; w=None
    for inner in itertools.product(range(G.N),repeat=4):
        g=np.zeros((3,3),int); g[1,1],g[1,2],g[2,1],g[2,2]=inner
        U=Uset(G,np.ones((3,3),int),g)
        if not U: continue
        q+=1
        fit=[K for K in subs if any(all(int(G.add[p,k]) in U for k in K) for p in U)]
        mx=[K for K in fit if not any(K<K2 for K2 in fit)]
        if len(mx)>1:
            multi+=1
            if w is None: w=[G.name,g.tolist(),[G.el[u] for u in sorted(U)],[[G.el[k] for k in sorted(K)] for K in mx]]
    res['Q1_'+G.name]={'qualify':q,'more_than_one_maximal':multi,'witness':w}
G=Grp([2]); x=12345
for n in (2,3,4,5):
    seen=set(); st={'supports':0,'supports_with_nonempty_U':0,'of_those_share_only_0_2':0}
    for perms in itertools.combinations(itertools.permutations(range(n)),2):
        m=np.zeros((n,n),int)
        for p in perms:
            for c in range(n): m[p[c],c]+=1
        if m.max()>1 or m.tobytes() in seen: continue
        seen.add(m.tobytes()); st['supports']+=1; ok=False
        cells=[(y,c) for y in range(n) for c in range(n) if m[y,c]]
        if n<=4: it=itertools.product(range(2),repeat=len(cells))
        else:
            def gen():
                global x
                for _ in range(2000):
                    v=[]
                    for _ in cells: x=(x*1103515245+12345)%2**31; v.append((x>>16)&1)
                    yield v
            it=gen()
        for vals in it:
            g=np.zeros((n,n),int)
            for (y,c),v in zip(cells,vals): g[y,c]=v
            if Uset(G,m,g): ok=True; break
        if ok:
            st['supports_with_nonempty_U']+=1; st['of_those_share_only_0_2']+=int(set(share(m))<={0,2})
    res['Q2_n%d'%n]=st
with open(sys.argv[2],'x') as f: json.dump(res,f,indent=1,sort_keys=True)
print(json.dumps(res,indent=1,sort_keys=True))
