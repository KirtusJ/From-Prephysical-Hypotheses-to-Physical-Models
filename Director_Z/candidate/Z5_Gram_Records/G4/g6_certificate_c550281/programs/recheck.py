"""Independent re-implementation of G6's integer Gram certificate (PR 323, c550281,
Director_G/reviews/neon_network_roots/), written here from the proof text renou_bound_proof.md,
not by editing G6's verifier. Director Z6, 11 December 2026. Map cell: composition row (independent
sources; S4 against real rivals).

Input: integer_gram_rows.csv (88 rows x 238 columns) from G6's archive, sha256 a6fbbdd2...99a9.
Word basis: rebuilt from the proof's description as implemented by G6 (empty, singletons, ordered unequal
pairs; Alice words over {0,1,2}, Charlie over {0..5}; kept if total length <= 3 or the Charlie pair's
halves {c0//2, c1//2} equal the Alice pair's letter set) -- the basis is G6's choice; any basis gives a
valid bound, so it needs no independent justification, only the count 238.
Moment identifications used (proof property 2): cancel adjacent repeats; reverse both words together;
reverse each word separately only if every Alice letter count is even or every count is odd.
Canonical representative: lexicographically least string form among the allowed images (a different
canonicalization from G6's min over tuples; both are valid if the image sets are the same).

Predicates (before the first run):
 Q1  the recomputed bound is exactly 7701636679345/10^12.
 Q2  control, forced: with the zero Gram factor the same code gives the trivial bound sum|t| = 12 (not < 8).
 Q3  exact comparison: sqrt(30 + 12 sqrt6) > 7701636679345/10^12, decided in rationals by squaring twice.
 Q4  exact comparison, the other way, forced: 8 > 7701636679345/10^12 and 4 + 2 sqrt2 < it (the latter by squaring).
Also printed, not predicated: the bound obtained if the separate-reversal rule is dropped (fewer identifications;
should be no smaller) -- reported only.
"""
import sys, zipfile, hashlib, itertools
from fractions import Fraction
arc=sys.argv[1]
raw=zipfile.ZipFile(arc).read("integer_gram_rows.csv")
assert hashlib.sha256(raw).hexdigest()=="a6fbbdd2de7818f5c6e5573e185c7b096307626472f97307194da51f76c399a9"
B=[[int(v) for v in ln.split(b",")] for ln in raw.splitlines()]
def W(n): 
    out=[()]+[(s,) for s in range(n)]+[(s,t) for s in range(n) for t in range(n) if s!=t]; return out
basis=[(a,c) for a in W(3) for c in W(6) if len(a)+len(c)<=3 or (len(a)==2 and len(c)==2 and {c[0]//2,c[1]//2}==set(a))]
def red(w):
    st=[]
    for s in w:
        if st and st[-1]==s: st.pop()
        else: st.append(s)
    return tuple(st)
def canon(a,c,separate=True):
    imgs={(a,c),(a[::-1],c[::-1])}
    par={a.count(s)%2 for s in range(3)}
    if separate and len(par)==1: imgs|={(a[::-1],c),(a,c[::-1])}
    return min(imgs,key=lambda p:repr(p))
t=((1,1,1,1,0,0),(1,-1,0,0,1,1),(0,0,1,-1,1,-1))
D=10**12
def bound(Bm,separate=True):
    n=len(basis); cols=list(zip(*Bm)) if Bm else [()]*n
    acc={}
    for i in range(n):
        for j in range(n):
            g=sum(x*y for x,y in zip(cols[i],cols[j])) if Bm else 0
            if g:
                k=canon(red(basis[i][0][::-1]+basis[j][0]),red(basis[i][1][::-1]+basis[j][1]),separate)
                acc[k]=acc.get(k,0)+g
    for x in range(3):
        for z in range(6):
            if t[x][z]:
                k=canon((x,),(z,),separate); acc[k]=acc.get(k,0)+D*t[x][z]
    const=acc.pop(canon((),(),separate),0)
    return Fraction(const+sum(abs(v) for v in acc.values()),D)
b=bound(B); b0=bound([]); bns=bound(B,separate=False)
q=Fraction(7701636679345,10**12)
q1= b==q and len(basis)==238 and len(B)==88 and all(len(r)==238 for r in B)
q2= b0==12
c=q*q-30; q3= c>0 and c*c<864           # 12 sqrt6 > c  <=>  864 > c^2
q4= q<8 and ((q-4)>0 and 8<(q-4)**2)     # 2 sqrt2 < q-4  <=>  8 < (q-4)^2
f=open(sys.argv[2],'x')
f.write(f"basis={len(basis)} rows={len(B)}\nbound={b} = {float(b)!r}\nzero-factor bound={b0}\nbound without separate reversal (reported only)={bns} = {float(bns)!r}\n")
for n,o in (("Q1",q1),("Q2",q2),("Q3",q3),("Q4",q4)): f.write(f"{n} {'PASS' if o else 'FAIL'}\n")
f.close(); print(open(sys.argv[2]).read())
