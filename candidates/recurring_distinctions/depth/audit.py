"""Controls on copies, full-state relabelling checks, detector and restoration tests."""
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from census import explicit, passes, paths, require
from graphs import compare, graph_test


def negative(check, reason):
    try:
        check()
    except (ValueError, RuntimeError) as exc:
        require(str(exc)==reason, 'unexpected rejection: '+str(exc))
        return reason
    raise RuntimeError('accepted mutation: '+reason)


def rotation_words(string,d):
    return [(string+string)[i:i+d] for i in range(len(string))]


def last_flip(j, string,d):
    words=rotation_words(string,d)
    if len(set(words))<len(j):
        return []
    return [k for k in range(len(j)) if all(
        int(words[(i+k)%len(j)],2)^1==int(words[(y+k)%len(j)],2)
        for i,y in enumerate(j))]


def relation(j,d):
    # Non-coordinate naming of the points. Follow the actual conjugated
    # successor from a different starting phase. Rebuild sets from scratch.
    n=len(j)
    relabel=lambda x: (3*x+1)%n
    s={relabel(i):relabel(i+1) for i in range(n)}
    m={relabel(i):relabel(j[i]) for i in range(n)}
    def endpoints(x):
        layer={x}
        for _ in range(d-1):
            layer={v for y in layer for v in (s[y],m[s[y]])}
        return layer
    rows={x:endpoints(x) for x in s}
    x=relabel(n-1)
    bits,raw='',''
    for _ in range(n):
        bits+=str(int(rows[s[x]]==rows[s[m[x]]]))
        raw+=str(int(rows[x]==rows[relabel(0)]))
        x=s[x]
    return bits[1:]+bits[:1],raw[1:]+raw[:1]


def orientation(s):
    rotations=lambda t: min(t[i:]+t[:i] for i in range(len(t)))
    neg=s.translate(str.maketrans('01','10'))
    return rotations(s)!=rotations(neg)


def reconstruct(j,d):
    # H(v) is the exact endpoint set after d-1 comparisons. Check every
    # y against all d rows of the history ending at x.
    n=len(j)
    h=[set(paths(j,v,d-1)) for v in range(n)]
    checked=0
    for x in range(n):
        filters=[{(z-i)%n for z in h[(x-d+1+i)%n]} for i in range(d)]
        left=set(range(n))
        for r,filt in enumerate(filters,1):
            left.intersection_update(filt)
            require(left==set(paths(j,(x-d+r)%n,d-r)), 'partial read')
            require(len(left)==2**(d-r),'prefix size')
        require(left=={x},'row intersection')
        checked+=1
    return checked


def main():
    records=json.loads(Path('census.json').read_bytes())
    by_depth=[]
    for rec in records:
        d=rec['d']
        ok=0
        hits=[]
        recovered=0
        flipped=[]
        for r in rec['representatives']:
            j=r['J']
            n=len(j)
            for shift in range(r['rotations']):
                other=[(j[(v+shift)%n]-shift)%n for v in range(n)]
                recovered+=reconstruct(other,d)
            bits,h=relation(j,d)
            require(bits==r['D'] and bits.count('1')==r['ones'],'relabelling')
            if r['row_types']==2:
                require(len(set(rotation_words(h,d)))==len(j),'recovery')
                require(last_flip(j,h,d),'row-last-bit')
                require(orientation(h)==(d>=3),'complement symmetry')
                ok+=1
            if r['addresses']==len(j):
                hit=dict(J=j,D=bits,last_flip_offsets=last_flip(j,bits,d))
                hits.append(hit)
                if hit['last_flip_offsets']:
                    flipped.append(j)
        require(ok==rec['feedback_classes'],'row count')
        by_depth.append(dict(d=d, recovered=recovered, two_row_recoveries=ok, bijections=hits,full_codes=len(flipped)))
    require([(r['d'],len(r['bijections']),r['full_codes']) for r in by_depth]==
            [(2,0,0),(3,1,1),(4,2,0)],'finding')
    a,b=by_depth[-1]['bijections']
    src=Path('Depth.lean').read_text(encoding='utf8')
    for tag,hit in zip('AB',(a,b)):
        label='def '+tag+' (x : X) : X := !['+','.join(map(str,hit['J']))+'] x'
        require(label in src,'Lean witness '+tag)
    adverse=[]
    # Change two chords but preserve the involution condition.
    bad=a['J'].copy()
    bad[0],bad[1],bad[2],bad[5]=2,5,0,1
    require(all(bad[v]!=v and bad[bad[v]]==v for v in range(16)), 'mutation domain')
    require(not passes(bad,4),'missed broken cover')
    adverse.append(negative(lambda: explicit(bad,4),'strings'))
    ok=explicit(a['J'],4)
    require(ok['D']==a['D'] and ok['addresses']==16,'restore')
    graphs,_=graph_test(4)
    for mode,reason in [('omit','class set'),('flip','mark or type')]:
        altered=deepcopy(records[-1])
        if mode=='omit':
            altered['representatives']=[r for r in altered['representatives'] if r['feedback']]
            altered.update(classes=8,passing=128)
        else:
            row=next(r for r in altered['representatives'] if r['J']==b['J'])
            row['D']=row['D'].translate(str.maketrans('01','10'))
        adverse.append(negative(lambda:compare(graphs,altered),reason))
        compare(graphs,records[-1])
    n=254
    angle=2*math.asin(math.sqrt(2/3)*math.sin(math.pi/(3*n)))
    require(abs(angle-math.acos((1+2*math.cos(2*math.pi/(3*n)))/3))<1e-13,'angle')
    require(math.pi/(2*n)<angle<math.pi/n,'bracket')
    aux=dict(n=n,d_min=angle,n_d_min=n*angle,limit=math.sqrt(2/3)*2*math.pi/3)
    result=dict(summary=by_depth,adverse_rejections=adverse,restored=True,angle=aux,
                basis_sha256=hashlib.sha256(Path('Basis.md').read_bytes().replace(b'\r\n',b'\n')).hexdigest())
    Path('audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS mixed labels, recovery, last flip, 3 adverse cases and restorations',aux)


if __name__=='__main__':
    main()
