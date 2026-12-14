"""One experiment, 10 ticks and 40 output labels. Build positive polynomials.
Two exact rational LP certificates for this finite comparison contract.
Default replay needs the standard library only. --solve uses SciPy HiGHS
as a search aid and reconstructs and verifies primal and dual rational data.
"""
from fractions import Fraction as F
import itertools, sys, argparse, json
from collections import defaultdict
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
here=Path(__file__).resolve().parent
spec=spec_from_file_location('multisets',here/'short_panel.py')
raw=module_from_spec(spec)
spec.loader.exec_module(raw)
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def vec(ps):
    d=defaultdict(int)
    for i,c in ps:d[i]+=c
    return {k:v for k,v in d.items() if v}
def add(*args):
    return vec((i,c*w) for c,r in args for i,w in r.items())
def dot(r,x):return sum((v*x[i] for i,v in r.items()),F(0))

class Panel:
    def __init__(self,mark_ok=True):
        self.rows=[dict(S=raw.one)]
        self.blocks=[]
        self.equal=[]
        self.recipe=[]
        self.ids={}
        self.cuts=[]
        self.identify()
        self.tick(['S'])                     # 1
        self.tick(['S.'])                    # 2
        self.tick([], [('S','S.')])         # 3
        need(tuple(self.rows[-1].values())==raw.stem,'three-root order')
        sources=['S','S.','S..']
        self.tick(sources)                  # 4
        self.tick([],self.recipe[3]['split']) # 5
        self.rename()
        need(tuple(self.rows[-1].values())==raw.roots,'markers')
        for level in range(3):              # 6,7,8
            self.tick([k for k in self.rows[-1] if k.startswith('G') or
                       k in ('A+','A-','B+','B-')])
        copies={s:[r for r in self.rows[-1] if r[:2]=='G'+s] for s in '+-'}
        split=['A+','A-','B+','B-']
        mark=[]
        pairs=[]
        for s in '+-':
            a,b,c,d,e,f,g,h=copies[s]
            pairs.append((a,b))
            mark.append(a)
            split.extend([d,e])
        gp=copies['+']
        pairs.append((gp[5],gp[6]))         # 2G+ and 2G-
        if not mark_ok:mark=mark[1:]
        self.tick(split,pairs,mark)          # 9
        pairs=[]
        mark=[]
        for j,s in enumerate('+-'):
            a,b,c,d,e,f,g,h=copies[s]
            pairs.extend([(c,d),(b,dict(self.recipe[8]['split'])[d]),(e,gp[5+j])])
            mark.append(e)
        self.tick([],pairs,mark)            # 10
        need(list(map(len,self.rows))==[1,2,3,3,6,6,12,20,32,40,40],'widths')
        self.norms=[{self.ids[k,x]:1 for x in r} for k,r in enumerate(self.rows)]
        self.cons=self.blocks+self.equal
        self.count=[F(raw.nn(v),1<<k) for k,r in enumerate(self.rows) for v in r.values()]
        self.wave=[F(raw.wave(v),1<<k) for k,r in enumerate(self.rows) for v in r.values()]
        for a in [self.count,self.wave]:
            need(all(dot(r,a)==1 for r in self.norms),'normalization')
            need(all(dot(r,a)==0 for r in self.cons),'reference violation')
        self.targets={'A':{self.ids[3,'S']:1,**{self.ids[5,b+'-']:F(1,2) for b in 'ABG'}},
                      'G':{self.ids[3,'S..']:1}}
        for k,t in self.targets.items():
            need(dot(t,self.count)==dot(t,self.wave)==(F(5,8) if k=='A' else F(1,4)),'endpoints')
        self.circuit={'roots':[raw.name(z) for z in self.rows[5].values()],
            'size':list(map(len,self.rows)), 'steps':self.recipe,
            'block_constraints':len(self.blocks),'equality_constraints':len(self.equal)}
    def identify(self):
        k=len(self.rows)-1
        self.cuts.append(list(self.rows[k]))
        for s in self.rows[k]:
            self.ids[k,s]=len(self.ids)
        self.compare(k,self.rows[k])
    def compare(self,k,r):
        table=defaultdict(list)
        for a,w in r.items():table[w].append(self.ids[k,a])
        for group in table.values():
            for a,b in itertools.combinations(group,2):
                rel={a:1,b:-1}
                if rel not in self.equal:self.equal.append(rel)
    def rename(self):
        names=['A+','A-','B+','B-','G+','G-']
        k=len(self.rows)-1
        order=[i for a,b in self.recipe[3]['split'] for i in [a,b]]
        need(len(set(order))==6,'marker names')
        self.rows[k]={n:self.rows[k][i] for i,n in zip(order,names)}
        for i,n in zip(order,names):self.ids[k,n]=self.ids.pop((k,i))
        self.cuts[k]=names
        self.recipe[-1]['rename']=list(map(list,zip(order,names)))
    def tick(self,split,pairs=(),mark=()):
        k=len(self.rows)-1
        old=self.rows[k].copy()
        for x in mark:old[x]=raw.tag(old[x],'S')
        if mark:self.compare(k,old)
        used=split+[a for p in pairs for a in p]
        need(len(used)==len(set(used)) and set(used)<=set(old),'matching')
        new={}
        # Each blank is a new wire. A dot appended to a name may already
        # be in use. Allocate the next fresh suffix, preserving the stem.
        groups=[]
        taken=set(old)
        for a in split:
            b=a+'.'
            while b in taken:b+='.'
            taken.add(b)
            new[a],new[b]=raw.mix(old[a],raw.zero)
            groups.append(([a],[a,b]))
        for a,b in pairs:
            new[a],new[b]=raw.mix(old[a],old[b])
            groups.append(([a,b],[a,b]))
        for a in old:
            if a in used:continue
            new[a]=raw.idle(old[a])
            groups.append(([a],[a]))
        self.recipe.append({'mark_s':list(mark),'split':[g[1] for g in groups if len(g[0])==1 and len(g[1])==2],
                            'mix':list(map(list,pairs))})
        self.rows.append(new)
        self.identify()
        for a,b in groups:
            self.blocks.append({**{self.ids[k,i]:-1 for i in a},**{self.ids[k+1,i]:1 for i in b}})
    def find_bad(self):
        # One missed s mark on a + input at tick nine, with an exactly dark marker.
        import numpy as np
        from scipy.optimize import linprog
        n=len(self.ids)
        def row(d):return [float(d.get(i,0)) for i in range(n)]
        A=self.cons+self.norms+[{self.ids[5,b+'-']:1 for b in 'ABG'}]
        b=[0]*len(self.cons)+[1]*len(self.norms)+[0]
        adv=[]
        for k in (1,-1):
            sol=linprog(k*np.array(row(self.targets['A'])),A_eq=list(map(row,A)),b_eq=b,method='highs-ds')
            need(sol.success,sol.message)
            adv.append([str(F(float(v)).limit_denominator(10**6)) for v in sol.x])
        return adv
    def check_bad(self,adv):
        need(len(adv)==2,'controls')
        vals=[]
        for y in adv:
            x=list(map(F,y))
            need(len(x)==len(self.ids) and min(x)>=0,'probability signs')
            need(all(dot(a,x)==0 for a in self.cons),'untested equality')
            need(all(dot(a,x)==1 for a in self.norms),'normalization')
            need(sum(x[self.ids[5,b+'-']] for b in 'ABG')==0,'marker')
            vals.append(dot(self.targets['A'],x))
        need(vals[0]<vals[1] and any(v!=F(5,8) for v in vals),'missing adverse break')
        return list(map(str,vals))
    def solve(self,label):
        import numpy as np
        from scipy.optimize import linprog
        n=len(self.ids)
        def row(d):return [float(d.get(i,0)) for i in range(n)]
        A=np.array([row(r) for r in self.cons])
        E=np.array([row(r) for r in self.norms])
        result=linprog(-np.array(row(self.targets[label])),A_ub=np.vstack([A,-A]),
                    b_ub=np.ones(len(A)*2),A_eq=E,b_eq=np.zeros(len(E)),
                    bounds=(None,None),method='highs-ds')
        if result.status==3:return None
        need(result.success,result.message)
        dual,offset=result.ineqlin.marginals,result.eqlin.marginals
        def compress(xs):return {str(i):str(F(float(v)).limit_denominator(10**6))
                                 for i,v in enumerate(xs) if abs(v)>1e-8}
        return dict(d=compress(dual[len(A):]-dual[:len(A)]),e=compress(-offset),x=compress(result.x))
    def check(self,label,sol):
        need(set(sol)=={'x','d','e'},'schema')
        def read(key,m):
            v=[F(0) for i in range(m)]
            for i,q in sol[key].items():
                need(0<=int(i)<m and str(int(i))==i,'index')
                v[int(i)]=F(q)
            return v
        x=read('x',len(self.ids))
        d=read('d',len(self.cons))
        e=read('e',len(self.norms))
        need(add(*zip(d+e,self.cons+self.norms))==self.targets[label],'dual identity')
        bound=sum(map(abs,d))
        need(all(abs(dot(r,x))<=1 for r in self.cons),'primal comparisons')
        need(all(dot(r,x)==0 for r in self.norms),'primal normalizations')
        need(bound==dot(self.targets[label],x),'gap')
        pos=min(self.count[i]/abs(y) for i,y in enumerate(x) if y)
        need(pos>0,'local positivity')
        return dict(slope=str(bound),two_sided_through=str(pos),
                    dual_counts=[sum(z!=0 for z in ds) for ds in (d[:len(self.blocks)],d[len(self.blocks):])])
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--solve',action='store_true')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    p=Panel()
    source=here/'panel40.json'
    data={'circuit':p.circuit}
    for label in p.targets:
        cert=p.solve(label) if args.solve else json.loads(source.read_bytes())[label]['certificate']
        need(cert is not None,'unbounded')
        report=p.check(label,cert)
        data[label]={'certificate':cert,'report':report}
        print(label,report)
    bad=Panel(mark_ok=False)
    alt=bad.find_bad() if args.solve else json.loads(source.read_bytes())['omission']['rows']
    vals=bad.check_bad(alt)
    print('one mark missing, d_C=0, A=',vals)
    data['omission']=dict(rows=alt,readings=vals)
    for y in alt:
        need(any(dot(r,list(map(F,y))) for r in p.cons),'intended circuit must detect omission')
    # Reject a damaged coefficient, primal witness, and a changed adverse experiment.
    for what in ('x','d','e','opening'):
        broken=json.loads(json.dumps(data['A']['certificate']))
        if what!='opening':
            k=next(iter(broken[what]))
            broken[what][k]=str(F(broken[what][k])+1)
        try:
            if what=='opening':p.check_bad(alt)
            else:p.check('A',broken)
        except RuntimeError:
            pass
        else:raise RuntimeError(('failed mutation test',what))
    if args.save:args.save.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('PASS exact finite inequalities and sharp first variations')
if __name__=='__main__':main()
