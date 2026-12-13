"""Exhaust both orientations of both axes. Optional PCP-OS serial log."""
from functools import cache
from pathlib import Path
import sys

N = 1200
C = 600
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


def scan(v):
    near = []
    found = []
    for rev in [0,1]:
        for dx in [1,-1]:
            mask = [(rev^r,-dx*j,b) for r,j,b in bits(NEAR)+bits(FAR)]
            for t in range(len(v)-1):
                hits = FULL
                for k,(r,d,b) in enumerate(mask):
                    if not hits:
                        break
                    if k == 2*len(NEAR):
                        near.extend([dx<0 or rev==1]*hits.bit_count())
                    z = turn(v[t+r],d)
                    hits &= z if b else ~z
                while hits:
                    x = (hits & -hits).bit_length()-1
                    y = (v[t+rev] >> ((x+9*dx)%N)) & 1
                    found.append((t+rev,x-C,1-2*rev,dx,y))
                    hits &= hits-1
    return len(near),sum(near),sorted(found)


@cache
def raw():
    rows = []
    need(movie(pair(M[1]))[2:4]==[turn(x,2) for x in pair(M[0])],'orbit')
    for f in [-3,0,3]:
        for i in range(8):
            w,a,b = i>>2,(i>>1)&1,i&1
            v = movie(launch(w,a,b,f))
            n,r,hits = scan(v)
            expected = [(t,0,1,1,w) for t,enabled in
                        [(114+2*f,a),(318-2*f+6*a,b)] if enabled]
            need(hits==expected,'hit list')
            for t,x,dt,dx,y in hits:
                for j,u in enumerate(pair(M[w],(13,1,1),(21,0,15))):
                    need(((v[t-30+j]^u)>>(C-21))%(1<<61)==0,'input cone')
            rows.append([f,i,n,r,len(hits)]+[z for hit in hits for z in hit]+[0]*5*(2-len(hits)))
    # Reflect, translate and reverse a full specimen. Flip one untested bit separately.
    v = movie(launch(1,1,1,0))
    reflection = [turn(int(f'{z:01200b}'[::-1],2),38) for z in v[::-1]]
    need(scan(reflection)[2]==[(685-t,37,-1,-1,1) for t in (324,114)],'axes')
    v = movie(launch(0,1,0,0))
    fake = (v[114]^(1<<(C+9)),v[115])
    need((0,0,1,1,1) in scan(fake)[2],'counterfeit')
    need(rows[12][2]>0 and rows[12][4]==0,'spurious writes')
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('BEACON ')]
    need(rows==list(raw()) and len(rows)==24,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['BEACON '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 24 exact rows')

if __name__ == '__main__':
    replay()
    print("PASS orientations",len(raw())*685*N*4,"near",sum(r[2] for r in raw()),
          "reversed near",sum(r[3] for r in raw()),"complete",sum(r[4] for r in raw()))
