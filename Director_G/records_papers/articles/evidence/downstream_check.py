"""Start with the reference experiment, then reverse the modified answer pair."""
from functools import cache
from pathlib import Path
import sys

N = 2400
C = 1200
FULL = (1 << N)-1
UNIT = ((1 << N)-1)//63
BG = (38*UNIT,11*UNIT)
M = [(2,15,0),(3,0,15),(5,30,15)]


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def pair(*marks):
    x,y = BG
    for j,u,v in marks:
        x ^= u << (j+C)
        y ^= v << (j+C)
    return (x,y)


def turn(x,d):
    d %= N
    return ((x << d) | (x >> (N-d))) & FULL


def movie(seed):
    x,y = seed
    v = [x,y]
    for _ in range(684):
        x,y = y,x ^ y ^ (turn(y,1) | turn(y,-1))
        v.append(y)
    return v


def launch(w,a,b,f):
    m = [M[0],(20,15,0),(182,15,0)]
    if w:
        m.append((13,1,1))
    if a:
        m += [(58+f,1,1),(-192-2*f,3,6)]
    if b:
        m += [(160-f,1,1),(-408+2*f,3,6)]
    return pair(*m)


NEAR = list(range(-11,0))+list(range(12,30))
FAR = list(range(176,192))
SHELL = pair((-5,1,1),(21,0,15),(182,15,0))


def bits(ids):
    return [(r,j,(z >> (C+j)) & 1) for r,z in enumerate(SHELL) for j in ids]


def back(q,k):
    return movie(q[::-1])[k:k+2][::-1]


def at(z,j):
    return (z>>(C+j))&1


def read(v):
    # v starts at t=-1. No query uses either target column.
    x = lambda t,j: at(v[t+1],j)
    side = -1 if not x(0,0) else 1
    need(x(0,2+2*side)==0,'source exposed')
    a = 2+side
    s = x(-1,a)^x(0,a)^x(1,a)
    need(x(31,11)==x(32,11)==0,'answer exposed')
    y = x(30,10)^x(33,10)^(x(31,8)|x(31,10))
    need((s,y)==(x(0,2),x(30,9)),'decoded')
    return s,y


def alter(q):
    masks = [(-14,1,1)]+[(s,3,6) for s in (-294,-288,-78,-72)]
    return tuple(a^b^c for a,b,c in zip(q,pair(*masks),BG))


def ends(w,a):
    group = [[(-182,1,1),(-284,1,1)]+[(-326,1,1)]*w+[(-293,1,1)]*a,
             [M[w],(20,15,0),(177,0,15)],
             [(246-6*w,3,6),(462-6*w,3,6)]]
    for cluster,d in zip(group,(-6,0,12)):
        later = [(j+d,u,v) for j,u,v in cluster]
        need(movie(pair(*cluster))[12:14]==list(pair(*later)),'transport')
    return list(pair(*sum(group,[])))


def cases():
    out = []
    for w in (0,1):
        original = movie(launch(w,1,1,0))
        cut = original[114:116]
        films = []
        for a,q in enumerate((cut,alter(cut))):
            v = movie(back(q,31))
            s,y = read(v)
            h = v[1:603]
            films.append(h)
            need(a or h==original[84:686],'base')
            need(h[600:602]==ends(w,a),'end state')
            for t in (30,240):
                need(all(at(h[t+r],j)==b for r,j,b in bits(NEAR+FAR)),'selector')
            for t in (168,426,600):
                need(all(((x^z)>>(C-11))%(1<<41)==0
                         for x,z in zip(h[t:t+2],pair(M[w],(20,15,0)))),'dock')
            cf = movie([h[0]^(1<<(C+2)),h[1]])
            dy = y^at(cf[30],9)
            need((s,y,at(h[240],9),dy)==(w*(1-a),w,w,w|a),'contrasts')
            out.append([w,a,s,y,w,dy])
        edges = [(x^y).bit_length()-1-C for x,y in zip(*films)]
        e = [max(edges),max(edges[30:])]
        need(e==[4-2*w,-14],'identical exterior')
        for r in out[-2:]:
            r.extend(e)
        fake = (cut[0]^(1<<(C+9)),cut[1])
        need(read(movie(back(fake,31)))==(w,1-w),'simple flip')
    return out


def words():
    mask = (1<<64)-1
    i = 0
    while True:
        i += 1
        z = (65+i*0x9e3779b97f4a7c15)&mask
        for offset,k in [(30,0xbf58476d1ce4e5b9),(27,0x94d049bb133111eb)]:
            z = ((z^(z>>offset))*k)&mask
        yield z^(z>>31)


def sample():
    stream = words()
    for k in range(8):
        freq = [0]*4
        for _ in range(4096):
            x,y = next(stream),next(stream)
            result = 0
            for bit in (0,1):
                a,b = (x&~(1<<25))|(bit<<25),y
                for j in range(29):
                    a,b = b,a^b^((b<<1)|(b>>1))
                result = 2*result+((b>>32)&1)
            freq[result] += 1
        yield [2,k,*freq]


@cache
def raw():
    return cases()+list(sample())


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('CAUSE ')]
    need(rows==list(raw()) and len(rows)==12,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['CAUSE '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        lines=Path(sys.argv[1]).read_text(errors='strict').splitlines()
        ends=[s for s in lines if s.startswith('Research ended ')]
        need(len(ends)==1 and ends[0]==lines[-1] and ends[0].startswith('Research ended DONE: exit 0 '),'terminal status')
        need(not any(s.startswith(('FAIL ','KERNEL STOPPED:')) for s in lines),'guest failure')
        verify(lines)
        print('guest 12 exact rows')

if __name__=='__main__':
    replay()
    print('PASS',raw()[:4],'sample 00 01 10 11',list(map(sum,zip(*(r[2:] for r in raw()[4:])))))
