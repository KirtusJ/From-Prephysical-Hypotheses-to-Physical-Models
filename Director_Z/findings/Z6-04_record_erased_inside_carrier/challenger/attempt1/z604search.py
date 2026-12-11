"""Step 3: does the COUNT rule ever separate a variant from its 'copied' version?

FAMILY (fixed before first run). Base: n qubits, P phases, each phase = one Hadamard target
(Hadamard first) then at most one CNOT (ordered pair c->t, c != t). Start phase 0, sharp start,
read = end bits after one period. Copied version: add qubit C (index n, start value c0 in {0,1});
  class i : insert CNOT x->C at the end of phase j (x original, j any phase); C never controls,
            never gets a Hadamard.
  class ii: as i, plus one extra phase 'H_C, no CNOT' inserted at position m (0..P), so the copy
            is also acted on (style of variant d).
  class iii (boundary, not a copy): as i, plus C controls one CNOT C->y (y original) appended to a
            phase j2 (any). This feeds the record back; reported separately.
HYPOTHESIS tested per instance (base and copied): strongly connected on all (phase, bits)
 vertices; out-degree 2 without parallel arcs; columns pairwise orthogonal (U^T U = 2I via shared
 successors); gains +-1 by construction.
PREDICATES
 Q1: for every qualifying pair in classes i and ii, from every start (b0, c0), the COUNT end law of
     the original qubits is identical in base and copied version. (Expected true; a single
     exception breaks the 'count cannot separate' reading.)
 Q2 (reported count, not a pass/fail): number of qualifying pairs where the SQUARE end law of the
     original qubits differs (for some start).
 Q3 (class iii, reported): number of pairs where the count law differs.
Exact integers only.
"""
import sys, os, itertools, json

def step(vec, n, q, cn, signed):
    new = [0]*(1<<n)
    for b,a in enumerate(vec):
        if a == 0: continue
        bit = (b>>q)&1
        for v in (0,1):
            g = -1 if (signed and bit and v) else 1
            bb = (b & ~(1<<q)) | (v<<q)
            for c,t in cn:
                if (bb>>c)&1: bb ^= (1<<t)
            new[bb] += a*g
    return new

def endlaw(n, phases, b0, signed):
    vec=[0]*(1<<n); vec[b0]=1
    for q,cn in phases: vec = step(vec,n,q,cn,signed)
    w = [a*a for a in vec] if signed else vec
    return w

def qualifies(n, phases):
    P=len(phases); N=P<<n
    adj=[None]*N; inc={}
    for k,(q,cn) in enumerate(phases):
        for b in range(1<<n):
            s=[]
            for v in (0,1):
                bb=(b&~(1<<q))|(v<<q)
                for c,t in cn:
                    if (bb>>c)&1: bb^=(1<<t)
                s.append((((k+1)%P)<<n)|bb)
            g=[1, -1 if (b>>q)&1 else 1]
            if s[0]==s[1]: return False
            u=(k<<n)|b; adj[u]=s
            for w,gg in zip(s,g): inc.setdefault(w,[]).append((u,gg))
    # orthogonality: inner product of columns u,u' = sum over shared successors
    ip={}
    for w,lst in inc.items():
        for (u,g),(u2,g2) in itertools.product(lst,lst):
            ip[(u,u2)]=ip.get((u,u2),0)+g*g2
    for (u,u2),x in ip.items():
        if x != (2 if u==u2 else 0): return False
    def reach(A):
        seen={0}; st=[0]
        while st:
            x=st.pop()
            for y in A[x]:
                if y not in seen: seen.add(y); st.append(y)
        return len(seen)==N
    radj=[[] for _ in range(N)]
    for u in range(N):
        for w in adj[u]: radj[w].append(u)
    return reach(adj) and reach(radj)

def marg_orig(w, n):
    m=[0]*(1<<n)
    for b,x in enumerate(w): m[b & ((1<<n)-1)] += x
    t=sum(m); return [(x,t) for x in m]

def same(m1,m2):
    return all(a*t2==b*t1 for (a,t1),(b,t2) in zip(m1,m2))

def run(n, P, classes):
    pairs=[(c,t) for c in range(n) for t in range(n) if c!=t]
    opts=[(q,cn) for q in range(n) for cn in [[]]+[[p] for p in pairs]]
    st={k:{'bases':0,'bases_qual':0,'pairs':0,'pairs_qual':0,'count_differs':0,'square_differs':0,'examples':[]} for k in classes}
    for base in itertools.product(opts, repeat=P):
        base=list(base)
        bq = qualifies(n, base)
        for k in classes: st[k]['bases']+=1; st[k]['bases_qual']+=bq
        if not bq: continue
        bl={(b0,s):marg_orig(endlaw(n,base,b0,s),n) for b0 in range(1<<n) for s in (0,1)}
        C=n
        for x,j in itertools.product(range(n),range(P)):
            cp=[(q,list(cn)) for q,cn in base]; cp[j]=(cp[j][0], cp[j][1]+[(x,C)])
            variants=[]
            if 'i' in classes: variants.append(('i',cp))
            if 'ii' in classes:
                for m in range(P+1): variants.append(('ii', cp[:m]+[(C,[])]+cp[m:]))
            if 'iii' in classes:
                for y,j2 in itertools.product(range(n),range(P)):
                    c3=[(q,list(cn)) for q,cn in cp]; c3[j2]=(c3[j2][0], c3[j2][1]+[(C,y)])
                    variants.append(('iii',c3))
            for cls,var in variants:
                S=st[cls]; S['pairs']+=1
                if not qualifies(n+1,var): continue
                S['pairs_qual']+=1
                cd=sd=False
                for b0 in range(1<<n):
                    for c0 in (0,1):
                        B=b0|(c0<<C)
                        if not same(bl[(b0,0)], marg_orig(endlaw(n+1,var,B,0),n)): cd=True
                        if not same(bl[(b0,1)], marg_orig(endlaw(n+1,var,B,1),n)): sd=True
                S['count_differs']+=cd; S['square_differs']+=sd
                if cd and len(S['examples'])<3: S['examples'].append({'base':base,'copied':var})
    return st

if __name__=='__main__':
    n=int(sys.argv[1]); P=int(sys.argv[2]); classes=sys.argv[3].split(','); out=sys.argv[4]
    if os.path.exists(out): sys.exit('refuse to overwrite '+out)
    st=run(n,P,classes)
    with open(out,'x') as f: json.dump({'n':n,'P':P,'stats':st},f,indent=1)
    print(json.dumps({'n':n,'P':P,'stats':st},indent=1))
