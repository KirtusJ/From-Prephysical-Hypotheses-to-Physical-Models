"""Challenger check of Z6-04 (Construction and Results only). Exact integer/Fraction arithmetic.

READING (fixed before the first run)
- Vertex = (k, bits). k in 0..P-1 is the phase, i.e. the index of the step in the variant's list
  of phases separated by " . " in the table. bits = one bit per named qubit; order of qubits is
  irrelevant (dict by name).
- Step from (k,b): the phase-k Hadamard acts first on its qubit q: new value v in {0,1},
  gain +1 if v==0, gain (-1)^{b[q]} if v==1 (Hadamard sign, normalisation 1/sqrt2 dropped).
  Then the phase's CNOTs act in the listed order; "X->Y" = control X, target Y (Y ^= X).
  Successor phase k+1 mod P.
- Read: start at a sharp vertex (0, b0); end vertex after P steps (back at phase 0).
- Square: amplitude = signed path sum; weight = amp^2 / sum amp^2.
  Count: weight = number of paths / 2^P (all gains replaced by +1).
- Variants a,b,c,d exactly as the table; qubits a,b: S,A,R ; c,d: S,A,R,R2.
- "Columns pairwise orthogonal": U[w][v] = gain of arc v->w; check U^T U = 2 I exactly.

PREDICATES (fixed before the first run; each can fail)
 C0 control: b, start all 0, square weight of (S=0,A=0,R=0) == 1/4.
 P1 (E1'): for a,b,c,d: |V| == 32 (a,b) / 80 (c,d); strongly connected; out-degree 2 with
     distinct successors (no parallel arcs); gains in {+1,-1}; U^T U == 2I.
 P2 (E2): a, every one of 8 starts: P(S=0)=1/2 and P(S=0|R=r)=1/2 for each r with P(R=r)>0.
 P3 (E3): b, every one of 8 starts: P(S=0)=1/2.
 P4 (E9'): b, every one of 8 starts: P(S xor R == s0) == 1.
 P5 (E4): c, every one of 16 starts: P(S=0|R=r)=1/2 and P(S=0|R=r,R2=r2)=1/2 on every
     conditioning event of positive probability.
 P6 (E5,E10): d, every one of 16 starts: P(S xor R xor R2 == s0) == 1.
 P7 (E6, strict reading): count rule, every variant, every start: every one of the 2^n end
     vertices at phase 0 has weight 1/2^n.
 P8 (E6 2nd sentence): count rule: the end law of (S,A,R) is identical in a, b, c for each
     common start (s,a,r) (c: for both values of r2_0).
 P9 (E7): square: TV between end laws of (S,R) in b and c == 1/2 for each common start.
Extra (reported, not counted as claim predicates): start phase varied 0..P-1 for P4/P6 (the
 text does not fix the start phase explicitly); CNOT-vs-Hadamard order inside a phase varied.
"""
import sys, os, itertools, json
from fractions import Fraction as Fr

VARIANTS = {
 'a': (['S','A','R'], [('S',[]), ('A',[('S','R')]), ('A',[]), ('S',[])]),
 'b': (['S','A','R'], [('S',[]), ('A',[('S','R')]), ('R',[]), ('S',[])]),
 'c': (['S','A','R','R2'], [('S',[]), ('A',[('S','R'),('S','R2')]), ('R',[]), ('S',[]), ('A',[])]),
 'd': (['S','A','R','R2'], [('S',[]), ('A',[('S','R'),('S','R2')]), ('R',[]), ('R2',[]), ('S',[])]),
}

def succ(qs, phases, k, b, h_first=True):
    q, cn = phases[k]
    out = []
    for v in (0,1):
        bb = dict(zip(qs, b))
        g = -1 if (bb[q]==1 and v==1) else 1
        if h_first:
            bb[q] = v
            for c,t in cn: bb[t] ^= bb[c]
        else:
            for c,t in cn: bb[t] ^= bb[c]
            g = -1 if (bb[q]==1 and v==1) else 1
            bb[q] = v
        out.append(((k+1) % len(phases), tuple(bb[x] for x in qs), g))
    return out

