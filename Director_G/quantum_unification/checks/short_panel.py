"""A six-root, two-marker finite witness. Build the entire raw circuit.
Use only exact counted ordered pairs as polynomial monomials. A separate
linear certificate is checked over free variables indexed by raw entries.
No floating point or numerical optimizer is needed. -IBO safe.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json, sys

def need(ok,why):
    if not ok: raise RuntimeError(why)
def plus(x,y):return tuple(sorted(x+y))
def times(x,y):return tuple(sorted((a+c,b+d) for a,b in x for c,d in y))
def tag(z,k):return times(z,((k=='T',k=='S'),))
def idle(z):return plus(z,tag(z,'S'))
def mix(x,y):return plus(x,y),plus(x,tag(y,'T'))
one=((0,0),);zero=();t=tag(one,'T');s=tag(one,'S')
g=idle(one)
two,d=mix(one,one)
u,v=mix(g,one)
# First split, split the second output, mix the first two, idle the third.
stem=(u,v,g)
roots=tuple(w for a in stem for w in mix(a,a))
def name(z):return '+'.join(('t'*a+'s'*b) or '1' for a,b in z) or '0'
def nn(z):return len(z)
def wave(z):
    re=im=0
    for a,b in z:
        e,f=((1,0),(0,1),(-1,0),(0,-1))[(2*a+b)%4]
        re+=e;im+=f
    return re*re+im*im

def lin(*pairs):
    r=Counter()
    for coeff,src in pairs:
        for k,a in src.items():r[k]+=coeff*a
    return {k:w for k,w in r.items() if w}
def var(x):return {x:Q(1)}
def norm(r):return sum(map(abs,r.values()))
def total(w):return lin(*[(1,r) for r in w])

# A key specifies a comparison made in a common final tick on copies
# of a single root with one or two local multipliers.
def test(i,op,x,y=zero):return var((i,op,x,y))
def third(i):
    def flip(x,y,z):
        return lin((1,test(i,'mix',plus(x,y),z)),(-1,test(i,'mix',x,z)),
                   (-1,test(i,'mix',y,z)),(1,test(i,'T',z)))
    def T(x):return test(i,'T',x)
    before=lin((1,T(u)),(-1,T(two)),(-2,T(g)),(2,T(one)),(1,T(s)))
    return lin((Q(1,2),flip(one,one,s)),(-Q(1,2),flip(one,tag(s,'T'),one)),
               (Q(1,2),flip(tag(s,'T'),t,one)),(-Q(1,2),before))

def certificate():
    def I(i):return test(i,'idle',one)
    def sum_mark(m):
        # twice the difference between total for marker m and four times p_Cm
        return lin((1,test(4+m,'mix',g,one)),(2,I(4+m)),(-1,I(m)),(-1,I(2+m)))
    def A(m):
        # 2 p_Am - H_Cm(2) - p_Cm
        i=4+m
        return lin((1,third(i)),(2,I(i)),(-1,test(i,'S',one)),(-1,I(m)))
    # H_C+(1+t) = H_C-(2) at their common raw product.
    H=lin((1,A(0)),(1,A(1)),(1,test(4,'mix',one,one)))
    a=lin((4,H),(-Q(5,2),sum_mark(0)),(-Q(1,2),sum_mark(1)))
    c=lin((-1,sum_mark(0)),(-1,sum_mark(1)))
    return a,c

def symbols(key):
    i,k,x,y=key
    if k=='mix':z,w=mix(x,y);return ([x,y],[z,w])
    if k=='idle':return ([x],[idle(x)])
    need(k in ('T','S'),'tag')
    return ([x],[tag(x,k),tag(x,k)])
def compare(key):
    a,b=symbols(key)
    scale=Q(1,2) if key[1] in ('T','S') else Q(1)
    return lin((scale,total(var(times(roots[key[0]],r)) for r in b)),
               (-2*scale,total(var(times(roots[key[0]],r)) for r in a)))
def assemble(cert):return lin(*[(a,compare(k)) for k,a in cert.items()])
def target(root_index):
    return lin(*[(8*(i//2==root_index)-(5 if root_index==0 else 2)
                  + (4 if root_index==0 and i%2 else 0),var(w)) for i,w in enumerate(roots)])
def controls():
    need(tuple(map(nn,stem))==(3,3,2) and tuple(map(wave,stem))==(5,1,2),'stem')
    need(tuple(map(nn,roots))==(6,6,6,6,4,4) and
         tuple(map(wave,roots))==(20,0,4,0,8,0),'marker')
    for c,j in zip(certificate(),(0,2)):
        need(assemble(c)==target(j),('wrong identity',j))
        bad=c.copy()
        bad[next(iter(bad))]+=1
        need(assemble(bad)!=target(j),'bad coefficient accepted')

def panel():
    a,c=certificate()
    keys=sorted(set(a)|set(c))
    # Each primitive test gets its own inputs. Supply split references for
    # all outputs, once per raw polynomial, choosing the shortest multiplier.
    refs={}
    inputs=[]
    demand=Counter()
    for k in keys:
        i=k[0]
        x,y=symbols(k)
        for z in x:
            inputs.append((i,z))
            demand[i]+=len(z)
        for z in y:
            poly=times(roots[i],z)
            if poly not in refs or len(refs[poly][1])>len(z):
                refs[poly]=(i,z)
    for i,z in refs.values():demand[i]+=len(z)
    M=1<<(max(demand.values())-1).bit_length()
    L=1<<(max(len(z) for i,z in inputs+list(refs.values()))-1).bit_length()
    return keys,refs,inputs,demand,M,L

def simulator():
    keys,refs,inputs,demand,M,L=panel()
    # Track all labels including surplus, blank and discarded outputs.
    # Each tick acts on raw polynomials. Test both endpoint laws under
    # their independent evaluation maps and check all block totals.
    row=list(roots);k=5
    tick_data=[]
    def blank(n):
        j=len(row);row.extend([zero]*n);return list(range(j,j+n))
    def step(matches):
        nonlocal k
        active=set()
        for i,j in matches:
            need(i!=j and i not in active and j not in active,'overlap')
            active.update((i,j))
            x,y=row[i],row[j]
            row[i],row[j]=mix(x,y)
            for f in (nn,wave):
                need(f(row[i])+f(row[j])==2*(f(x)+f(y)),'bad mixer')
        for i,x in enumerate(row):
            if i in active:continue
            row[i]=idle(x)
            for f in (nn,wave):need(f(row[i])==2*f(x),'idle')
        k+=1
        tick_data.append((k,len(row),len(matches),max(map(len,row))))
        for f in (nn,wave):need(sum(map(f,row))==1<<k,'total')
    groups=[[i] for i in range(len(roots))]
    # Only fan-out nodes with a selected descendant are split. All
    # unused children are retained as idle wires. Every selected copy
    # still comes from log2 M equal pair splits.
    for power in reversed(range(M.bit_length()-1)):
        pairs=[]
        for i,group in enumerate(groups):
            want=(demand[i]+(1<<power)-1)>>power
            new=blank(len(group))
            pairs.extend(zip(group,new))
            need(want<=2*len(group),'truncated tree')
            groups[i]=(group+new)[:want]
        step(pairs)
    needed=inputs+list(refs.values())
    stages=[];sel=[]
    for i,z in needed:
        ls=[]
        for r,b in z:
            j=groups[i].pop()
            for _ in range(r):row[j]=tag(row[j],'T')
            for _ in range(b):row[j]=tag(row[j],'S')
            ls.append(j)
        ls+=blank(L-len(z))
        stages.append(ls);sel.append(ls[0])
    need(all(not g for g in groups),'copies')
    for n in range(L.bit_length()-1):
        bit=1<<n
        step([(q[r],q[r+bit]) for q in stages for r in range(L) if not r&bit])
    for j,(i,z) in zip(sel,needed):need(row[j]==times(roots[i],z),'probe')
    # It is enough to place one reference for each different final output.
    # Store every input and reference, since their precursors are unknowns.
    split_ref={p:sel[len(inputs)+i] for i,p in enumerate(refs)}
    jobs=[];observed=[];it=iter(sel[:len(inputs)])
    for key in keys:
        i,op,x,y=key
        j=next(it)
        if op=='mix':r=next(it);jobs.append((j,r));idx=[j,r]
        elif op=='idle':idx=[j]
        else:
            row[j]=tag(row[j],op)
            r=blank(1)[0];jobs.append((j,r));idx=[j,r]
        observed.extend(zip(idx,[times(roots[i],z) for z in symbols(key)[1]]))
    for r in split_ref.values():jobs.append((r,blank(1)[0]))
    step(jobs)
    for j,p in observed:
        need(row[j]==p and row[split_ref[p]]==p,'final comparison')
    return tick_data,len(row),k

def main():
    controls()
    a,c=certificate()
    keys,refs,inputs,demand,M,L=panel()
    timeline,width,k=simulator()
    need(all((i,one) in inputs for i in range(len(roots))),'missing calibration copy')
    bounds=[]
    for cert,j in [(a,0),(c,2)]:
        costs=dict(mix=4096,idle=2304,T=768,S=768)
        cost=sum(costs[key[1]]*abs(m) for key,m in cert.items())
        bound=(cost+510*norm(target(j)))/8+2
        bounds.append(str(bound))
    need(bounds==['55161/2','4605'],'perturbation bound')
    print('joint roots',list(map(name,roots)))
    print('comparisons',len(keys),'refs',len(refs),'fan',M,L,'demand',list(sorted(demand.items())))
    print('circuit k width pairs max_count')
    for line in timeline: print(*line)
    print('coefficient L1',norm(a),norm(c),'equation counts',len(a),len(c))
    print('exact: 8 p_A = 5 - 4d_C, 8 p_C = 2')
    print('error multipliers:',bounds)
    print('PASS raw polynomial ledger, two signed identities, two corruptions rejected')
    if '--save' in sys.argv:
        out=Path(sys.argv[sys.argv.index('--save')+1])
        packed={'stem':list(map(name,stem)),'roots':list(map(name,roots)),
                'M':M,'L':L,'width':width,'ticks':k,'timeline':timeline,
                'l1':[str(norm(a)),str(norm(c))],'error_multipliers':bounds,
                'tests':[[i,op,name(x),name(y),str(a.get((i,op,x,y),0)),str(c.get((i,op,x,y),0))]
                         for (i,op,x,y) in keys]}
        out.write_text(json.dumps(packed,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':main()
