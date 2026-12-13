"""Compare complete two-row evolutions. Only standard-library integers are used."""
from pathlib import Path
from functools import cache
import sys


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def six(u, n):
    mask = (1 << n)-1
    a,b = u
    for _ in range(6):
        left = ((b<<1)&mask) | (b>>(n-1))
        right = (b>>1) | ((b&1)<<(n-1))
        a,b = b, a^b^(left|right)
    return a,b


def encode(r,l,n,naive=False):
    a,b = 0,0
    for j in range(n):
        x,y = (r>>j)&1,(l>>j)&1
        i = 4*j
        a |= int(x==y)<<i
        b |= (1<<(i+2)) | (x<<(i+1)) | (y<<((i-1)%(4*n)))
        if x and y and not naive:
            b |= 1<<i
    return a,b


def narrow(w):
    # u(-3)..u(3) in bits 0..6. Encode the two streams to the left.
    r = sum(((w>>(3+j))&1)<<(6-j) for j in range(1,4))
    l = sum(((w>>(3-j))&1)<<(6-j) for j in range(1,4))
    a,b = encode(r,l,12)
    right = ((1<<24)-1)<<24
    return (a&((1<<24)-1)) | right | (((w>>3)&1)<<22), (b&((1<<24)-1)) | right


@cache
def raw():
    result = []
    for r in range(64):
        counts = [0,0]
        for l in range(64):
            x,y = ((r<<1)&63)|(r>>5),(l>>1)|((l&1)<<5)
            for naive in (False,True):
                test = six(encode(r,l,6,naive),24) == encode(x,y,6,naive)
                counts[naive] += test != naive
        need(counts[0]==64, 'free field')
        result.append([0,r,*counts])
    for w in range(128):
        got, target = six(narrow(w),48), narrow(w>>1)
        err = [((a^b)>>16)&255 for a,b in zip(got,target)]
        bad = bool((w&16) and (w&40))
        need(bool(any(err))==bad and bool(err[0]&32)==bad,'sharp gap')
        result.append([1,w,*err])
    return result


def long_read():
    n = 256
    c = n//2
    bg = encode(0,0,n//4)
    # Actual three-site insertions, with the original background to the right.
    y = bg[0]^(6<<c), bg[1]^(3<<c)
    need(all((b>>c)&7==7 for b in y),'wall length')
    need(six(y,n)==y,'stationary mirror')
    for pattern in range(1<<10):
        if pattern&(pattern>>1):
            continue
        times = [i+3 for i in range(10) if pattern>>i&1]
        v = y
        for t in times:
            v = v[0]^(1<<(c-4*t)), v[1]^(1<<(c-4*t+1))
        for t in range(21):
            a,b = y
            for arrival in times:
                dt = arrival-t
                if dt:
                    pos = c-4*abs(dt)
                    a ^= 1<<pos
                    b ^= 1<<(pos+(1 if dt>0 else -1))
                else:
                    a ^= 1<<(c-2)
            for d in range(1,13):
                if t-d in times and t+d in times:
                    b ^= 1<<(c-4*d)   # Two streams crossing in one slot.
            need(v==(a,b),'finite mirror full state')
            v = six(v,n)


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('STREAM ')]
    need(rows==list(raw()) and len(rows)==192,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['STREAM '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 192 exact rows')

if __name__ == '__main__':
    replay()
    long_read()
    print('PASS 4096 free cases; naive errors',sum(row[3] for row in raw()[:64]),
          'bad boundaries',sum(bool(row[2]) for row in raw()[64:]),'of 128; repeated pulses OK')