def evolve(qs, phases, b0, k0=0, signed=True, h_first=True):
    amp = {(k0, b0): 1}
    for _ in range(len(phases)):
        new = {}
        for (k,b),a in amp.items():
            for k2,b2,g in succ(qs, phases, k, b, h_first):
                new[(k2,b2)] = new.get((k2,b2),0) + a*(g if signed else 1)
        amp = new
    return amp

def law(qs, phases, b0, rule, k0=0, h_first=True):
    amp = evolve(qs, phases, b0, k0, rule=='square', h_first)
    w = {v[1]:(a*a if rule=='square' else a) for v,a in amp.items()}
    tot = sum(w.values())
    return {b:Fr(x,tot) for b,x in w.items() if x != 0}

def marg(qs, L, names):
    idx = [qs.index(n) for n in names]
    m = {}
    for b,p in L.items():
        key = tuple(b[i] for i in idx); m[key] = m.get(key,0)+p
    return m

def graph_checks(qs, phases):
    P = len(phases); n = len(qs)
    V = [(k,b) for k in range(P) for b in itertools.product((0,1), repeat=n)]
    adj = {}; ok_deg = True; ok_g = True
    U = {}
    for v in V:
        s = succ(qs, phases, *v)
        if len(s)!=2 or (s[0][0],s[0][1])==(s[1][0],s[1][1]): ok_deg=False
        for k2,b2,g in s:
            if g not in (1,-1): ok_g=False
            U[((k2,b2),v)] = U.get(((k2,b2),v),0)+g
        adj[v] = [(k2,b2) for k2,b2,_ in s]
    # strong connectivity
    def reach(start, A):
        seen={start}; st=[start]
        while st:
            x=st.pop()
            for y in A[x]:
                if y not in seen: seen.add(y); st.append(y)
        return seen
    radj = {v:[] for v in V}
    for v in V:
        for w in adj[v]: radj[w].append(v)
    sc = len(reach(V[0],adj))==len(V) and len(reach(V[0],radj))==len(V)
    # U^T U = 2I : columns v,v'
    cols = {}
    for (w,v),g in U.items(): cols.setdefault(v,{})[w]=g
    orth = True
    for v in V:
        for v2 in V:
            ip = sum(g*cols[v2].get(w,0) for w,g in cols[v].items())
            if ip != (2 if v==v2 else 0): orth=False
    return len(V), sc, ok_deg, ok_g, orth

def starts(qs): return list(itertools.product((0,1), repeat=len(qs)))

