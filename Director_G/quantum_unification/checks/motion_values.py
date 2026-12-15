"""Review direct-run records and compare published values.
Use motion_runs.py for fresh integration. This check does not compile C.
"""
from pathlib import Path
from decimal import Decimal as D, localcontext
from hashlib import sha256
import argparse, json, re

here=Path(__file__).resolve().parent
def need(ok,reason):
    if not ok:raise RuntimeError(reason)

def impact():
    # Minkowski components in the cap frame, evaluated independently of the
    # guest root search and of the light-cone comparison.
    with localcontext() as ctx:
        ctx.prec=72
        a,b=D('.24'),D('-.27')
        m,n=D('.2'),D('.3')
        u=(1+a*a).sqrt()
        c=((u-m)**2-a*a).sqrt()
        v=(c*c+b*b).sqrt()
        d=((v-n)**2-b*b).sqrt()
        q=(u-m+a)/(c*(u+a))
        z=c*(v-n+b)/(d*(v+b))
        def units(s):return ((s+1/s)/2,(s-1/s)/2)
        t,x=units(q*z)
        t,x=1-d*t,-d*x
        norm=t*t-x*x
        need(norm>(m+n)**2,'not transverse')
        f,g=m*u,-m*a
        k=2*(t*f-x*g)/norm
        h,j=k*t-f,k*x-g
        C=((1-h)**2-j*j).sqrt()
        impulse=(q*C/(1-h-j)).ln()
        wa=-j/m
        wb=(-j*(t-h)-(1-h)*(x-j))/n
        need(wa<wb<0 and wb/(C*C+wb*wb).sqrt()-wa/(C*C+wa*wa).sqrt()>D('.55'),'sign')
        need(abs(((1+wa*wa).sqrt()-m)**2-wa*wa-C*C)<D('1e-60'),'inner')
        need(abs(((C*C+wb*wb).sqrt()-n)**2-wb*wb-d*d)<D('1e-60'),'outer')
        need(impulse>0,'zero root')
        return c,d,C,impulse,wa,wb

def review(s,display,scheme,points):
    lines=iter(s.splitlines())
    rows={}
    for N in (64,128,256,512):
        for e in ((20,) if N<256 else (10,14,17,20)):
            for m in (0,1):
                row=next(lines,'').split()
                need(len(row)==18 and row[:4]==['W',str(N),str(e),str(m)],'shape')
                v=list(map(D,row[4:]))
                need(all(a.is_finite() for a in v),'invalid')
                rows[N,e,m]=v
                need(4<v[1]<6 and 0<v[2]<D('.012') and 0<v[3]<D('.04'),'scale')
                need(0<min(v[4:6])<=max(v[4:6])<D('.05'),'pressure')
                need(D('.19')<min(v[6:8])<=max(v[6:8])<D('.21'),'impulses')
                need(0<v[8]<v[9] and v[10]<v[11]<0,'outgoing')
                need(v[12]>0 and v[13]>0,'drift')
    need(next(lines,None) is None,'extra rows')
    caps=('8.3e-5','4.9e-6','1.9e-7','6.4e-9')
    for N,cap in zip((64,128,256,512),caps):
        need(max(rows[N,20,m][12] for m in range(2))<D(cap),'constraint')
    need(max(rows[512,20,m][13] for m in range(2))<D('9.2e-9'),'endpoint')
    expected=impact()
    ref=re.findall(r'=(-?[0-9]+\.[0-9]{10})',scheme)
    need(ref==[format(t,'.10f') for t in expected],('reference',ref))
    err=max(abs(rows[512,20,m][j]-expected[3]) for m in range(2) for j in (6,7))
    need(err<D('4.8e-7'),'limit comparison')
    for n,p in ((64,D('1.46e-4')),(256,D('3.21e-7'))):
        need(abs(abs(rows[n,20,1][6]-rows[512,20,1][6])/p-1)<D('.003'),'mesh')
    targets=[]
    for (N,e,m),v in rows.items():
        if N==512:
            targets.extend([str(e),str(m),format(v[1],'.5f'),format(v[4],'.6f'),
                            format(v[5],'.6f'),format(v[6],'.8f'),format(v[7],'.8f')])
    seen=[t.strip() for s in display.splitlines() if s.endswith('% direct')
          for t in s.split('\\')[0].split('&')]
    need(len(points)==2 and all(len(a)==221 for a in points),'trace size')
    traces=re.findall(r'plot coordinates \{([^{}]*)\}',display)
    need(len(traces)==4,'traces')
    for group,(m,j) in zip(traces,[(0,1),(1,1),(0,4),(1,4)]):
        matches=re.findall(r'\(([0-9.]+),([0-9.]+)\)',group)
        need(len(matches)==221,'trace length')
        for i,((t,y),v) in enumerate(zip(matches,points[m])):
            need(len(v)==6 and v[0]==D(16)+D(i)/5,'trace grid')
            targets.extend([format(v[0],'.1f'),format(v[j],'.8f')])
            seen.extend([t,y])
    def check(a):
        if a!=targets:raise RuntimeError('transcription')
    check(seen)
    changes=0
    for i,v in enumerate(seen):
        bad=seen.copy()
        bad[i]=str(D(v)+1)
        try:check(bad)
        except RuntimeError:changes+=1
    need(changes==len(seen),'mutation')
    return dict(reference=[format(t,'.15f') for t in expected],
                max_difference=format(err,'.13f'),rows=len(rows),rejected=changes)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--save',type=Path)
    args=p.parse_args()
    def read(n):return (here/n).read_text(encoding='utf8')
    result=review(read('motion_runs.txt'),read('../math/movnumerical.tex'),
                  read('../math/movscheme.tex'),json.loads(read('motion_runs.json'),parse_float=D))
    result['inputs']={n:sha256((here/n).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
                      for n in ('motion_wave.c','motion_runs.py','motion_runs.txt','motion_runs.json')}
    if args.save:args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    else:need(result==json.loads(read('motion_values.json')),'record')
    print('PASS Q16.E',result['reference'],result['max_difference'],result['rows'],result['rejected'])
if __name__=='__main__':main()