def main():
    out = sys.argv[1]
    if os.path.exists(out): sys.exit('refuse to overwrite '+out)
    R = {}; fails = []
    def rec(name, ok, detail=''):
        R[name] = {'pass': bool(ok), 'detail': detail}
        if not ok: fails.append(name)
    qs, ph = VARIANTS['b']
    L = law(qs, ph, (0,0,0), 'square')
    rec('C0', L.get((0,0,0),0)==Fr(1,4), str(L.get((0,0,0),0)))
    # P1
    det=[]; ok=True
    for nm,(qs,ph) in VARIANTS.items():
        nv,sc,dg,gg,orth = graph_checks(qs,ph)
        det.append(f'{nm}:V={nv},sc={sc},deg2={dg},gains={gg},orth={orth}')
        ok &= (nv==(32 if nm in 'ab' else 80)) and sc and dg and gg and orth
    rec('P1', ok, '; '.join(det))
    # P2
    qs,ph = VARIANTS['a']; ok=True; n=0
    for b0 in starts(qs):
        L=law(qs,ph,b0,'square'); n+=1
        ok &= marg(qs,L,['S']).get((0,),0)==Fr(1,2)
        mr = marg(qs,L,['R']); msr = marg(qs,L,['S','R'])
        for r,pr in mr.items():
            ok &= msr.get((0,)+r,0)/pr == Fr(1,2)
    rec('P2', ok, f'{n} starts')
    # P3,P4
    qs,ph = VARIANTS['b']; ok3=ok4=True; n=0
    for b0 in starts(qs):
        L=law(qs,ph,b0,'square'); n+=1
        ok3 &= marg(qs,L,['S']).get((0,),0)==Fr(1,2)
        s0=b0[qs.index('S')]
        ok4 &= sum(p for b,p in L.items() if b[0]^b[2]==s0)==1
    rec('P3', ok3, f'{n} starts'); rec('P4', ok4, f'{n} starts')
    # P5
    qs,ph = VARIANTS['c']; ok=True; n=0
    for b0 in starts(qs):
        L=law(qs,ph,b0,'square'); n+=1
        for cond in (['R'],['R','R2']):
            mc=marg(qs,L,cond); msc=marg(qs,L,['S']+cond)
            for r,pr in mc.items(): ok &= msc.get((0,)+r,0)/pr==Fr(1,2)
    rec('P5', ok, f'{n} starts')
    # P6
    qs,ph = VARIANTS['d']; ok=True; n=0
    for b0 in starts(qs):
        L=law(qs,ph,b0,'square'); n+=1; s0=b0[0]
        ok &= sum(p for b,p in L.items() if b[0]^b[2]^b[3]==s0)==1
    rec('P6', ok, f'{n} starts')
    # P7
    ok=True; det=[]
    for nm,(qs,ph) in VARIANTS.items():
        for b0 in starts(qs):
            L=law(qs,ph,b0,'count')
            good = len(L)==2**len(qs) and all(p==Fr(1,2**len(qs)) for p in L.values())
            if not good: ok=False; det.append(f'{nm}{b0}:support={len(L)}')
    rec('P7', ok, ';'.join(det[:5]))
    # P8, P9
    ok8=ok9=True; tvs=set(); n=0
    for s,a,r in itertools.product((0,1),repeat=3):
        la = marg(['S','A','R'], law(*VARIANTS['a'],(s,a,r),'count'), ['S','A','R'])
        lb = marg(['S','A','R'], law(*VARIANTS['b'],(s,a,r),'count'), ['S','A','R'])
        sqb = marg(['S','A','R'], law(*VARIANTS['b'],(s,a,r),'square'), ['S','R'])
        for r2 in (0,1):
            n+=1
            qc,pc = VARIANTS['c']
            lc = marg(qc, law(qc,pc,(s,a,r,r2),'count'), ['S','A','R'])
            ok8 &= (la==lb==lc)
            sqc = marg(qc, law(qc,pc,(s,a,r,r2),'square'), ['S','R'])
            keys=set(sqb)|set(sqc)
            tv = sum(abs(sqb.get(k,0)-sqc.get(k,0)) for k in keys)/2
            tvs.add(tv); ok9 &= tv==Fr(1,2)
    rec('P8', ok8, f'{n} start pairs'); rec('P9', ok9, f'{n} start pairs; TV values {sorted(map(str,tvs))}')
    # extras: start phase, H/CNOT order
    ext = {}
    for nm,cond in (('b',lambda b,s0: b[0]^b[2]==s0), ('d',lambda b,s0: b[0]^b[2]^b[3]==s0)):
        qs,ph = VARIANTS[nm]
        for k0 in range(len(ph)):
            vals=set()
            for b0 in starts(qs):
                amp=evolve(qs,ph,b0,k0,True)
                tot=sum(a*a for a in amp.values())
                vals.add(str(Fr(sum(a*a for v,a in amp.items() if cond(v[1],b0[0])),tot)))
            ext[f'{nm}_startphase{k0}_P(xor==s0)']=sorted(vals)
    for nm,(qs,ph) in VARIANTS.items():
        same = all(law(qs,ph,b0,'square')==law(qs,ph,b0,'square',h_first=False) for b0 in starts(qs))
        ext[f'{nm}_Horder_invariant']=same
    R['extras']=ext; R['failed']=fails
    with open(out,'x') as f: json.dump(R,f,indent=1,sort_keys=True)
    print(json.dumps(R,indent=1,sort_keys=True))
main()
